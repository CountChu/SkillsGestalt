# task-band

A mod for the Claude Code desktop app.
It shows the Code-tab sidebar section that the session is in, and the task or the spike that the last reply worked on, in a band above the prompt, for example `SkillsGestalt - tasks ｜ ⬜ Task 158 - 盤點只靠 AI 自律的紙條型規則，評估改成 deterministic check`.

## How It Works

- At the start of a session, at the end of each turn, and every 30 seconds, `hooks/register.tsx` calls the `get_session` tool of the app's `ccd_session_mgmt` server for `self`, and reads `group.name`.
- When the session moves to a different section, the band changes within 30 seconds.
- A session that is in no section shows `未分組`.
- If the call fails, the band shows `section 讀不到（<reason>）`.
- At the end of each turn, the hook reads the footer `📌 **對應 task**：` of the reply, which AGENTS.md asks for:
  - It shows the first task or spike that the reply worked on, its full title, and `+N` for the other tasks and spikes that it worked on.
    The footer gives the tasks first, so a reply that worked on a task and a spike shows the task.
  - A task or a spike with `只提到，未動` does not count.
  - A footer `無`, or a footer with only such tasks and spikes, clears the band's task.
  - A reply with no footer keeps the task or the spike of the last footer.
- Before the first footer, the band shows the `Task N` of the session's title, if the title has one, or else its `Spike {yymmdd}.{N}`.
- The title and the status icon of a task, for example ⬜ or 🔄, come from table 3 of `dashboard/task-summary.md` in the working directory, and from the footer when the summary has no row for the task.
- A spike shows 🧪, for example `🧪 Spike 261214.1 - skill compiler 還需要嗎：rule md 與 rule script 是否足夠`.
  Its title comes from its heading `## {yymmdd}.{N} - <title>` in `spikes/{yymmdd}.md`, and from the footer when the file has no such heading.

## Install

`mods/.claude-plugin/marketplace.json` makes `mods/` a local marketplace, `skillsgestalt-mods`.
From the root of SkillsGestalt, run:

```bash
claude plugin marketplace add ./mods
```

```bash
claude plugin install task-band@skillsgestalt-mods --scope user
```

The plugin is read from this folder, not from a copy.
After you change a file, run `/reload-plugins` in a session.

## Change It

- `POLL_MS` in `hooks/register.tsx` sets how often the band reads the section.
- The `ui.render` hook on `AbovePrompt` draws the band.
- Run `claude plugin validate mods/task-band` after a change.
