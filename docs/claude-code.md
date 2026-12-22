[SEO Periscope](../README.md) · [All options](../INSTALL.md) · [Русский](claude-code.ru.md)

# SEO Periscope by Moskovskaya · Claude Code

With SEO Periscope selected, send `Menu` and reply with a task number. [Commands and examples](../INSTALL.md#commands)

Compare competitor strategies using rankings, search visibility and AI answers. For an offline example, type “Strategy demo”.

If you have the Claude plugin ZIP, extract it, copy `skills/seo-periscope` into the project’s `.claude/skills/` folder and start a new chat. Marketplace installs do not require a ZIP.

## Chat and terminal

Choose one command set based on where you type.

**Inside a Claude Code chat**, send each line separately.

```text
/plugin marketplace add ekamoskovskaya/seo-periscope
/plugin install seo-periscope@seo-periscope-tools
```

**In a regular terminal** with Claude Code installed, run each line in order.

```sh
claude plugin marketplace add ekamoskovskaya/seo-periscope
claude plugin install seo-periscope@seo-periscope-tools
claude plugin list
```

Confirm that `seo-periscope@seo-periscope-tools` appears in your installed plugins. Open a new Claude Code session or run `/reload-plugins`. Type `/`, select the SEO Periscope skill and send the [test prompt](../INSTALL.md#verify-the-demo).

If the terminal says `command not found: claude`, open [Claude on the web](../docs/claude.md) or check the [Claude Code setup guide](https://code.claude.com/docs/en/setup).

## Install from a local folder

Download the [project](https://github.com/ekamoskovskaya/seo-periscope) via **Code → Download ZIP** and extract it. Choose one method.

- **Skill only.** Copy the entire [English](../plugins/seo-periscope/skills/seo-periscope) or [Russian](../codex/ru/seo-periscope) `seo-periscope` folder into `.claude/skills/` inside your project. Confirm the path `.claude/skills/seo-periscope/SKILL.md` and open a new chat in this project.
- **Plugin.** Open a terminal in the extracted folder containing README and run each line separately.

```sh
claude plugin marketplace add .
claude plugin install seo-periscope@seo-periscope-tools
```

## Ask the agent to install

```text
Install the SEO Periscope plugin from https://github.com/ekamoskovskaya/seo-periscope and run the demo in English.
```

## Русский / English

SEO Periscope replies in Russian to Russian requests and in English to all others. To choose a language for this chat, send `Русский / English`. When the menu appears, reply **1** for Russian or **2** for English. Send **Auto** to restore automatic selection.

[Check the demo](../INSTALL.md#verify-the-demo) · [Your site](../INSTALL.md#analyze-your-own-site) · [Troubleshooting](../INSTALL.md#troubleshooting)
