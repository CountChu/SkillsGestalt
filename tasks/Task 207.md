# Task 207 - 修正 check-skill run 261202.3 找到的 2 個 checker 缺陷

**Status**：
- 尚未開始——表 1 列了 6 個問題，還沒有收集資料。

**Goal**：
- 表 1 的每一個缺陷都決定改不改，要改的就改。
  - 改 check-skill 時照它 README 的 When the Skill Is Changed，改完以 clean-checkpoints 的舊版試跑，確認找得到這兩類問題。

**Raised**：
- 2026-12-02，[[Task 202]] Step 3 與 Step 4 的 check-skill run 261202.3 與 261202.4 找到，使用者決定另開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 202]] - 修正 clean-checkpoints 在 check-skill run 261201.3 的既有 finding | 它 Step 3 的 check-skill run 261202.3 找到表 1，finding 4.1 與 6.1 由它的 Step 4 修。 |
| [[Task 140]] - 修正 check-skill run 261118.4 找到的 3 個 checker 缺陷 | 也是 check-skill 的 checker 缺陷。 |
| [[Task 206]] - 修正 gen-rsdc-app 在 check-skill run 261202.1 的 finding | 它表 2 的 checker defect 是本 task 表 1 的第 4 項。 |

## 1. 背景

- check-skill run 261202.3 檢查 clean-checkpoints，有兩個 finding 是 AI 自己讀才找到，沒有 `scan_skill.py` 的 fact 支持。
- run 261201.3 檢查同一個 Dataflow 時判通過，漏了 6.1。
- run record 與 review page 在 `database/` 與 `checkpoints/`，git 不收，只在這台電腦。

**表 1：checker 缺陷**

| # | 位置 | 缺陷 | 漏掉或只靠人讀的 finding |
| --- | --- | --- | --- |
| 1 | `scan_skill.py` | 不記 `# CONFIGURATION` 定義的 term 在內文被寫成原始路徑的地方 | 4.1：clean-checkpoints 定義了 Checkpoints，4 行仍寫 `checkpoints\` |
| 2 | check 6 的 fact | 沒有 fact 找出指令用到 Run Number、但從 `step_0.yaml` 只有虛線或沒有箭頭的 step | 6.1：Step 1 到 Step 3 用 Run Number，圖上只有虛線或沒有箭頭 |
| 3 | check 5 的準則 | 沒有準則檢查指令參數的引號在各 shell 能否照原樣傳過去；`save_step.md` 與 asd-ste 的 `--json` 例子也用單引號包 JSON | run 261202.4 的 5.1：clean-checkpoints `SKILL.md` L175 的 `--json confirmed='[...]'` 在 Windows PowerShell 5.1 會丟掉內層雙引號 |
| 4 | `scan_skill.py` | 把 frontmatter 的用法也算成詞的用法，所以 body 沒用到的詞不在 `unused_terms` | [[Task 206]] 表 2：gen-rsdc-app 的 **python kernel** 只在 glossary 與 frontmatter 出現，`unused_terms` 是空的 |
| 5 | `scan_skill.py` 的 `forward_references` 與 lint rule 9 | 把「Step 5 of the **c4 skill**」這種另一個 skill 的 step 當成本 skill 後面的 step；本 skill 沒有那個 step 也照列 | [[Task 206]] 的 check-skill run 261202.5：gen-rsdc-app `SKILL.md` L254、L257 的兩個 rule 9 WARN 是誤報 |
| 6 | check 4 的 criterion 4.8 | facts 相同時，run 261202.7 漏判 **RSDC**，run 261202.8 才判出；準則的例子都只有兩個 skill，沒有提醒一個名稱在三個以上 skill 都有定義的情形 | [[Task 206]] 的 check-skill run 261202.8：gen-rsdc-app 的 **RSDC** 與 check-rsdc、gen-rsdc-skill 的定義種類不同 |

### 白話說明

check-skill 是檢查 skill 的 skill；它先用 script 收集事實（fact），再由 AI 依準則判斷。
這次有兩類問題沒有 fact 支持，只能靠 AI 讀到才發現，上一次就漏了其中一個；另外，準則沒有檢查指令的引號在 Windows PowerShell 5.1 能不能照原樣傳過去。
這個 task 讓 script 也收集這兩類事實，並決定引號的問題怎麼檢查、共用的例子怎麼寫。
一句話：讓 check-skill 找得到 Task 202 與 Task 206 只靠人讀才發現的問題，並少給一種誤報。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ 表 1 每一項在 `scan_skill.py` 與 check 6 的哪裡改，以及其他 skill 會多報多少。

### 收集的資料

—

### 要問使用者的問題

- ⬜ 表 1 每一項改不改、怎麼改。
- ⬜ 要怎麼分 step 與 commit。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 收集資料、問完問題之後再寫清楚。

## 5. 驗證

- 以 Task 202 Step 4 之前的 clean-checkpoints 試跑，fact 列出 4.1 與 6.1 的位置。
- check-skill 的 test 通過；`check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-02

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 開 task

- [[Task 202]] Step 3 的 check-skill run 261202.3 找到表 1 的缺陷，使用者決定另開本 task。

#### 加第 3 項

- [[Task 202]] Step 4 的 check-skill run 261202.4 找到 PowerShell 5.1 的引號問題，使用者決定加進表 1。

#### 加第 4 項

- [[Task 206]] Step 1 時，使用者決定把它表 2 的 checker defect 加進表 1。

#### 加第 5 項

- [[Task 206]] 的 check-skill run 261202.5 記下 rule 9 的誤報，使用者決定加進表 1。

#### 加第 6 項

- [[Task 206]] 的 check-skill run 261202.8 找到 criterion 4.8 的漏判，使用者決定加進表 1。
