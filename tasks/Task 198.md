# Task 198 - 把「問問題」的規則從 memory 移到 AGENTS

**Status**：
- 完成——`AGENTS-tmp.md` 有了清單式的 `## Questions`：何時問、不問的情況、問什麼、題數、loop 與 subagent；`AGENTS.md` 重寫，`CHANGES.md` 加一條，memory 拿掉規則；只讀 AGENTS.md 的 subagent 8 題都答對。

**Goal**：
- 「改動前先問問題」的規則寫在 `AGENTS-tmp.md`，不再只在這台電腦的 memory。
  - 規則包括：改內容之前先問至少 5 個問題，分兩輪問；loop 或一次做好幾步時，在開始前一次問完，執行中不問。
  - memory 拿掉這條規則，其他 memory 不再連到它。

**Raised**：
- 2026-12-01，使用者問 loop 時為何還問問題，決定把 memory 的「改動前先問 5 個問題」與 loop 的例外移到 `AGENTS-tmp.md`

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 183]] - AGENTS 的兩處不清楚：發佈的 commit 與新的 skill | 同樣改 `AGENTS-tmp.md`，再由 `gen_config.py` 重寫 `AGENTS.md`，`CHANGES.md` 請 Forge 跑它。 |
| [[Task 177]] - AppDock：把 imp-home 的 seed 做成所有 Forge 共用的 home app | 它的 loop 在 Steps 2 到 6 之前先答了 6 題，這是 loop 例外的來源。 |

## 1. 背景

- 規則現在只在 memory 的 `ask-five-questions-before-changes.md`：改內容之前先問至少 5 個問題，分兩輪問，使用者說「好」也不跳過。
- 它由 2026-10-11 的一個 session 依使用者的話寫成；「沒寫明的情況有疑問就先問」等延伸是那個 session 加的。
- 2026-12-01 使用者問 loop 時為何還問問題；memory 因此加了一段 loop 的例外：loop 開始前一次問完，執行中不問。
- memory 只在這台電腦，別的 clone 與 Forge 看不到；所以使用者決定把規則移到 `AGENTS-tmp.md`。
- 另外 4 個 memory 以 `[[ask-five-questions-before-changes]]` 連到它：`read-skill-readme-before-changing`、`task-todo-planning-step`、`spike-can-answer-question`、`rule-wording-follow-not-write-to`。

### 白話說明

AI agent 改檔之前要先問使用者幾個問題，這條規則現在只記在這台電腦的 AI 記憶裡（memory）。
別台電腦、別的 workspace 的 AI 看不到它，而且它寫得太寬，連一次做好幾步的 loop 也每步停下來問。
這個 task 把規則寫進每個 workspace 都會讀的 AGENTS 守則，寫清楚 loop 前一次問完，再從記憶裡拿掉。
目前只開了 task，還沒開始。
一句話：把「改動前先問問題」從這台電腦的記憶，搬進所有 workspace 的守則。

## 2. 結論

- `AGENTS-tmp.md` 在 `## Replies` 之後加了 `## Questions`，5 個 item：何時問、不問的情況、問什麼、題數、loop 與 subagent。
- 改 repository 裡的檔之前問至少 5 題；spike、讀檔、回答、commit、附帶的改動、chore 的 step 與使用者明說不用問時不問。
- loop 與一次做好幾個 step 時，開始前合計問至少 5 題，含每步要不要 commit；subagent 由啟動它的 session 先問。
- memory 的 `ask-five-questions-before-changes.md` 刪掉，其他 memory 改指 AGENTS.md 的 `## Questions`。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ memory 的規則與 4 個連到它的 memory 各怎麼寫，哪些句子要搬、哪些不要。
- ✅ `AGENTS-tmp.md` 適合放在哪一節，與 task 的「規劃」、spike 的寫法有沒有重疊。

### 收集的資料

- `AGENTS-tmp.md` 沒有一節講問問題；task 的「規劃」與 spike-rules.md 都沒寫題數，不重疊。
- 4 個 memory 都只在 Related 連到它；只有 `read-skill-readme-before-changing` 多一項「Still ask the five questions」。
- memory 的 Why 記著來源：2026-10-11 使用者說「好，更新 task-20.md」，agent 直接改，使用者回「改動時，先我問至少5個問題」。

### 要問使用者的問題

- ✅ 規則放在 `AGENTS-tmp.md` 還是 `AGENTS.shared.md`。
- ✅ loop 的例外要不要一起搬；其他 memory 的連結要不要一起改。
- ✅ memory 何時拿掉。
- ✅ 規則在 AGENTS 的寫法：節名、哪些情況算「改內容」、commit 算不算、使用者指定別的題數時怎麼辦。
- ✅ subagent 驗證指出的 4 處不清楚要不要補。

### 使用者的回答

- 放在 `AGENTS-tmp.md`，所有 Forge 都用；所以要寫 `CHANGES.md`。
- loop 的例外一起搬。
- 另外 4 個 memory 對它的連結一起改。
- `AGENTS-tmp.md` 改好、`gen_config.py` 重寫 `AGENTS.md` 之後，才從 memory 拿掉，中間不留空窗。
- 新節 `## Questions` 放在 `## Replies` 之後。
- 改 repository 裡的檔算改內容，含 skill、task、chore；spike 不算，讀檔、回答問題、commit 也不算。
- 使用者對一個要求指定別的題數，只用在那個要求；明說不用問才不問，「直接改」這類說法仍要問。
- 寫進「使用者說做，只是同意做，不是同意怎麼做」，這是 2026-10-11 定規則的原因。
- loop 與一次做好幾個 step 都算；開始前合計至少問 5 題，包括每步要不要 commit。
- subagent 不能問，由啟動它的 session 先問完；subagent 遇到沒有明顯預設的新決定，停下來寫進報告。
- script 產生的檔、twin、hook 擋下後的修正算在問過的改動裡，chore 的 step 照 chore 做，都不另外問。
- memory 的檔刪掉，4 個連結改指 AGENTS.md 的 `## Questions`。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
- ✅ Step 2 - 改 `AGENTS-tmp.md`，`gen_config.py` 重寫 `AGENTS.md`，`CHANGES.md` 加一條。
- ✅ Step 3 - 從 memory 拿掉規則，改 4 個 memory 的連結與 `MEMORY.md`。
- ✅ Step 4 - 驗證，使用者決定之後 commit，結案。

## 5. 驗證

- 派一個只讀新 AGENTS.md 的 subagent，問它：改檔前要不要先問、問幾題；loop 時何時問；兩題都不必推論就答對。
- memory 資料夾裡沒有連到 `ask-five-questions-before-changes` 的連結。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 規則寫進 `AGENTS-tmp.md`，不必另寫 topic。

## 7. 日誌

### 2026-12-01

#### 當天摘要

- 開 task
  - 使用者問 loop 時為何還問問題，先在 memory 加了 loop 的例外，再決定把規則移到 `AGENTS-tmp.md`；分兩輪答了 6 題。
- 改 AGENTS 與 memory
  - 使用者再答 8 題；`AGENTS-tmp.md` 加了 `## Questions`，`check_ste.py` 量出兩句過長，各拆成兩句。
  - `gen_config.py` 重寫 `AGENTS.md`，`CHANGES.md` 加一條；Work Branch and Commits 一段超過 6 句，改之前就有，不動。
  - memory 刪掉 `ask-five-questions-before-changes.md`，3 個連結改指 `## Questions`，`read-skill-readme-before-changing` 拿掉那一項。
- 驗證
  - 只讀 AGENTS.md 的 subagent 8 個情境都答對，見表 1；它指出的不清楚處，使用者再答 4 題補上。
- 改成清單
  - 使用者要改成 item 與 sub item，再答 6 題：5 個 item，item 是不粗體的句子，開頭不留摘要，不問的情況集中成一個 item。
  - 使用者看過後接受，commit 並結案。

#### 當天成果

- 狀態：完成——`AGENTS-tmp.md` 有了清單式的 `## Questions`：何時問、不問的情況、問什麼、題數、loop 與 subagent；`AGENTS.md` 重寫，`CHANGES.md` 加一條，memory 拿掉規則；只讀 AGENTS.md 的 subagent 8 題都答對。

**表 1：只讀 AGENTS.md 的 subagent 的答案**

| 情境 | 答案 | 推論 |
| --- | --- | --- |
| 「好，更新 Task 20 的 Goal」 | 先問至少 5 題 | 沒有 |
| 「改這個 skill，問我 3 題」 | 問 3 題，下一個要求回到 5 題 | 小：同一個要求到哪裡為止 |
| 「直接改，不用問」 | 不問 | 小：只說「直接改」時不清楚，已補 |
| 開新的 spike 試一個指令 | 不問 | 小：spike 檔也是檔 |
| 「commit」 | 不問 | 小：hook 擋下後的修正，已補 |
| `/loop` 做 Steps 2 到 5 | 開始前問完，含 commit；有明顯預設就照預設 | 小：題數算法，已補 |
| 讓 subagent 改檔 | 啟動它的 session 先問 | 小：subagent 遇到新決定，已補 |
| 工具一次最多問 4 題 | 分兩輪 | 沒有 |
