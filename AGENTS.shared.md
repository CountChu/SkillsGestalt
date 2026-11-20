> Technical words: branch, chat, clone, commit, day, document, entry, Forge, git, hash, horizontal rule, line, message, publish, reply, report, snapshot, subagent, tag, task, title, word.

## Replies

At the end of each reply in the chat, write the tasks that the reply is for.
A subagent also does this at the end of its report.
Put a horizontal rule on a line of its own.
Then write the line `> 📌 **對應 task**：`, and after it, one line for each task:

```
> 📌 **對應 task**：
> - Task 126 - 建立 c4 skill：讀 RSDC 畫出 C4 model，用 Structurizr 看圖（改寫規則）
> - Task 129 - 修正 check-skill run 261115.7 找到的 3 個 checker 缺陷（只提到，未動）
```

- Write each task that the reply does work on or gives information about.
- Write the line of each task as `> - Task N - <title>（<work>）`.
  Do not put `[[` and `]]` around `Task N`.
- For `<title>`, use the title of the task in the summary table of the tasks.
  If the title is long, you can remove words from it, but do not add or change words.
- For `<work>`, write the work that the reply did on the task.
  For a task that the reply only names, write `只提到，未動`.
- Put the lines that have `只提到，未動` after the other lines.
- If the reply is for no task, write only the line `> 📌 **對應 task**：無` after the horizontal rule.
- Do not write a different line after these lines.
- This rule does not apply to a commit message or to a file.

## Settings of This Agency

A change in the `common` skill group can make work for a Forge, or a `FAIL` in a check of a Forge.
For such a change, add an entry to [CHANGES.md](skill-groups/common/CHANGES.md).
Each Forge does the chore [follow-gestalt](chores/follow-gestalt.md) for these entries.

## Branches

The local `main` contains only the snapshots that go to GitHub.
Do not commit on it.

The commits before 2026-10-30 are in the tag `archive/master`.
The commits before each subsequent release are in `archive/<branch>-<yymmdd>`, for example `archive/m1-261030`.
A day can have more than one release or pull.
Then more tags keep the commits of that day, for example `archive/devbox-261113-1` and `archive/devbox-261113-pull`.
To find a hash that a document refers to, look in all these tags.

To publish, follow the steps of [publish-gestalt](chores/publish-gestalt.md).
A snapshot of [publish-gestalt](chores/publish-gestalt.md) also has no `Co-Authored-By` line.
