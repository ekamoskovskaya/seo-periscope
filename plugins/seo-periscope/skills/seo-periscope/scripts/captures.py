"""Compare exactly two user-supplied Wayback captures. Never query the index."""
import argparse
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
import json
import re
from urllib.parse import urlsplit
from pages import LIMIT, decode, norm, permitted, request
from collect import measure, difference

ROOT = 'https://web.archive.org/web/'


def parse_link(link):
    match = re.fullmatch(r'https://web[.]archive[.]org/web/([0-9]{14})(?:id_)?/(https?://[^?#\s]+)', link.strip())
    if not match:
        raise ValueError('Provide a direct, dated Wayback link without query parameters.')
    stamp, original = match.groups()
    datetime.strptime(stamp, '%Y%m%d%H%M%S')
    url = norm(original)
    if not re.fullmatch(r'[a-z0-9.-]+[.][a-z][a-z0-9-]*', urlsplit(url).hostname):
        raise ValueError('Expected a public domain.')
    return stamp, url


def read_capture(stamp, url):
    target = ROOT + stamp + 'id_/' + url
    permitted(target)
    status, headers, body = request(target, LIMIT)
    if status != 200 or headers.get_content_type() not in ('text/html','application/xhtml+xml'):
        raise ValueError('No readable archive HTML. Provide a saved copy.')
    actual = parsedate_to_datetime(headers.get('Memento-Datetime',''))
    if not actual.tzinfo or actual.astimezone(timezone.utc).strftime('%Y%m%d%H%M%S') != stamp:
        raise ValueError('Capture date could not be verified.')
    html = decode(body, headers.get_content_charset())
    if re.search(r'<title[^>]*>[^<]*(?:Wayback Machine|page not found|страница не найдена)|This URL has been excluded|Wayback Machine has not archived', html, re.I):
        raise ValueError('Archive notice instead of page content.')
    return dict(date=actual.astimezone(timezone.utc).isoformat(), source=ROOT+stamp+'/'+url,
                observed=measure(html, url))


def compare(links):
    (t1,u1),(t2,u2) = sorted(parse_link(link) for link in links)
    if u1 != u2 or t1 == t2:
        raise ValueError('Use two different timestamps for the same original URL.')
    result = dict(url=u1, copies=[], missing=[], changes=None)
    for stamp in (t1,t2):
        try:
            result['copies'].append(read_capture(stamp,u1))
        except (OSError,ValueError,TypeError,KeyError,OverflowError) as err:
            result['missing'].append(dict(source=ROOT+stamp+'/'+u1,reason=str(err)[:160]))
    if len(result['copies']) == 2:
        result['changes'] = difference(*(v['observed'] for v in result['copies']))
    return result


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('links', nargs=2)
    try:
        print(json.dumps(compare(cli.parse_args().links),ensure_ascii=False,indent=2))
    except ValueError as exc:
        cli.error(str(exc))
