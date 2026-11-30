# Task 183 - AGENTS 的兩處不清楚：發佈的 commit 與新的 skill

**Status**：
- 尚未開始——由 [[Task 180]] 的驗證開出，還沒收集資料。

**Goal**：
- 只讀 AGENTS.md 的 agent，對下面兩件事不必推論。
  - 發佈：AGENTS 不許用自己的 script commit，publish-gestalt 卻由 `publish_snapshot.py` commit；讀者知道這是允許的例外。
  - 新的 skill：「Before you change a skill」包不包括寫一個新的 skill，讀者一讀就知道。

**Raised**：
- 2026-11-29，Task 180 的 Step 3，只讀 AGENTS.md 的 subagent 指出：不許用自己的 script commit，發佈卻由 publish_snapshot.py commit；「Before you change a skill」包不包括寫新的 skill，不清楚

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 180]] - 縮短 AGENTS：刪掉別處已說的行 | 它的 Step 3 由 subagent 找到這兩處。 |
| [[Task 158.18]] - commit 前不 commit 就跑 hook 的檢查 | 它加了「Do not stage or commit with `git add`, `git commit` or a script of your own」。 |

## 1. 背景

- [[Task 180]] 的 Step 3 讓一個 subagent 只讀新的 AGENTS.md，答 8 個情境，都答對；它另外指出兩處不清楚。
- AGENTS.md L107（`AGENTS-tmp.md` L112）不許用 `git add`、`git commit` 或自己的 script stage 或 commit；L195（`AGENTS.shared.md` L28）要你照 publish-gestalt 發佈，而 `publish_snapshot.py` 用 `git commit-tree` 做快照的 commit，不經過 hook。
- AGENTS.md L68（`AGENTS-tmp.md` L73）說「Before you change a skill, read its `README.md`, if it has one, and skill-writing.md」；寫一個新的 skill 算不算 change，subagent 判斷算，但說要讀者自己推。

### 白話說明

AGENTS.md 是給 AI agent 看的工作守則，另一個 task 請一個只讀這份守則的 subagent（另外派出的 AI 助手）來測試它寫得清不清楚。
它指出兩處要自己推論：守則不許用自己的 script（自動處理檔案的小程式）做 commit（把改動存進版本紀錄），發佈流程卻正是用 script 做 commit。
另一處是守則說改 skill（給 AI agent 照著做的一份操作說明）前要先讀幾份文件，但沒說寫一個新的 skill 算不算「改」。
這個 task 要把這兩處寫清楚，讓讀者不必猜。
目前還沒開始，還沒收集資料。
下一步是查發佈流程實際做哪些 commit、寫新 skill 的流程怎麼說，再問使用者兩處各要怎麼改寫。
一句話：把守則裡兩處要靠推論的地方寫清楚，讓 agent 一讀就懂。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ `publish-gestalt.md` 與 `publish_snapshot.py` 做哪些 commit，與 L107 衝突的是哪幾個。
- ⬜ 寫新 skill 的流程：`gen-skill` 與 `skill-writing.md` 已經怎麼說。

### 收集的資料

—

### 要問使用者的問題

- ⬜ 兩處各要怎麼改寫，改在 `AGENTS-tmp.md` 還是 `AGENTS.shared.md`。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 收集資料，問完「要問使用者的問題」。

## 5. 驗證

- 派一個只讀新 AGENTS.md 的 subagent，問它發佈時能不能用 `publish_snapshot.py` commit、寫新 skill 前要不要讀 `skill-writing.md`，兩題都不必推論就答對。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-29

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 開 task

- 使用者在 [[Task 180]] 結案前，選擇另開一個 task 處理 subagent 指出的兩處不清楚。
