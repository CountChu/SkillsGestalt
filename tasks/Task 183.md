# Task 183 - AGENTS 的兩處不清楚：發佈的 commit 與新的 skill

**Status**：
- 完成——AGENTS 寫明 chore 的 step不是自己的 script，發佈與 pull 的 chore 照它們給的指令寫 git；「Before you change a skill」改成「write or change」；只讀新 AGENTS.md 的 subagent 4 題都答對，兩處小推論由使用者接受。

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

- `AGENTS-tmp.md` 在不許自己 commit 那一行之後，加兩句：chore 的 step不是自己的 script，所以發佈與 pull 的 chore 照它們給的指令與 script 寫 git；Forge 的 publish-forge 與 pull-forge 也適用。
- 「Before you change a skill」改成「Before you write or change a skill」。
- `gen_config.py` 重寫 `AGENTS.md`，`CHANGES.md` 請 Forge 跑 `gen_config.py`。
- 只讀新 AGENTS.md 的 subagent 4 題都答對；`git commit-tree`、`rebase`、`tag` 沒被點名，新的 skill 沒有 `README.md`，這兩處要從字面推，使用者接受，不再加字。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ `publish-gestalt.md` 與 `publish_snapshot.py` 做哪些 commit，與 L107 衝突的是哪幾個。
- ✅ 寫新 skill 的流程：`gen-skill` 與 `skill-writing.md` 已經怎麼說。

### 收集的資料

- AGENTS.md 現在的行號：不許自己 commit 的是 L101（`AGENTS-tmp.md` L109），叫你照 publish-gestalt 發佈的是 L191（`AGENTS.shared.md` L28），「Before you change a skill」是 L62（`AGENTS-tmp.md` L70）。
- 不經過 `commit_own.py` 與 hook 寫進 git 的，有表 1 的四種；都是 chore 的step，不是 agent 自己寫的 script。
  - Forge 的 publish-forge 與 pull-forge 也用 `publish_snapshot.py`，它們的 template 在 `skill-groups/common/templates/forge/chores/`；所以這個例外不只 SkillsGestalt 有，`AGENTS-tmp.md` 可以寫。
  - publish-gestalt 的紀錄那一筆（第 6 步）仍用 `commit_own.py`，經過 hook。
- 寫新的 skill：
  - gen-skill 的 Step 0 確認 `skill-writing.md` 在，Step 3 與 Step 5 照它寫，Step 5 也把它記進 header quote；用 gen-skill 寫，一定會讀到它。
  - `skill-writing.md` L10 說「You use these rules when you write a skill」，write 包括寫新的。
  - AGENTS.md 沒說寫新的 skill 要用 gen-skill；不用 gen-skill 手寫的 agent，只看到 L62 的「change a skill」。
  - 新的 skill 一開始沒有 `README.md`，L62 的「if it has one」剛好說得通，但讀者要自己推。

**表 1：不經過 `commit_own.py` 與 hook 寫進 git 的動作**

| 誰 | 做什麼 | 怎麼做 |
| --- | --- | --- |
| `publish_snapshot.py publish` | 在 `main` 做快照的 commit，推到 GitHub | `git commit-tree`、`git update-ref`、`git push` |
| `publish_snapshot.py publish` | work branch 從快照重新開始的 commit | `git commit-tree`、`git update-ref` |
| pull-gestalt 第 5 到 7 步 | 存舊歷史的 tag，`main` 移到 `origin/main`，work branch rebase 上去 | `git tag -a`、`git branch -f`、`git rebase` |
| publish-gestalt 與 pull-gestalt 最後一步 | 備份整個 repo | `git bundle create` |

### 要問使用者的問題

- ✅ 兩處各要怎麼改寫，改在 `AGENTS-tmp.md` 還是 `AGENTS.shared.md`。

### 使用者的回答

- 發佈的例外：在「Do not stage or commit with `git add`, `git commit` or a script of your own」之後加一句，點名例子，用通稱「the publish and pull chores」，因為 Forge 的 chore 叫 publish-forge 與 pull-forge。
- 例外放在 `AGENTS-tmp.md`：Forge 也用 `publish_snapshot.py`。
- 新的 skill：「Before you change a skill」改成「Before you write or change a skill」。
- 改完：`gen_config.py` 重寫 `AGENTS.md`，`CHANGES.md` 加一條；派只讀新 AGENTS.md 的 subagent 驗證；問了再 commit。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
- ✅ Step 2 - 改 `AGENTS-tmp.md` 的兩處，`gen_config.py` 重寫 `AGENTS.md`，`CHANGES.md` 加一條。
- ✅ Step 3 - 派只讀新 AGENTS.md 的 subagent 驗證。
- ✅ Step 4 - 使用者決定之後 commit，結案。

## 5. 驗證

- 派一個只讀新 AGENTS.md 的 subagent，問它發佈時能不能用 `publish_snapshot.py` commit、寫新 skill 前要不要讀 `skill-writing.md`，兩題都不必推論就答對。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 兩處的寫法都寫進 `AGENTS-tmp.md`，不必另寫 topic。

## 7. 日誌

### 2026-11-29

#### 當天摘要

- 開 task
  - 使用者在 [[Task 180]] 結案前，選擇另開一個 task 處理 subagent 指出的兩處不清楚。

#### 當天成果

- 狀態：尚未開始——由 [[Task 180]] 的驗證開出，還沒收集資料。

### 2026-12-01

#### 當天摘要

- 收集資料與問題
  - 不經過 `commit_own.py` 寫 git 的有四種，見表 1；Forge 的 publish-forge 與 pull-forge 也用 `publish_snapshot.py`。
  - 使用者分兩輪答了 6 題，見「使用者的回答」。
- 改 AGENTS
  - `AGENTS-tmp.md` 改成「Before you write or change a skill」，並在不許自己 commit 那一行之後加兩句；`check_ste.py` 量出原本的一句有 29 個字，拆成兩句後 PASS。
  - `gen_config.py` 重寫 `AGENTS.md`；`check_md_style.py` 與 `gen_config.py --check` 是 PASS；`CHANGES.md` 加一條。
- 驗證
  - 只讀新 AGENTS.md 的 subagent 4 題都答對，見表 2；兩處小推論，使用者接受，結案。

#### 當天成果

- 狀態：完成——AGENTS 寫明 chore 的 step不是自己的 script，發佈與 pull 的 chore 照它們給的指令寫 git；「Before you change a skill」改成「write or change」；只讀新 AGENTS.md 的 subagent 4 題都答對，兩處小推論由使用者接受。

**表 2：只讀新 AGENTS.md 的 subagent 的答案**

| 問題 | 答案 | 推論 |
| --- | --- | --- |
| 發佈時 script 用 `git commit-tree` 在 `main` 與 work branch commit，可以嗎 | 可以 | 小：`commit-tree` 沒被點名 |
| pull 時 `git rebase` 與 `git tag`，可以嗎 | 可以 | 小：歸進 commands |
| 寫新的 skill 前讀哪些檔 | `skill-writing.md` | 小：新的 skill 沒有 `README.md` |
| 用自己寫、呼叫 `git commit` 的 script commit，可以嗎 | 不可以 | 沒有 |
