# Task 141 - 決定 mermaid-view mod 的去留與 source 的位置

**Status**：
- 完成——MermaidView 已從 repo 與這台電腦移除；`STE_FAILS` 改成 `True`，SkillsGestalt 的 3 份 RSDC 都通過，gen-rsdc-app、gen-rsdc-skill 與 imp-app 跟著改。

**Goal**：
- 決定 mermaid-view mod 的去留：找到 mod 的 source，或從系統移除 mod。
- 使用者決定把整個 MermaidView 移除（2026-11-28）：
  - repo 刪掉 MermaidView-RSDC.md 與中文版，引用它們的檔跟著改。
  - 這台電腦的 Quick Action 與 Drawing Files 移到垃圾桶。
  - 原本的「source 放在哪裡」、「轉成新格式」與「改成 STE」三項不必做。
- `check_rsdc.py` 的 `STE_FAILS` 改成 `True`：RSDC 不是 STE 時是 `[FAIL]`；RSDC-Standard.md 的 261121 一節、check-rsdc 的 SKILL.md 與中文版跟著改，CHANGES.md 告訴 Forge。

**Raised**：
- 2026-11-18，做 [[Task 132.5]] 的盤點時找到；使用者決定把 MermaidView 移出 132.5，另開 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 132.5]] - 舊格式的 RSDC 改成新格式 | 把 MermaidView 移到這裡；MermaidView-RSDC 照它的做法轉成新格式。 |
| [[Task 132.11]] - c4 畫單一檔的 component，並可指定 C4 Dir | 改 c4 的單一檔 component 規則，Quick Action 也用到。 |
| [[Task 161.5]] - SkillsGestalt 的 4 份 RSDC 改成 STE | 把 MermaidView-RSDC 改成 STE 與 `STE_FAILS` 改成 `True` 移到這裡；它已在 2026-11-28 完成，Step 5 不必再等它。 |

## 1. 背景

- `MermaidView-RSDC.md` 還是舊格式；[[Task 132.5]] 要先對它的 source 跑 c4，再轉成新格式。
- 盤點時找到的 source：
  - Quick Action：Python 嵌在 `~/Library/Services/顯示 Mermaid 圖.workflow/Contents/document.wflow` 的 COMMAND_STRING 裡，是 XML escape 過的 heredoc。
  - Drawing Files：`~/Library/Application Support/mermaid-view/` 下的 `mermaid-view.js`、`mermaid-view.css` 與 `mermaid.min.js`。
  - mod：RSDC 的 3.3 寫在 `~/.claude/dev-mods/438db5fa-…/mermaid-view/`，但 `~/.claude/dev-mods` 是空的，`register.tsx` 與 `tests/regen_fixtures.py` 都找不到。
- c4 只吃一個目錄，source 是從那個目錄起算的路徑，所以現在讀不到這三處。
- [[Task 161.5]] 把另外 3 份 RSDC 改成 STE，MermaidView-RSDC 照同樣的做法改：
  - 審核頁的格式已寫進 asd-ste 的 Step 6：每項只寫短標題，底下一句一個 sub item，英文引文後面加中文，只有 sub item 有方框。
  - STE 字典的替代字裡有 (TN) 的字，例如 failure、classification，保留為技術字。
  - 換成核准字會讓意思改變的字，例如 guess、pass、fail、darker，使用者在審核時都選了保留原字，列為技術字。
  - 取代原檔之後，以 `draft.py dependents` 找出記錄它的文件，例如 SkillCompiler-RSDC 有 4 份 README 記錄它，都要重記。
  - 其他 3 份 RSDC 都已是 STE，所以 `STE_FAILS` 改成 `True` 只等 MermaidView-RSDC。
- 盤點也看到：mod 一旦拿掉，Dataflow 的「Find the documents」沒有 component 執行；Execution Flow 有一張手畫的 Highlight 圖；頁面內的 action 都不呼叫伺服器，model 會沒有 dynamic view；2.1 的 **Component** 是流程圖的節點，和 C4 的 component 撞名。

## 2. 結論

- mod 的 source 找不到，使用者決定把整個 MermaidView 移除：repo 的 RSDC 刪掉，這台電腦的檔移到垃圾桶。
- 移除之後，SkillsGestalt 的 RSDC 都是 STE，所以 `STE_FAILS` 在本 task 改成 `True`。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ mod 的 source：在其他機器、git 歷史或備份裡找。

### 收集的資料

- mod 的 source 找不到：
  - RSDC 寫的 `~/.claude/dev-mods/438db5fa-…/mermaid-view/` 不在；`~/.claude/dev-mods` 只有一個空的目錄。
  - 做 mod 的 session 438db5fa 在 2026-11-13 被刪除，它的對話紀錄也不在。
  - git 的所有 tag 都沒有 `register.tsx` 或 `regen_fixtures.py`；`~/.claude/plugins` 與 Spotlight 也找不到。
  - Time Machine 無法掛上備份磁碟。
- Quick Action 與 Drawing Files 還在：`~/Library/Services/顯示 Mermaid 圖.workflow`（20K）與 `~/Library/Application Support/mermaid-view/`（3.4M，`mermaid-view.js`、`mermaid-view.css`、`mermaid.min.js`）。
- repo 裡引用 MermaidView 的檔：`mods/mermaid-view/` 的兩份 RSDC、reformat-md 的 SKILL.md（3 處以 `MermaidView-RSDC-tw.md` 為例）、asd-ste 的 README 與中文版（`README.mermaid.html` 一行）、`.gitignore` 的 `*.mermaid.html`；`reformat_md.py` 與 `test_reformat.py` 只把 mermaid-view 當成小寫開頭的字的例子。
- `STE_FAILS` 在 `check_rsdc.py` 第 133 行；RSDC-Standard.md 的 261121 一節說它目前只給 `[WARN]`。

### 要問使用者的問題

- ✅ 找不到 mod 的 source 時，是否把 mod 從系統移除，連帶「Find the documents」與 `/mermaid` 入口一起改。
- ✅ source 放在哪裡：例如把 Quick Action 的 Python、Drawing Files 與 mod 複製成一個目錄給 c4 讀，以及它和 `~/Library` 裡的檔怎麼保持一致。
- ✅ Quick Action 還在用嗎。
- ✅ MermaidView-RSDC 刪掉還是歸檔，`~/Library` 的檔怎麼處理，`STE_FAILS` 在本 task 做嗎。

### 使用者的回答

- 使用者回答 6 個問題：
  - mod：從系統移除；Quick Action 也不用了，整個 MermaidView 都移除。
  - source 的位置：選了放進 repo，但整個移除之後就不必放。
  - MermaidView-RSDC.md 與中文版：從 repo 刪掉，git 歷史與 archive tag 保留舊版。
  - `~/Library` 的 Quick Action 與 Drawing Files：移到垃圾桶，移之前先給使用者看要移的檔。
  - `STE_FAILS` 改成 `True`：在本 task 做。

## 4. 要做的

- ✅ Step 1 - 找 mod 的 source：在其他機器、git 歷史或備份裡；找不到時，決定 mod 從系統移除，連帶「Find the documents」與 `/mermaid` 入口一起改。
- ✅ Step 2 - 移除 MermaidView：先給使用者看 `~/Library` 要移的檔，再移到垃圾桶；repo 刪掉 `mods/mermaid-view/` 的兩份 RSDC；reformat-md 的 SKILL.md 換一個例子，asd-ste 的 README 與中文版拿掉 `README.mermaid.html` 那一行，`.gitignore` 拿掉 `*.mermaid.html`；記憶裡的 mermaid-view 一筆刪掉；各 skill 照 README 的 When the Skill Is Changed 檢查。
- ✅ Step 3 - 把 `check_rsdc.py` 的 `STE_FAILS` 改成 `True`，改 RSDC-Standard.md 的 261121 一節、check-rsdc 的 SKILL.md 與中文版，在 CHANGES.md 加一項；重記記錄 RSDC-Standard.md 的檔；gen-rsdc-app、gen-rsdc-skill 與 imp-app 的 STE 一步跟著改。

## 5. 驗證

- repo 裡 `git grep -i mermaid-view` 只剩 `reformat_md.py` 與 `test_reformat.py` 的例子；`~/Library` 沒有 MermaidView 的檔。
- `STE_FAILS` 是 `True` 之後，`check_rsdc.py --rsdc` 對 SkillsGestalt 的每份 RSDC 都沒有 STE 的 FAIL。
- 2026-11-28 的結果：
  - `git grep -i mermaid-view` 只剩 `reformat_md.py` 與 `test_reformat.py` 的例子；`~/Library` 沒有 MermaidView 的檔。
  - `check_rsdc.py --rsdc --c4`：ReviewPage、Home 與 SkillCompiler 都是 PASS；`check_rsdc.py --standard` 是 PASS。
  - 測試 app `experiment/UnitConv173` 的 RSDC 不是 STE，現在是 STE 的 FAIL，這正是改成 `True` 的效果；下一次 imp-app 的測試會換掉它。
  - `run_skill_checks.py` 對 check-rsdc、gen-rsdc-app、gen-rsdc-skill、imp-app、reformat-md 與 asd-ste 都沒有 FAIL；WARN 是 check_change_tree 要求說明沒改的檔，寫在 commit message。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-18

#### 當天摘要

- 提出
  - [[Task 132.5]] 的盤點找到 mermaid-view 的 source 分散、mod 的 source 不見；使用者決定另開 task。

#### 當天成果

- 狀態：尚未開始——mermaid-view 的 source 分散在三處，mod 的 source 已不在這台電腦，c4 讀不到；要先決定 mod 的去留與 source 放在哪裡，MermaidView-RSDC 才能轉成新格式。
- 本檔記下 Goal、背景與 3 個 step；還沒有本 task 的 commit。

### 2026-11-27

#### 當天摘要

- 收到 [[Task 161.5]] 的兩項
  - MermaidView-RSDC 等本 task 轉成新格式之後再改成 STE，`STE_FAILS` 也等它是 STE 之後才改成 `True`；Goal、要做的、驗證與 Related 跟著加。

#### 當天成果

- 狀態：尚未開始——mermaid-view 的 source 分散在三處，mod 的 source 已不在這台電腦，c4 讀不到；要先決定 mod 的去留與 source 放在哪裡，MermaidView-RSDC 才能轉成新格式。
- commit：`100a7ac8` 收到 [[Task 161.5]] 的兩項；這個 commit 只在本機的 repository。

### 2026-11-28

#### 當天摘要

- 收到 [[Task 161]] 與 [[Task 161.5]] 完成
  - Related 的 [[Task 161.5]] 那一列改成不必再等；「背景」加上 [[Task 161.5]] 的做法。
- 規劃：移除 MermaidView
  - mod 的 source 找不到：dev-mods 是空的，做 mod 的 session 438db5fa 在 2026-11-13 被刪除；使用者回答 6 個問題，整個 MermaidView 移除，`STE_FAILS` 在本 task 改成 `True`。
- Step 2 完成：移除 MermaidView
  - `~/Library` 的 Quick Action 與 Drawing Files 移到垃圾桶；repo 刪掉兩份 RSDC，reformat-md、asd-ste 的 README 與 `.gitignore` 跟著改；記憶的 mermaid-view 一筆刪掉。
  - 6 份 task 檔指向 MermaidView-RSDC 的連結改成檔名的文字。
- Step 3 完成：`STE_FAILS` 改成 `True`
  - 使用者選了一起改三個 skill：gen-rsdc-app 與 gen-rsdc-skill 的 STE 檢查必須通過，只有用字警告可以附原因留下；imp-app 的 doc 多一句。
  - RSDC-Standard.md 的 261121 一節、check-rsdc 的 SKILL.md 與它們的中文版跟著改，CHANGES.md 加一項；記錄 RSDC-Standard.md、`check_rsdc.py` 與 gen-rsdc-app 的檔都重記。

#### 當天成果

- 狀態：完成——MermaidView 已從 repo 與這台電腦移除；`STE_FAILS` 改成 `True`，SkillsGestalt 的 3 份 RSDC 都通過，gen-rsdc-app、gen-rsdc-skill 與 imp-app 跟著改。
- 結果見 `5. 驗證`。
- commit：`5ae6609b` 收到 [[Task 161]] 完成、`7c82df25` 規劃、`46dd3cc6` Step 2，以及本次的 Step 3 與完成；這些 commit 都只在本機的 repository。
