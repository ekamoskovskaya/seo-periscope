[SEO Periscope](../README.md) · [All options](../INSTALL.md) · [Русский](codex.ru.md)

# SEO Periscope by Moskovskaya · Codex

With SEO Periscope selected, send `$seo-periscope Menu` and reply with a task number. [Commands and examples](../INSTALL.md#commands)

Compare competitor strategies using rankings, search visibility and AI answers. For an offline example, type “Strategy demo”.

**[Choose a project](codex.md#choose-a-local-project)** · **[Skill by URL](codex.md#install-the-skill-by-url)** · [Examples](codex.md#explore-the-skill) · [Plugin](codex.md#install-the-plugin-in-chat) · [CLI](codex.md#codex-cli) · [Local copy](codex.md#install-from-a-local-folder) · [Update](codex.md#update-the-skill)

Choose **one** method. The skill contains instructions, examples and scripts. The plugin packages the same skill for marketplace use. Installing both in Codex can produce duplicate entries.

## Choose a local project

1. Start a new Codex chat on Windows or macOS. Choose **This computer** above the message box.
2. Use the project picker to select a local project. For a first test, you can create an empty folder called `SEO-Test` on your desktop and open it in Codex.
3. Check that the project name appears above the message box. You can now install the skill or plugin through chat.

> If you see `Unknown local project`, copy the command and select the project folder again. If you moved the folder, use its new location. Start a new chat in that project and resend the command.

## Install the skill by URL

1. Send this entire message in the [selected project](codex.md#choose-a-local-project). If prompted for permission, check the repository URL and approve the installation.

```text
$skill-installer Install the SEO Periscope skill from https://github.com/ekamoskovskaya/seo-periscope/tree/main/plugins/seo-periscope/skills/seo-periscope
```

2. After installation, start a new chat in the same project and test the skill.

```text
$seo-periscope run the built-in demo without browsing.
```

3. Look for a fictional flower shop in Kazan. If the skill is missing, restart Codex and type `$`.

This link installs the English card and prompt. The skill replies in Russian to Russian requests and in English to all others.

Send `$seo-periscope Русский / English`, then choose **1** for Russian or **2** for English. Send **Auto** to switch back to automatic mode.

## Explore the skill

Type `$` in a Codex chat, select `seo-periscope` and send this message.

```text
$seo-periscope What can you do? Give the inputs and one example for each task. Do not start any checks yet.
```

| Task | Example |
|---|---|
| Compare pages | Compare [my URL] and [competitor URL] for “flower delivery” on Google mobile in London. Check the ranking URL in my export. |
| Investigate a strategy | Compare the November and December snapshots of [competitor URL]. What changed, why might they have done it and how could I test that? |
| Track changes | Take a baseline snapshot of [URL]. Show what you saved and what we can compare next week. Do not schedule checks yet. |

Ranking trends need historical rankings. Recurring checks require separate scheduling.

[Read the skill instructions](../plugins/seo-periscope/skills/seo-periscope/SKILL.md) · [Demo data](../plugins/seo-periscope/skills/seo-periscope/references/demo.md)

To see your installed version, ask Codex to open the active `seo-periscope` skill’s `SKILL.md` file and show its path.

## Install the plugin in chat

If your agent can access GitHub and install plugins, send this prompt in the [selected project](codex.md#choose-a-local-project).

```text
Install the SEO Periscope plugin from https://github.com/ekamoskovskaya/seo-periscope and verify that it is enabled. Run the built-in demo in English.
```

## Codex CLI

Use this route if you run Codex from a command line. The ChatGPT desktop app can be present even when your terminal cannot find the `codex` command.

**1. Check both tools.**

- **Windows.** Open Start, search for PowerShell and open it.
- **macOS.** Press ⌘ + Space, type Terminal and press Enter.

Run each command separately. Press Enter after each line and wait for a response. Stop if a command fails.

```sh
codex --version
git --version
```

Both should print version numbers. If either fails, [resolve the error](../INSTALL.md#troubleshooting) before proceeding.

**2. Add the plugin marketplace** in the same terminal.

```sh
codex plugin marketplace add ekamoskovskaya/seo-periscope
```

**3. Install SEO Periscope from the marketplace.**

```sh
codex plugin add seo-periscope@seo-periscope-tools
```

**4. Check the installation.**

```sh
codex plugin list --marketplace seo-periscope-tools --json
```

Look for `seo-periscope@seo-periscope-tools` with `"enabled": true` in `installed`. If the plugin only appears under `available`, repeat step 3.

**5. Check the response.** Enter `codex` in the terminal to start a new session. Wait until the Codex prompt opens, then send this message **inside Codex**.

```text
$seo-periscope run the built-in demo in English without browsing.
```

[Compare the result with the sample data](../INSTALL.md#verify-the-demo)

If `plugin add` is unavailable, enter `/plugins` in Codex CLI after adding the marketplace and install SEO Periscope from the list.

## Install from a local folder

For a project-specific skill, [choose a local project](codex.md#choose-a-local-project) and create `.agents` at the root of that project if it does not exist.

If you downloaded the skill ZIP from the table, extract it, copy the `seo-periscope` folder into `.agents/skills/` in your project and start a new chat there. You can skip the full repository download.

Download the [project](https://github.com/ekamoskovskaya/seo-periscope) via **Code → Download ZIP** and extract it. Choose one method.

- **Skill only.** Copy the entire [plugins/seo-periscope/skills/seo-periscope](../plugins/seo-periscope/skills/seo-periscope) folder into `.agents/skills/` inside your project. Confirm the path `.agents/skills/seo-periscope/SKILL.md` and open a new chat in this project.
- **Plugin.** Open a terminal in the extracted folder containing README and run each line separately.

```sh
codex plugin marketplace add .
codex plugin add seo-periscope@seo-periscope-tools
```

## Update the skill

To replace an existing standalone skill, send this in a chat in the [selected project](codex.md#choose-a-local-project).

```text
Update the installed seo-periscope skill from https://github.com/ekamoskovskaya/seo-periscope/tree/main/plugins/seo-periscope/skills/seo-periscope
Back up the current version outside skill folders. Check with me before replacing local edits. Verify the English description, prompt and demo files. Restore the original on failure.
```

After updating, start a new chat in the same project. Restart Codex if the previous prompt remains.

## If installation is unavailable

For `Unknown local project`, [select the local project again](codex.md#choose-a-local-project) and resend the command in a new chat in that project.

Opening the GitHub folder only shows the files. Paste the entire `$skill-installer` message into Codex. If custom skills or GitHub are unavailable, try [the chat file](../INSTALL.md#without-installation).

[Check the demo](../INSTALL.md#verify-the-demo) · [Your site](../INSTALL.md#analyze-your-own-site) · [Troubleshooting](../INSTALL.md#troubleshooting)
