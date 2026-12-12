# Task 230 - check_tasks 的 rule 10 把表格裡別名連結的反斜線當成檔名

**Status**：
- 完成——check_tasks.py 與 check_chores.py 的 `WIKI_RE` 讀得懂表格裡 `[[檔名\|別名]]` 的寫法；兩個 repository 跑兩支 check 都 PASS

**Goal**：
- 表格的格子裡寫 `[[檔名\|別名]]` 時，check 認得出檔名，不把連結判成打不開。
  - Obsidian 在表格裡要用 `\|` 分開檔名與別名，否則 `|` 會被當成欄的分隔。

**Raised**：
- 2026-12-10，一個 Forge 的 Task 49 的表 2 把 triage-test-case 的連結改成只顯示 `tc<編號>_`，commit 時 check_tasks 的 rule 10 判定 16 個連結打不開

**Depends on**：
- —

**Related**：
- —

## 1. 背景

- check_tasks.py 的 rule 10 檢查 task 檔的每個 wikilink 都連到存在的檔。
- 它用 `WIKI_RE` 取出 `[[` 與 `]]` 之間的檔名：檔名停在 `]`、`|` 或 `#`。
- 表格裡的別名寫成 `[[檔名\|別名]]`，檔名後面多一個 `\`，所以取出的檔名是 `檔名\`，找不到這個檔。
  - 例如 `[[tc2345145_verify_poweron_time_20261208_152512_triage\|tc2345145_]]` 取出 `tc2345145_verify_poweron_time_20261208_152512_triage\`。
- check_chores.py 有同一個 `WIKI_RE`，有同樣的缺陷。

### 白話說明

- 在表格裡給連結一個短的名字時，要在 `|` 前面加 `\`。
- 檢查的 script 不知道這個寫法，把 `\` 當成檔名的一部分，以為連結壞了。
- 這次讓 script 認得 `\|`。

## 2. 結論

- 兩支 script 的 `WIKI_RE` 改成檔名也停在 `\`，別名的分隔符可以是 `|` 或 `\|`。
- 一般的 `[[檔名]]`、`[[檔名|別名]]` 與 `[[檔名#標題\|別名]]` 都取出正確的檔名。
- 沒有加 CHANGES.md 的 entry：這只是修掉誤判，Forge 不必做任何事。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ rule 10 判定打不開的連結，和取出檔名的 regex。
- ✅ 有沒有別的 script 用同一個 regex。

### 收集的資料

- rule 10 列出的 16 個連結都以 `\` 結尾，例如 `Task 49: [[tc2345145_verify_poweron_time_20261208_152512_triage\]]`。
- `WIKI_RE` 原本是 `!?\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]`。
- check_chores.py 的 `WIKI_RE` 完全相同。

### 要問使用者的問題

- ✅ 這個缺陷怎麼處理。
- ✅ 標題、範圍、狀態、放在摘要表的哪一張子表、要不要 CHANGES.md 的 entry、Raised 要不要連到那個 Forge。

### 使用者的回答

- 2026-12-10：先修 check_tasks.py 的 rule 10，再 commit 那個 Forge 的 Task 49。
- 2026-12-10：在 SkillsGestalt 開新 task 再 commit；一起修 check_chores.py；狀態 ✅；放在表 2.4；不加 CHANGES.md 的 entry；Raised 寫那個 Forge 的 Task 49，不連結。

## 4. 要做的

- ✅ Step 1 - check_tasks.py 的 `WIKI_RE` 改成 `!?\[\[([^\]|#\\]+)(?:#[^\]|]*)?(?:\\?\|[^\]]*)?\]\]`，前面加一行註解說明 `\|`。
- ✅ Step 2 - check_chores.py 的 `WIKI_RE` 改成一樣。
- ✅ Step 3 - 驗證（見「5. 驗證」）。

## 5. 驗證

- regex 對 `[[x_triage\|tc1_]]`、`[[Task 49]]`、`[[y|z]]`、`[[w#h\|q]]` 取出 `x_triage`、`Task 49`、`y`、`w`：✅
- 那個 Forge 與 SkillsGestalt 的 check_tasks 都 PASS（33 passed）：✅
- 那個 Forge 與 SkillsGestalt 的 check_chores 都 PASS（20 passed）：✅

## 6. 知識

### 適合寫成新 topic

- —

### 適合併進現有 topic

- —

### 不算知識

- Obsidian 在表格裡用 `\|` 分開 wikilink 的檔名與別名：這是 Obsidian 的寫法，不是本 workspace 的知識。

## 7. 日誌

### 2026-12-10

#### 當天摘要

- 修正
  - 那個 Forge 的 Task 49 表 2 用 `\|` 寫短的連結名，commit 被 check_tasks 的 rule 10 擋下。
  - 照使用者的回答修 check_tasks.py 的 `WIKI_RE`，再修 check_chores.py 的同一個 regex。
- 驗證
  - 兩個 repository 跑兩支 check 都 PASS。

#### 當天成果

- 狀態：完成——check_tasks.py 與 check_chores.py 的 `WIKI_RE` 讀得懂表格裡 `[[檔名\|別名]]` 的寫法；兩個 repository 跑兩支 check 都 PASS
- commit：開 task 與修正兩支 script 的同一個 commit。
