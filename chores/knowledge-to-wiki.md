# knowledge-to-wiki - 把 task 的知識寫進 LLM wiki

**Status**：使用中——使用者要求時，用 write-topic 把 task 的「適合寫成新 topic」與「適合併進現有 topic」寫進 LLM wiki，並在 task 寫回 ✅；SkillsGestalt 與每個 Forge 都能做。
**Started**：2026-12-19，知識的格式由 SkillsGestalt 定，每個 Forge 的 task 都一樣，所以 [[Task 235]] 把本 chore 從一個 Forge 搬來。
**When**：使用者要求把 task 的知識寫進 LLM wiki 時

## 1. 目的

- task 的「6. 知識」每個 topic 一個 `####` section；本 chore 把它們寫進共用的 wiki `{llmWikiDir}/write-topic/`，並在 task 記下已寫進。
- 知識由 skill [write-knowledge](../skill-groups/common/skills/write-knowledge/SKILL.md) 從 task 挑出來；本 chore 不挑，只把已寫好的放進 wiki。
- 用到 [write-topic](../skill-groups/common/skills/write-topic/SKILL.md)：它寫 topic 檔，`source: Task N` 時自己組出 `Task N @ <Forge 名稱>` 的 Source 連結。
  Forge 名稱是 workspace 根目錄的名稱，例如 `InvestForge`。
- 用 [gen_task_knowledge.py](../skill-groups/common/scripts/gen_task_knowledge.py) 產生清單 `dashboard/task-knowledge.md`；每個 workspace 有自己的清單。
- 「不算知識」不寫進 wiki。

## 2. 何時要做

- 使用者要求把某些 task 或 topic 的知識寫進 LLM wiki。
- 使用者沒指定 task 或 topic 時，先跑 `python {skillGroups.common}/scripts/gen_task_knowledge.py`，從 `dashboard/task-knowledge.md` 列出沒有 ✅ 的 topic，問使用者要寫哪幾個。

## 3. 怎麼做

### 3.1 開始前

1. 確認 `config.yaml` 的 `llmWikiDir` 是存在的資料夾，且 Obsidian 的 vault 清單有它；沒有的話，連結打不開，check_tasks 的 rule 10 也會 FAIL。
2. 讀 write-topic 的 SKILL.md。
3. 跑 `python {skillGroups.common}/scripts/gen_task_knowledge.py`，在 `dashboard/task-knowledge.md` 找出要寫的 topic；已有 ✅ 的不再寫。
   - 「知識更新」是 `—` 或 ⚠️ 的 task，先建議使用者用 write-knowledge 挑一次，再寫進 wiki。
   - 格子寫「N 項」的 section 是沒有 `####` 的舊格式：先照 [task-rules.md](../skill-groups/common/rules/task-rules.md) 把它分成 `####` section，再寫。

### 3.2 每個 topic

1. 取出 task 裡那個 `####` section 的內容。
2. 改掉只在 task 裡看得懂的字：
   - 「表 N」：把表一起搬過來，或寫出表的內容。
   - 「本 task」、「上面」、「這一節」：寫出指的是什麼。
   - 沒有年份的日期：補上年份。
   - Step 的號碼：寫出那一步做了什麼。
   - `[[Task N]]` 這類只在本 workspace 打得開的 wikilink：改成文字 `Task N @ <Forge 名稱>`。
3. 先檢查能不能併進現有的 topic，再決定寫成新 topic 還是併進。
   - 「適合寫成新 topic」的 section 也要檢查：列出 wiki 所有 topic 的標題與各節的 `##` 標題，例如 `grep -n "^## " "{llmWikiDir}/write-topic/"*.md`，比對主題。
   - 這次執行先寫好的新 topic 也在 wiki 裡，所以後面的 topic 也和它們比。
   - 有主題相近的 topic 時，讀它的內容，確認 section 放進去合適。
   - 新 topic：照 wiki 現有 topic 的命名取英文標題；標題不能有 `#`、`^`、`[`、`]`、`|`。
   - 併進：task 的「適合併進現有 topic」通常已寫了要併進哪一個；它也要確認那個 topic 還在、主題仍相近。
4. 列給使用者看：英文標題、新 topic 或併進哪一個、改掉的字；使用者同意後才寫。
   - 「適合寫成新 topic」的 section 找到可以併進的 topic 時，建議併進，寫出是哪個 topic 與原因，由使用者決定。
5. 照 write-topic 的 SKILL.md 跑它，prompt 給 `Chinese`、`title: <英文標題>`、`source: Task N`、`content: <改過的內容>`。
   - 原本就是 Markdown 連結的保留原樣；只有單獨的網址寫成 `<https://...>` 一行。
6. 在 task 那一節的第一項寫 `- ✅ 已寫進 <topic 的連結>（yyyy-mm-dd，chore knowledge-to-wiki）`；併進的寫 `- ✅ 已併進`。
   - 原本在「適合寫成新 topic」、改成併進的 section，搬到「適合併進現有 topic」，第一項寫 `- ✅ 已併進`；搬走後 `###` 沒有 section 時寫 `—`。
   - topic 的連結用 `python {skillGroups.common}/scripts/obsidian_link.py "<topic 檔的路徑>" --md` 產生。

### 3.3 結束

1. 重跑 `python {skillGroups.common}/scripts/gen_task_knowledge.py`，確認這次寫的 topic 前面都有 ✅。
2. 跑 `AGENTS.md` 給的 check_tasks 指令。
3. 在 `dashboard/chore-summary.md` 的執行紀錄加一筆：寫了哪些 topic、新 topic 或併進、commit；改「上次執行」。
4. 跑 `AGENTS.md` 給的 check_chores 指令。
5. 用 `commit_own.py` commit 改過的 task、`dashboard/task-knowledge.md` 與 `dashboard/chore-summary.md`，subject 是 `chore knowledge-to-wiki: <寫了哪些 topic>`。
   - wiki 不在 workspace 的 git 裡，不用 commit。

## 4. 驗證

- 每個 topic 在 LLM wiki 打得開，Source 是 `Task N @ <Forge 名稱>`，點得回 task。
- task 那一節的第一項是 ✅ 與 topic 的連結；`dashboard/task-knowledge.md` 那個 topic 前面有 ✅。
- check_tasks 與 check_chores 都 PASS。

## 5. 與其他 task、chore 的關係

- [[Task 256]]：把本 chore 從 `write-task-knowledge` 改成現在的名稱，並建立 write-knowledge。
- [[Task 235]]：把本 chore 從一個 Forge 搬來。
- [[Task 234]]：write-topic 接受 `source: Task N`。
- [[Task 233]]、[[Task 227]]：task 的「6. 知識」的格式。
- 那個 Forge 的 Task 53、Task 54.2 與 Task 54.3：寫 script、比較做法後決定用 chore 而不是新的 skill，以及建立本 chore。
