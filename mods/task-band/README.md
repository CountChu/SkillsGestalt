# task-band

A mod for the Claude Code desktop app.
It shows the Code-tab sidebar section that the session is in, and the task that the last reply worked on, in a band above the prompt, for example `SkillsGestalt - tasks ｜ ⬜ Task 158 - 盤點只靠 AI 自律的紙條型規則，評估改成 deterministic check`.

## How It Works

- At the start of a session, at the end of each turn, and every 30 seconds, `hooks/register.tsx` calls the `get_session` tool of the app's `ccd_session_mgmt` server for `self`, and reads `group.name`.
- When the session moves to a different section, the band changes within 30 seconds.
- A session that is in no section shows `未分組`.
- If the call fails, the band shows `section 讀不到（<reason>）`.
- At the end of each turn, the hook reads the footer `📌 **對應 task**：` of the reply, which AGENTS.md asks for:
  - It shows the first task that the reply worked on, its full title, and `+N` for the other tasks that it worked on.
  - A task with `只提到，未動` does not count.
  - A footer `無`, or a footer with only such tasks, clears the task.
  - A reply with no footer keeps the task of the last footer.
- Before the first footer, the band shows the `Task N` of the session's title, if the title has one.
- The title and the status icon, for example ⬜ or 🔄, come from table 3 of `dashboard/task-summary.md` in the working directory, and from the footer when the summary has no row for the task.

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
