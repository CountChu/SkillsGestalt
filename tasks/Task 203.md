# Task 203 - 縮短 AGENTS：照 Spike 261201.1 刪行與合併

**Status**：
- 完成——AGENTS.md 從 226 行縮到 177 行：刪掉 rule doc 已寫與只說 hook 會跑的行，合併 Replies 與 Questions；只讀新 AGENTS.md 的 subagent 驗證兩次，補回 keep-English chore 等 4 處，使用者接受其餘的小推論。

**Goal**：
- AGENTS.md 刪掉別處已說的行，合併重複的句子，從 226 行縮到約 175 行，而規則都不會不見。
  - 刪的行：Spike 261201.1 表 2 列的、使用者逐節同意的。
  - 合併：Replies 與 Questions 裡重複的句子；Questions 留在 AGENTS。
  - 改正 AGENTS 的 2 處不準確：L12 rule 6 說得太滿；Questions 說 commit 不用問，loop 前卻要問每步要不要 commit。

**Raised**：
- 2026-12-01，Spike 261201.1 逐行查出 AGENTS.md 226 行裡 38 行可以刪、合併再省約 12 行；使用者要開 task 縮短

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 180]] - 縮短 AGENTS：刪掉別處已說的行 | 上一次縮短，照 Spike 261129.5 刪了 13 行；本 task 用同樣的方法。 |
| [[Task 198]] - 把「問問題」的規則從 memory 移到 AGENTS | 它加了 32 行的 Questions；本 task 合併其中重複的句子。 |
| [[Task 204]] - 禁止同名的 skill 與 chore，並修正 spike-rules.md 的 spikesDir | Spike 261201.1 找到的另 2 處不準確，不在 AGENTS，由它改；它也刪掉 AGENTS 說 skill 名稱不是 chore 的那句。 |

## 1. 背景

- AGENTS.md 由 `gen_config.py` 從 `AGENTS-tmp.md` 與 `AGENTS.shared.md` 做出；`6230a676` 的版本 226 行，L1–L199 來自 template，L201–L226 來自 `AGENTS.shared.md`。
- 它的行數：2026-11-15 左右 128 行，Task 180 之前 206 行，Task 180 之後 193 行，Task 198 加了 Questions 之後 226 行。
- Spike 261201.1 的結論：
  - 38 行說的事，rule 檔已經寫了，或 hook 會擋而且訊息說怎麼改；合併 Replies 與 Questions 重複的句子再省約 12 行。
  - Questions 移到 md 幾乎不省 token：會改檔的 session 都要打開它。
  - L137「hook 擋下時 index 又是空的，改了再跑」留著，和 Spike 261129.5 的結論一樣。
- 以「hook 會擋」刪掉的行，讀者要到 commit 被擋才知道規則；這是 [[Task 158.17]] 的取捨，要使用者逐節決定。

### 白話說明

AGENTS.md 是每個 AI session 一開始就讀的工作守則，最近又變長，226 行。
一個 spike 逐行查過，有不少行說的事別的 rule doc 已經寫了，或是 commit 時的自動檢查會擋並告訴你怎麼改。
這個 task 照 spike 的清單一節一節問使用者，刪掉同意刪的行，合併重複的句子，讓守則短一點而規則不會不見。
目前只開了 task，還沒開始。
一句話：照 Spike 261201.1 的清單，把 AGENTS 從 226 行縮到約 175 行。

## 2. 結論

- AGENTS.md 從 226 行縮到 177 行，`AGENTS-tmp.md` 與 `AGENTS.shared.md` 照 Spike 261201.1 的表 2 刪行與合併，見表 1。
- 留著的有條件可刪的行：L104 每行一句、L128 用 `commit_own.py`、L170 先讀 chore 表、L173 skill 名稱不是 chore、L137 index 又是空的、L226 發佈的入口。
- 驗證後補回 4 處：keep-English chore、twin 同一次改、改了 task 或 chore 後跑檢查、Questions 的 commit 寫成使用者要求的 commit。
- 不補的：改 skill 時的 When the Skill Is Changed 與 `run_skill_checks.py`，19 份 README 都有那一句；「只在使用者要求時才 commit」AGENTS 本來就沒寫，靠 Claude Code 的 system prompt。
- 整份 `AGENTS-tmp.md` 的 `check_ste.py` 也變成 PASS：Work Branch 那段原本 7 句，拆成兩段。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 每一行能不能刪，與它已經說了的地方：Spike 261201.1 的表 2。
- ✅ 開始時 AGENTS.md 的版本與行號；和 `6230a676` 不同時，把表 2 的行號對到新的版本。

### 收集的資料

- 開始時 AGENTS.md、`AGENTS-tmp.md` 與 `AGENTS.shared.md` 和 `6230a676` 相同，表 2 的行號照用。
- 19 份 skill 的 `README.md` 都有「Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.」。

### 要問使用者的問題

- ✅ Questions 要不要移到 md。
- ✅ 驗證的方式。
- ✅ 每一節裡「hook 會擋」的行要不要刪：開頭、Skills、Markdown、Work Branch、twins、Tasks、Chores、Spikes 與 `AGENTS.shared.md` 的部分。
- ✅ Replies 與 Questions 合併後的寫法。
- ✅ L12 與 Questions 的 commit 那兩處怎麼改寫。
- ✅ 驗證找到的缺口要不要補。

### 使用者的回答

- Questions 留在 AGENTS，只合併重複的句子；Spike 261201.1 量出移到 md 幾乎不省 token。
- 「hook 會擋、訊息說怎麼改」的行先不決定，Step 1 逐節問。
- AGENTS 的 2 處不準確納進本 task；`spike-rules.md` 與 `locate.md` 的 2 處另開 [[Task 204]]。
- 驗證：派只讀新 AGENTS.md 的 subagent 答 Task 180 與 Task 198 的情境，都不必推論。
- 只說「Rule N of the hooks 會跑它」的行都刪，L12 說得太滿的問題跟著消失。
- rule doc 已寫的行都刪，但留 L170 先讀 chore 表與 L173 skill 名稱不是 chore。
- Work Branch 刪 L125 與 L129–L131，留 L124。
- Replies 留範例，合併 Task 行與 Spike 行的格式與兩次 `<title>` 的說法。
- Questions 合併 L48–L49 與 L64–L74，「每步之後要不要 commit」接在 loop 的問題裡。
- `AGENTS.shared.md` 刪 L205–L206，L222–L223 合成 1 行，留 L226。
- L104 與 L128 都留。
- 驗證後：subagent 都答對就直接 commit 並結案，有答錯或要推論才停下來問。
- 驗證找到的缺口：補 keep-English chore、twin 同一次改、跑檢查的時機，Questions 改成「a commit that the user asks for」；When the Skill Is Changed 與「只在使用者要求時才 commit」不補。

## 4. 要做的

- ✅ Step 1 - 對好行號，逐節問完「要問使用者的問題」。
- ✅ Step 2 - 改 `AGENTS-tmp.md` 與 `AGENTS.shared.md`，`gen_config.py` 重寫 `AGENTS.md`，跑 `check_ste.py` 與 md style；`CHANGES.md` 加一條。
- ✅ Step 3 - 派只讀新 AGENTS.md 的 subagent 驗證。
- ✅ Step 4 - 使用者決定之後 commit，結案。

## 5. 驗證

- 只讀新 AGENTS.md 的 subagent 答 [[Task 180]] 的 8 個情境與 [[Task 198]] 的 8 個情境，都答對，也都不必推論。
- `gen_config.py --check`、`check_md_style.py` 是 PASS，`check_ste.py` 沒有新的 FAIL。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 刪的行與留的行寫在 AGENTS 與本 task，不必另寫 topic。

## 7. 日誌

### 2026-12-01

#### 當天摘要

- 開 task
  - Spike 261201.1 找到可以刪與合併的行；使用者分兩輪答了 7 題，同時開 [[Task 204]]。
- 問題
  - AGENTS.md 和 `6230a676` 相同，表 2 的行號照用；使用者分兩輪答了 Steps 1 到 4 的 8 題。
- 改 AGENTS
  - 照回答刪行與合併，226 行變成 176 行；Tasks、Chores、Spikes 刪掉前導句後，把 follow 與指令併成一行，chore 表的路徑併進「先讀表」那行。
  - `check_ste.py` 量出兩句過長，改短；Work Branch 那段原本 7 句，拆成兩段，整份 PASS。
- 驗證
  - 第一次 18 個情境：16 個沒有大推論；改 skill 的檢查與 keep-English chore 要大推論，見表 2。
  - 使用者再答 5 題，補了 4 處，177 行；第二次 5 個情境：「沒被要求時能不能自己 commit」要大推論，這不是本 task 造成的，使用者決定不補，commit 並結案。

#### 當天成果

- 狀態：完成——AGENTS.md 從 226 行縮到 177 行：刪掉 rule doc 已寫與只說 hook 會跑的行，合併 Replies 與 Questions；只讀新 AGENTS.md 的 subagent 驗證兩次，補回 keep-English chore 等 4 處，使用者接受其餘的小推論。

**表 1：刪與合併的行**

| 節 | 做法 | 行數 |
| --- | --- | --- |
| 開頭 | 刪 L12 | 226 → 225 |
| Replies | 合併 L18–L19 與 L29–L38 | 少 4 行 |
| Questions | 合併 L48–L49 與 L64–L74 | 少 5 行 |
| Skills | 刪 L96–L100 | 少 5 行 |
| Markdown | 刪 L105–L106 | 少 2 行 |
| Work Branch | 刪 L125–L126 與 L129–L131，空行合併；後半拆成兩段 | 少 5 行 |
| twins | 刪 L144、L146、L148；L149 驗證後放回 | 少 3 行 |
| Tasks、Chores、Spikes | 刪 rule doc 已寫的行，follow 與指令併成一行 | 少約 17 行 |
| `AGENTS.shared.md` | 刪 L205–L206，L222–L223 合成 1 行 | 少 3 行 |

**表 2：只讀新 AGENTS.md 的 subagent 的大推論**

| 情境 | 原因 | 怎麼處理 |
| --- | --- | --- |
| 改 skill 時還要做什麼 | AGENTS 不再寫 When the Skill Is Changed 與 `run_skill_checks.py` | 不補：19 份 README 都有那一句，AGENTS 要你先讀 README |
| keep-English 清單換版本 | 沒有地方帶你去 keep-english chore | 放回 L149 |
| 沒被要求時能不能自己 commit | AGENTS 本來就沒寫 | 不補：靠 Claude Code 的 system prompt |

### 2026-12-02

#### 當天摘要

- 隨 Task 204 更新
  - [[Task 204]] 改名為「禁止同名的 skill 與 chore，並修正 spike-rules.md 的 spikesDir」，Related 跟著改。

#### 當天成果

- 狀態：完成——AGENTS.md 從 226 行縮到 177 行：刪掉 rule doc 已寫與只說 hook 會跑的行，合併 Replies 與 Questions；只讀新 AGENTS.md 的 subagent 驗證兩次，補回 keep-English chore 等 4 處，使用者接受其餘的小推論。
- Related 的 [[Task 204]] 改成新標題。
