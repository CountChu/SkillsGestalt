# Task 242 - explain-findings 改成兩個指令：產生 review page，之後再讀回答

**Status**：
- 完成——explain-findings 有 `page` 與 `answers` 兩個指令，各一次跑完，不再支援 `run step N`；`render_findings.py` 有 `--runs`；兩個指令各試跑一次，CHANGES.md 寫了一則。

**Goal**：
- explain-findings 分成兩個指令，每個指令一次跑完，不再需要 `run step N`。
  - 第一個指令寫 findings 並做 review page；第二個指令讀使用者的回答。
  - 本 task 拿掉 explain-findings 的 `run step N`，不留給 [[Task 243]]。

**Raised**：
- 2026-12-13，[[Task 239]] 評估支援 `run step N` 的 skill 之後，使用者決定開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 239]] - 評估支援 run step N 的長 skill 能否切成小 skill，目標是取消 run step N | 本 task 由它的評估與使用者的決定開出。 |
| [[Task 240]] - asd-ste 改成兩個指令：產生草稿與 review page，看過之後再取代原檔 | asd-ste 的同一種改法；它的做法可以照用。 |
| [[Task 241]] - reduce-md 改成兩個指令：產生 review page，看過之後再刪行 | reduce-md 的同一種改法；它的做法可以照用。 |
| [[Task 243]] - 取消 run step N：11 個 skill、SKILL-tmp.md、gen-skill 與 check-skill 的判準 | 它要等本 task 做完。 |

## 1. 背景

- explain-findings 有 5 個 step、246 行：Step 1 到 Step 3 寫 findings、畫頁面、檢查標示的行；Step 4 讀使用者在頁面或對話裡的回答。
- Step 4 在使用者回答之後才做，常在之後的對話；它讀 `findings.yaml` 與 `answers.json`。

### 白話說明

explain-findings 先做一頁讓使用者回答問題，使用者答完，才讀回答。
改成兩個指令，讀回答就是第二個指令，不必再「從第 4 步接著做」。
一句話：explain-findings 分成「做頁面」與「讀回答」兩個指令。

## 2. 結論

- explain-findings 分成 `page` 與 `answers` 兩個指令，指令字寫在 prompt 的第二行。
  - `page` 跑 Step 0 到 Step 3；有 question 時，結束時印出 `answers` 的 prompt。
  - `answers` 跑 Step 0 與 Step 4，以 `render_findings.py --runs` 接最新一次有 question、還沒有 `step_4.yaml` 的執行；使用者在對話裡說選好了也算。
- AGENTS-tmp.md 只說以 explain-findings 問問題，不必改。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ Step 4 讀前面哪些 step 的檔，以及使用者在對話裡直接回答時怎麼辦。
- ✅ imp-app 怎麼以指令分流，哪些做法可以照用。

### 收集的資料

- Step 4 讀這些檔：
  - `findings.yaml`：只為了照它的順序列出回答。
  - `answers.json`：以 `render_findings.py --answers` 讀；exit 1 時只在對話裡問沒回答的題，exit 2 時請使用者存頁面或在對話裡回答。
  - 使用者在對話裡給的選擇，例如「全部建議」或「3: B」，不讀 `answers.json`。
  - 不讀其他 step 的 step file，只需要那次執行的 Working Dir。
- 現在 `run step 4` 接最新的那次執行；source 可能只是對話裡的問題，沒有檔案，所以不能像 asd-ste 以原檔找執行。
- Prompt 3 與 Prompt 4 是自然語言，AGENTS-tmp.md 在使用者要 review page 時叫 explain-findings。
- explain-findings 沒有中文版；`render_findings.py` 只有 `--findings`、`--out-dir`、`--root` 與 `--answers`。
- imp-app 以指令分流的做法，由 [[Task 240]] 查過：
  - 指令寫在 prompt 的第三行，每次一個，由它決定跑哪個 step；Step 0 一律先跑。
  - 之後的指令重開同一個 run，或使用者指定的 run；重開時，run record 的 `prompts` 加一項。
  - [[Task 240]] 與 [[Task 241]] 都照用第三行的指令字與重開同一個 run。

### 要問使用者的問題

- ✅ 第二個指令叫什麼；兩個指令怎麼找到同一次執行（例如以原檔或 run 編號）；第一個指令結束時怎麼告訴使用者下一個指令。

### 使用者的回答

- 第一個指令叫 `page`，第二個叫 `answers`，都寫在 prompt 的第二行；source 從第三行起。
  - 第一個指令一定要寫 `page`；自然語言的 prompt，例如「給我 review page」，由 agent 補成這個樣子。
- `answers` 接回最新一次有 question、還沒有 `step_4.yaml` 的執行；要指定，就在第三行寫 `{yymmdd}.{N}`。
- 使用者在對話裡說「選好了」或直接給答案時，agent 自己跑 `answers`；run record 的 prompt 寫成標準的 `answers` 叫法。
- `page` 有 question 時，結束時把完整的 `answers` prompt 放在 fenced block 印出來，含 Run Number；也說在對話裡說「選好了」一樣可以。
- `render_findings.py` 加 `--runs`：列出各次執行、question 的數目、有沒有 `step_4.yaml`，最新的在前；`test_render_findings.py` 加 case。
- 先 commit 規劃，每個 step 各一個 commit。

## 4. 要做的

- ✅ Step 1 - SKILL.md 加上 `page` 與 `answers` 兩個指令，拿掉 `run step N`。
  - TERMINOLOGY 拿掉 `run step N`，加 command、`page` command 與 `answers` command；MUST FOLLOW 改成「只執行指令的 step」。
  - Prompt Examples 改成第二行寫指令字；Step 0 讀指令字，沒有指令字就在寫 run record 之前停下。
  - `page` 跑 Step 0 到 Step 3，有 question 時印出 `answers` 的 prompt；`answers` 跑 Step 0 與 Step 4，重開那次執行，`prompts` 加一項。
- ✅ Step 2 - `render_findings.py` 加 `--runs`，`render_findings.md` 寫它的輸出，`test_render_findings.py` 加 case。
- ✅ Step 3 - README.md 跟著改，Overview、Dataflow、Step Purposes 與 Files Each Step Uses 對得上。
- ✅ Step 4 - 兩個指令各跑一次；AGENTS-tmp.md 的說法若要改就改並跑 gen_config.py；在 CHANGES.md 加一項；結案。

## 5. 驗證

- 兩個指令各跑一次，第二個讀出每一題的回答；SKILL.md 與 README 不再提 `run step N`。
  - 結果：run 261214.1，`page` 寫出 1 題的頁面；`answers` 由 `--runs` 找到 261214.1，`--answers` exit 0，讀出「A. 照現在」；run record 有兩個 prompt，`result: completed`。
  - 試跑的回答由 review_server.js 以 PUT 存進 `answers.json`，照使用者在本 task 問答裡的選擇，補充欄註明是試跑。
  - `test_render_findings.py` 21 個 PASS；`run_skill_checks.py explain-findings` 0 FAIL、1 WARN；SKILL.md 與 README.md 沒有 `run step`。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 照 [[Task 240]] 與 [[Task 241]] 的做法把 skill 分成兩個指令，是一般的改法。

## 7. 日誌

### 2026-12-13

#### 當天摘要

- 開 task
  - [[Task 239]] 評估支援 `run step N` 的 skill，使用者選了做法，開本 task。

#### 當天成果

- 狀態：尚未開始——由 [[Task 239]] 開出，做法已定；還沒有收集資料。
- commit：411b09a1，[[Task 239]] 結案的 commit。

### 2026-12-14

#### 當天摘要

- 更新 task
  - 問了兩輪 6 題，都選建議：Goal 加上本 task 拿掉 `run step N`，Related 加 [[Task 240]]、[[Task 241]] 與 [[Task 243]]；[[Task 243]] 先不改。
- 收集資料與問問題
  - Step 4 只讀 `findings.yaml` 與 `answers.json`，或對話裡的選擇；source 可能沒有檔案，不能以原檔找執行。
  - 問了兩輪 8 題：第一個指令一定要寫 `page`，其餘都選建議；「要做的」寫出 4 個 step。
- Step 1 到 Step 3
  - SKILL.md 有了 `page` 與 `answers`，拿掉 `run step N`；`render_findings.py` 加 `--runs` 與測試；README.md 的 Overview、Dataflow、Step Purposes 與 Files Each Step Uses 跟著改。
  - lint rule 9 的 1 個 WARN 是 Step 0 說「go on with Step 4」，照 asd-ste 的寫法留著。
- Step 4 與結案
  - 兩個指令以 run 261214.1 各跑一次，`answers` 讀出回答；CHANGES.md 寫一則；AGENTS-tmp.md 不必改。

#### 當天成果

- 狀態：完成——explain-findings 有 `page` 與 `answers` 兩個指令，各一次跑完，不再支援 `run step N`；`render_findings.py` 有 `--runs`；兩個指令各試跑一次，CHANGES.md 寫了一則。
- 21 個 `render_findings.py` 測試 PASS；`run_skill_checks.py explain-findings` 0 FAIL。
- commit：ebb6f4b9、600e4ce0、2bbf42bb、dd7ec0f8、00fc686c，與結案的 commit。
- [[Task 243]] 的範圍還寫著 explain-findings，等另一個 session commit 之後再改。
