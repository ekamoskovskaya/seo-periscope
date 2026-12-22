[SEO Periscope](README.md) · [Русский](INSTALL.ru.md)

# How to run SEO Periscope

Select your app to open its guide.

| Where to use it | Setup options | File |
|---|---|---|
| [ChatGPT](docs/chatgpt.md) | Plugin, skill or chat attachment | [English ZIP](https://github.com/ekamoskovskaya/seo-periscope/releases/latest/download/SEO-Periscope-ChatGPT.zip) · [ZIP на русском](https://github.com/ekamoskovskaya/seo-periscope/releases/latest/download/SEO-Periscope-ChatGPT-RU.zip) |
| [Claude](docs/claude.md) | Plugin, GitHub marketplace or skill | [Plugin ZIP](https://github.com/ekamoskovskaya/seo-periscope/releases/latest/download/SEO-Periscope-Claude.zip) |
| [Codex](docs/codex.md) | Skill by URL, plugin or local copy | [Skill EN](https://github.com/ekamoskovskaya/seo-periscope/releases/latest/download/SEO-Periscope-Skill-EN.zip) · [RU](https://github.com/ekamoskovskaya/seo-periscope/releases/latest/download/SEO-Periscope-Skill-RU.zip) |
| [Claude Code](docs/claude-code.md) | Chat, terminal or local copy | [Plugin ZIP](https://github.com/ekamoskovskaya/seo-periscope/releases/latest/download/SEO-Periscope-Claude.zip) |
| [Any chat](INSTALL.md#without-installation) | No installation | [SEO-Periscope-Chat.md](downloads/SEO-Periscope-Chat.md) |

**Codex desktop.** Before installing through chat, use the project picker above the message box. Select a local project or open an empty folder such as `SEO-Test`. [Step-by-step guide](docs/codex.md#choose-a-local-project)

In ChatGPT, look for **SEO Periscope by Moskovskaya**. After ZIP import, ChatGPT may list the owner of the copy as the developer. Ekaterina Moskovskaya created the plugin.

## Commands

With SEO Periscope selected, type **Menu**. In Codex, send `$seo-periscope Menu`. Reply to the menu with a number like `3`, or describe the task and supply your data directly.

| # | Command | Example message |
|---|---|---|
| 1 | Demo | Show a sample analysis of a flower shop without browsing. |
| 2 | Competitors | Compare my site atelier.example with studio.example for “bespoke coats” on Google in London. Where does my competitor lead? |
| 3 | Changes | I attached two versions of one page, older first. What changed and what should I check in search? |
| 4 | Rankings | Here are two months of rankings. For which queries did my competitor overtake me? |
| 5 | AI answers | Here is an AI answer with its links. Whose content does it cite and which brand does it recommend? |
| 6 | Strategy demo | Use the clinic CRM example to show how a lower-ranking competitor could become a threat. |

Tasks 1 and 6 use fictional data. Replace the sample domains in task 2. For task 3, send text, HTML, screenshots or two direct Wayback capture links for the same page. For tasks 4 and 5, attach your rankings export or paste the AI answer, respectively.

Type `Menu` to return, `Task 3` to jump straight to a task, or `Show example commands` for prompts in the chat.

## Without installation

The `.md` file contains plain text instructions and a complete example. You can try it without installing a plugin, Git or Python.

1. Open [SEO-Periscope-Chat.md](downloads/SEO-Periscope-Chat.md). On GitHub, click **Download raw file** (the down arrow above the text). Look for it in Downloads.
2. Open a new conversation in ChatGPT, Claude or another chat that reads files. Use **+** or the paperclip to attach `SEO-Periscope-Chat.md`. Wait for the file name to appear next to your message.
3. Paste this prompt and send it with your attachment.

```text
Use the attached SEO Periscope instructions. Show the command menu.
```

**If you see plain text or the chat cannot read .md files**, open **Raw** on GitHub and copy the full text, including the table. Paste it below “Use the instructions below to show the command menu.” Send both in one message.

Choose option 2 to compare sites. The [demo](INSTALL.md#verify-the-demo) is optional. Reattach the file when you start a new conversation. For a comparison over time, supply two dated versions of the page. The chat file contains no data collection scripts.

## Русский / English

SEO Periscope replies in Russian to Russian requests and in English to all others. To choose a language for this chat, send `Русский / English`. When the menu appears, reply **1** for Russian or **2** for English. Send **Auto** to restore automatic selection.

## Local copy

Use this method if you have the project files or want to use a local folder as your marketplace.

1. Open the [repository](https://github.com/ekamoskovskaya/seo-periscope) and choose **Code → Download ZIP**. Extract this archive. It contains the entire project.
2. Open the folder containing `README.md` and `plugins`. Keep the hidden `.agents` and `.claude-plugin` folders.
3. Choose one method below.

**Without a terminal.** Choose the [English](plugins/seo-periscope/skills/seo-periscope) or [Russian](codex/ru/seo-periscope) skill. Copy the `seo-periscope` folder with all of its contents into your working project. Create missing parent folders. Check the resulting path.

| App | Expected file in the project |
|---|---|
| Codex | `.agents/skills/seo-periscope/SKILL.md` |
| Claude Code | `.claude/skills/seo-periscope/SKILL.md` |

In Codex, select the project root folder that contains `.agents`.

On macOS, press **⌘ + Shift + .** in Finder to see hidden folders. On Windows, enable hidden items in File Explorer. Check for an existing copy before replacing anything. Start a new session in that project and select the skill.

**From a terminal.** Open the extracted folder containing `README.md` in your terminal. The dot on the first line refers to the current folder. Run only the block for your app.

Codex CLI

```sh
codex plugin marketplace add .
codex plugin add seo-periscope@seo-periscope-tools
```

Claude Code

```sh
claude plugin marketplace add .
claude plugin install seo-periscope@seo-periscope-tools
```

Keep the source folder in place while using it as a marketplace. Start a new session and [verify the result](INSTALL.md#verify-the-demo).

## Analyze your own site

Send Task 2 or ask where competitors outperform you and what their strategy might be. For a fictional example, try “Strategy demo”.

Choose your site and 1–5 competitors. Compare one query, a group of queries, a section or the entire site. Select organic results, AI answers in search, AI assistants or all available channels.

```text
Compare [my site] with [competitors] for [section URL].
Use all available channels. Search engines — Google, Bing.
Locations — London, Liverpool. Show all four pairs separately.
I will attach visibility exports and AI answers for two dates.
Which sites are cited, which brands are recommended and what actions recur?
How could I test the strategy on my site?
```

Start with pages alone or add dated exports and saved answers with sources, prompts and platforms. Include the model, mode and location where known. Search engines and locations are optional for AI assistants alone. Specify individual search pairs if needed, such as Google in London and Bing in Liverpool.

A single snapshot shows current tactics. Provide two dated copies or two direct Wayback capture links for the same page. Select the captures yourself. Installation alone does not start collection, access other AI services or schedule monitoring.

## Verify the demo

Select the installed plugin or skill. If using the file, attach it to the message. The example runs without your website, analytics credentials or API keys.

```text
SEO Periscope, analyze the built-in example in English without browsing. Compare the shop’s rankings with both competitors by date. Should the shop copy the competitor’s button? Explain what to check first.
```

**Sample analysis.** The query is “доставка цветов” (flower delivery) on Yandex in Kazan. Compare the answer with these four mobile observations for the fictional shop.

| Date | Top shop page | Shop rank | Competitor A | Competitor B |
|---|---|---:|---:|---:|
| 01.12.2026 | Order | 6 | 4 | 8 |
| 05.12.2026 | Blog | 19 | 4 | 7 |
| 10.12.2026 | Order | 7 | 3 | 8 |
| 15.12.2026 | Blog | 21 | 4 | 7 |

Competitor A outranks the shop on all four dates. The shop beats B on the days its order page leads. The **shop’s** third place on December 15 comes from a desktop search. Keep this separate from mobile results.

Check the ranking history of **both** shop URLs for the same query first. Each row shows only the best URL. Competitor A changed its button, but there are no rankings after the change to support copying it.

The demo shows that the chat could read the sample. To verify a plugin installation, also check the installed list and try a fresh chat with the plugin selected and no attachments.

[Try it on your own site](INSTALL.md#analyze-your-own-site)

## Troubleshooting

| What you see | What to do |
|---|---|
| A text page opens instead of a download | Copy all the instructions and the example table, then [paste them into the chat](INSTALL.md#without-installation). |
| No **Add ZIP file** or **Upload plugin** | Check the account and workspace. Open ChatGPT on the web for imports. If allowed, use the `.md` file when uploads are unavailable. |
| A plugin named `seo-periscope` already exists | [Update the plugin in the ChatGPT editor](docs/chatgpt.md#update-the-plugin). |
| The archive is rejected or `plugin.json` is missing | Check the name. Use `SEO-Periscope-ChatGPT.zip` or `SEO-Periscope-ChatGPT-RU.zip` for ChatGPT or `SEO-Periscope-Claude.zip` for Claude. Download a fresh copy and keep it zipped. |
| Your ZIP contains a whole project with a `plugins` folder | **Code → Download ZIP** creates a [local copy](INSTALL.md#local-copy). Use the ZIP linked in your app’s section for plugin imports. |
| `Unknown local project` when sending a message in Codex | Copy the command. Use the project picker to [open an existing folder](docs/codex.md#choose-a-local-project). Resend the command in a new chat in that project. |
| `zsh: command not found: codex` or Windows does not recognize `codex` | Your terminal cannot find Codex CLI. For a quick demo, [use the chat file](INSTALL.md#without-installation). For the terminal, check the [Codex CLI setup](https://developers.openai.com/codex/cli/), reopen your terminal and repeat `codex --version`. |
| `git: command not found` or an `xcode-select` error on macOS | Check `git --version`. If needed, install [Git for macOS](https://git-scm.com/install/mac) or [Git for Windows](https://git-scm.com/install/windows), reopen the terminal and check again. On a Mac requesting developer tools, `xcode-select --install` starts their installation. |
| Codex does not recognize `plugin add` | If the marketplace was added, enter `/plugins` in Codex CLI and select **SEO Periscope**. If that menu is unavailable, update the CLI or [use the file](INSTALL.md#without-installation). |
| Marketplace already exists | Run `codex plugin marketplace list`. If its source matches `ekamoskovskaya/seo-periscope`, continue at step 3 in [Codex CLI](docs/codex.md#codex-cli). |
| Access denied or 404 | Open the [repository](https://github.com/ekamoskovskaya/seo-periscope) in a browser. Check the URL and your repository access. If you have the chat file, it contains the complete example. |
| The chat asks for a real domain or starts browsing | Confirm SEO Periscope is selected or the entire file is attached. Request the built-in example only. Keep credentials and keys out of the chat. |

## Update or remove

Keep your measurement history outside the installation folder.

- **Chat file or ZIP.** Download the latest copy. Attach the new file in a fresh chat. For ChatGPT, [update the plugin in the editor](docs/chatgpt.md#update-the-plugin).
- **Codex CLI.** Run `codex plugin marketplace upgrade seo-periscope-tools` to refresh the GitHub marketplace. Check for plugin updates in `/plugins`. To remove the plugin, run `codex plugin remove seo-periscope@seo-periscope-tools`.
- **Claude Code.** Refresh the marketplace under `/plugin → Marketplaces`, then run `claude plugin update seo-periscope@seo-periscope-tools` in the terminal. To remove it, run `claude plugin uninstall seo-periscope@seo-periscope-tools`.
- **Copied folder.** Back up local edits and replace the skill folder with a fresh copy. Start a new session.

## Check the script

To compare two saved snapshots offline, open a terminal in the folder containing `SKILL.md` in the extracted project. With Python 3.10 or later, run `python3 scripts/collect.py --demo` (Windows — `py -3 scripts/collect.py --demo`). This separate script test returns JSON with the text and button changes.

[Page snapshots and repeat checks](plugins/seo-periscope/skills/seo-periscope/references/usage.md)

## Platform guides

[ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Codex](https://developers.openai.com/codex/plugins) · [Codex skills](https://developers.openai.com/codex/skills) · [Claude](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) · [Claude Code](https://code.claude.com/docs/en/plugins/install)


The README counters track plugin downloads from GitHub Releases, including repeats. Downloads from the `downloads` folder are excluded.
