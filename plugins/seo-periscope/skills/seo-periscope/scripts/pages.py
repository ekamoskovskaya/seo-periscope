"""Read public HTML only. No cookies, JS, subresources, forms or login."""
import os, hashlib, http.client, ipaddress, re, socket, ssl, time
from urllib.parse import urlsplit, urljoin, urlunsplit, quote
from urllib.robotparser import RobotFileParser

BOT = "SEOPeriscope"
LIMIT = 5_000_000
def clean(x):
    return " ".join((x or "").split())

def digest(x):
    return hashlib.sha256(x.encode("utf-8")).hexdigest()

def norm(url):
    url=clean(url)
    if not url or re.search(r'[\s\\\x00-\x1f]',url):
        raise ValueError("Provide a valid public URL")
    u=urlsplit(url if '://' in url else 'https://'+url)
    if not u.hostname or u.scheme not in ('http','https') or u.username is not None or u.port not in (None,443 if u.scheme=='https' else 80):
        raise ValueError("Use HTTP(S) with a standard port and no credentials")
    host=u.hostname.rstrip('.').encode('idna').decode('ascii').lower()
    if not re.fullmatch(r'[a-z0-9._-]+',host) or '.' not in host:
        raise ValueError("Provide a fully qualified domain name")
    return urlunsplit((u.scheme,host,quote(u.path or '/',safe="/:;%@~,+$&=!-._'()*"),quote(u.query,safe="&=+;%/:?@,_-!$'()*"),''))

def domain(url):
    return urlsplit(norm(url)).hostname.removeprefix('www.')

def public_ip(host):
    addrs=socket.getaddrinfo(host,None,0,socket.SOCK_STREAM)
    for info in addrs:
        ip=ipaddress.ip_address(info[4][0])
        if not ip.is_global or ip.is_multicast or ip.is_reserved or ip.is_unspecified or ip.is_loopback or ip.is_link_local:
            raise ValueError("Non-public address")
    return next((x[4][0] for x in addrs if x[0]==socket.AF_INET),addrs[0][4][0])

def request(url,limit):
    u=urlsplit(url)
    ip=public_ip(u.hostname)
    if u.scheme=='https':
        ctx=ssl.create_default_context()
        if not ctx.cert_store_stats()['x509_ca'] and os.path.isfile('/etc/ssl/cert.pem'):
            ctx.load_verify_locations('/etc/ssl/cert.pem')
        c=http.client.HTTPSConnection(u.hostname,timeout=14,context=ctx)
    else:
        c=http.client.HTTPConnection(u.hostname,timeout=14)
    # Pin the validated address and retain hostname verification and TLS SNI.
    c._create_connection=lambda addr,timeout,*args,**kw:socket.create_connection((ip,addr[1]),timeout)
    try:
        c.request('GET',u.path+('?' + u.query if u.query else ''),headers={'User-Agent':BOT+'/0.3.8 (public page comparison)','Accept':'text/html,text/plain,application/xhtml+xml','Accept-Encoding':'identity'})
        r=c.getresponse()
        data=r.read(limit+1)
        if len(data)>limit: raise ValueError("Size limit exceeded")
        if r.headers.get('Content-Encoding','identity')!='identity': raise ValueError("Compressed response. Save the HTML locally")
        return r.status,r.headers,data
    finally:
        c.close()

def permitted(url):
    base=urljoin(url,'/robots.txt')
    for _ in range(4):
        code,h,body=request(base,512000)
        if code in (404,410): return
        if code in (301,302,303,307,308):
            dest=norm(urljoin(base,h['Location'] or ''))
            if domain(dest)!=domain(url): raise ValueError('Cross-domain redirect for robots.txt')
            base=dest
            continue
        if code!=200: raise ValueError('robots.txt HTTP '+str(code))
        rp=RobotFileParser()
        rp.parse(body.decode('utf-8-sig','replace').splitlines())
        if not rp.can_fetch(BOT,url): raise ValueError("Access restricted by robots.txt")
        delay=rp.crawl_delay(BOT) or 1
        if delay>60: raise ValueError('Long crawl delay in robots.txt. Use a local copy')
        time.sleep(delay)
        return
    raise ValueError('Redirect loop for robots.txt')

def decode(data,charset=None):
    sniff=re.search(br'charset\s*=\s*["\x27]?\s*([\w.-]+)',data[:4096],re.I)
    enc=charset or (sniff.group(1).decode('ascii') if sniff else 'utf-8-sig')
    if enc.lower() not in ('utf-8','utf-8-sig','utf8','windows-1251','cp1251','iso-8859-1','windows-1252'):
        enc='utf-8-sig'
    return data.decode(enc,'replace')

def fetch(url):
    start=norm(url)
    here=start
    chain=[]
    for _ in range(6):
        permitted(here)
        code,h,data=request(here,LIMIT)
        chain.append([here,code])
        if code in (301,302,303,307,308) and h['Location']:
            here=norm(urljoin(here,h['Location']))
            if domain(here)!=domain(start): raise ValueError('Redirect to another domain. Confirm the new URL separately')
            continue
        if code!=200: raise ValueError('HTTP '+str(code))
        if h.get_content_type() not in ('text/html','application/xhtml+xml'): raise ValueError("Expected HTML")
        html=decode(data,h.get_content_charset())
        if re.search(r'<title[^>]*>[^<]*(?:captcha|just a moment|проверка браузера|вы не робот|access denied|доступ ограничен)',html,re.I):
            raise ValueError('Access check instead of page content')
        return html,dict(final=here,http=code,redirects=chain,header_robots=h.get_all('X-Robots-Tag') or [],source='HTTP')
    raise ValueError("Too many redirects")
