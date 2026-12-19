# Task 240 - asd-ste 改成兩個指令：產生草稿與 review page，看過之後再取代原檔

**Status**：
- 完成——asd-ste 改成 `draft` 與 `replace` 兩個 command，每個一次跑完；兩個 command 與兩個反例都在測試檔上驗過，CHANGES.md 告訴各 Forge。

**Goal**：
- asd-ste 分成兩個指令，每個指令一次跑完，不再需要 `run step N`。
  - 第一個指令寫草稿、檢查、中文版與 review page；第二個指令在使用者看過之後取代原檔。

**Raised**：
- 2026-12-13，[[Task 239]] 評估支援 `run step N` 的 skill 之後，使用者決定開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 239]] - 評估支援 run step N 的長 skill 能否切成小 skill，目標是取消 run step N | 本 task 由它的評估與使用者的決定開出。 |
| [[Task 236]] - 處理 recheck-skills 第一次執行的 finding：build-bundle、asd-ste、reformat-md | 它改過 asd-ste 的 Step 7：`draft.py` 拒絕時存 `--stopped`，並讀 `step_6-status.json`。 |
| [[Task 243]] - 取消 run step N：11 個 skill、SKILL-tmp.md、gen-skill 與 check-skill 的判準 | 它要等本 task 做完，才取消 asd-ste 的 `run step N`。 |

## 1. 背景

- asd-ste 有 8 個 step、566 行：Step 0 到 Step 6 寫草稿、跑 STE 檢查、問 commit 與中文版、做 review page；Step 7 問使用者看過了沒有，再取代原檔。
- 看 review page 要時間，所以 Step 7 常在之後的對話才做，現在靠 `run step N` 接續；Step 0 一律取新的 Run Number，這就是 check-skill 的 finding 1.9。
- `draft.py` 的 `runs` 已能依原檔列出它的各次執行，可以用來找到同一次執行。
- [[Task 236]] 之後，`draft.py replace` 拒絕取代時，Step 7 先以 `--stopped` 與原因存 `step_7.yaml`，再停；第二個指令要帶著這條規則。

### 白話說明

asd-ste 做完草稿之後，要等使用者看 review page，再把草稿換上去。
現在靠「從第 7 步接著做」，改成兩個指令就不必這樣接。
一句話：asd-ste 分成「做草稿」與「換上去」兩個指令。

## 2. 結論

- asd-ste 改成兩個 command，寫在 prompt 第三行：`draft` 跑 Step 0 到 Step 6，`replace` 跑 Step 0 與 Step 7；SKILL.md、README.md 與兩份中文版都不再提 `run step N`。
- `replace` 以 `draft.py runs` 找原檔最新的那次執行，或第四行的 run 編號，回到同一個 run；它的 prompt 加進同一個 run record，`draft.py` 不必改。
- 在 `experiment/asd-ste/Sample.md` 上驗過，見表 1；測試檔驗完刪掉。
- 留給 [[Task 243]]：ste-custom.md 與它的中文版、`draft.py`、`make_review.py`、`review_server.js` 的訊息還寫著 `run step 3` 或 `run step 6`。
- 另一個發現：`draft` 結束後，run record 是 `result: stopped`、`stopped_at: step_7`，因為 Step 6 不是最後一個 step；`replace` 完成後才變成 `completed`。

**表 1：run 261214.1 的驗證**

| 情況 | prompt | 結果 |
| --- | --- | --- |
| 沒有 command | `/asd-ste` 與原檔，沒有第三行 | Step 0 在寫入之前停下，沒有 run record |
| `draft` | `/asd-ste experiment/asd-ste/Sample.md draft` | Step 0 到 Step 6 跑完，STE 檢查 PASS，review page 200，印出 `replace` 的 prompt |
| run 編號不在清單 | `replace 261213.93` | `draft.py runs` 只列出 261214.1，停下，什麼都沒寫 |
| `replace` 被拒 | `replace 261214.1` | 草稿 TW twin 的 header note 不合格式，`draft.py replace` 拒絕；以 `--stopped` 存 `step_7.yaml`，prompt 記進同一個 run record |
| `replace` | `replace`，不給 run 編號 | 取最新的 261214.1，取代原檔與 TW twin，刪掉草稿；三項檢查通過，run record 變成 `completed` |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ Step 7 讀前面哪些 step 的檔。
- ✅ imp-app 怎麼以指令分流，哪些做法可以照用。

### 收集的資料

- Step 7 讀前面這些 step 的檔，不讀 `step_5.yaml`：
  - `step_3.yaml` 的 `verdict`：草稿沒通過 STE 檢查就跳過。
  - `step_6.yaml` 的 `review_file`：沒做 review page 就跳過。
  - `step_6-status.json`：說明 review status 為 `[?]` 的項目；[[Task 236]] 加的。
  - 兩個指紋：不同時先重跑 Step 3 與 Step 6，再問。
- imp-app 以指令分流的做法：
  - 指令寫在 prompt 的第三行，每次一個，由它決定跑哪個 step；Step 0 一律先跑。
  - `resolve_session.py` 讓同一個 app 的各個指令落在同一個 run：第一個指令取 Run Number，之後的指令重開那個 run，或使用者指定的 run；重開時，run record 的 `prompts` 加一項。
  - 可以照用的：第三行的指令字、重開同一個 run。
  - asd-ste 不必另寫 resolver：`draft.py runs` 已能依原檔列出各次執行，最新的在前。

### 要問使用者的問題

- ✅ 第二個指令叫什麼；兩個指令怎麼找到同一次執行（例如以原檔或 run 編號）；第一個指令結束時怎麼告訴使用者下一個指令。

### 使用者的回答

- 第二個指令叫 `replace`，和 `draft.py replace` 同名，寫在 prompt 的第三行。
- 第一個指令一定要寫 `draft`。
  - 沒有指令字的 prompt，Step 0 在寫 run record 之前停下，說要寫 `draft` 或 `replace`。
- `replace` 依原檔以 `draft.py runs` 取最新的那次執行；要指定較舊的，在第四行寫 `{yymmdd}.{N}`。
- `replace` 重開同一次執行：`step_7.yaml` 存在同一個 Working Dir，run record 的 `prompts` 加一項。
- `draft` 結束時，把完整的 `replace` prompt 放在 fenced block 印出來，含原檔與 run 編號。
- 使用者在 `replace` 時要改草稿，照現在的 Step 7：改草稿、重跑 Step 3 與 Step 6，再問。
- 這一次只更新本 task，一個 commit；改 asd-ste 留到之後。

## 4. 要做的

- ✅ Step 1 - asd-ste 的 SKILL.md 加上 `draft` 與 `replace` 兩個指令。
  - TERMINOLOGY 加 command；Prompt Examples 改成第三行寫指令字，拿掉 `run step N` 的例子。
  - Step 0 讀指令字；沒有指令字就在寫 run record 之前停下。
  - `draft` 取新的 Run Number；`replace` 以 `draft.py runs` 或第四行的 run 編號重開那次執行。
  - `draft` 跑 Step 0 到 Step 6，結束時印出完整的 `replace` prompt；`replace` 跑 Step 0 與 Step 7。
- ✅ Step 2 - `draft.py` 若需要，加上依 run 編號找那次執行的功能，並加測試。
  - 查過，不必改：`draft.py runs` 已為每次執行印出 `run`、`source_file`、`checkpoint_dir` 與 `status_file`，`replace` 從清單挑出那次執行，再看 `checkpoint_dir` 有沒有 `step_6.yaml`。
  - SKILL.md 與 SKILL-tw.md 的 Step 0 改一句，寫明看的是 `checkpoint_dir`。
- ✅ Step 3 - README.md 與 README-tw.md 跟著改，Dataflow 與 Step Purposes 對得上；跑 check_parity.py。
  - SKILL-tw.md 已在 Step 1 跟著改。
- ✅ Step 4 - 兩個指令各跑一次，驗證如「5. 驗證」；在 CHANGES.md 加一項，告訴各 Forge 改了指令。

## 5. 驗證

- 兩個指令各跑一次，第二個找到第一個的草稿並取代原檔；SKILL.md 不再提 `run step N`。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-13

#### 當天摘要

- 開 task
  - [[Task 239]] 評估支援 `run step N` 的 skill，使用者選了做法，開本 task。
- 對照 Task 236 更新
  - [[Task 236]] 改了 asd-ste 的 Step 7，本 task 照現況更新：Step 7 讀 `step_3.yaml`、`step_6.yaml`、`step_6-status.json` 與兩個指紋，不讀 `step_5.yaml`。
  - 背景加上 `--stopped` 的規則；Related 補 [[Task 236]] 與 [[Task 243]]。
- 收集資料與問問題
  - 照用 imp-app 的做法：指令寫在第三行，同一個 run 重開。
  - 問了兩輪 8 題：第一個指令一定要寫 `draft`，其餘都選建議；「要做的」寫出 4 個 step。
- Step 1：SKILL.md 的兩個指令
  - SKILL.md 與 SKILL-tw.md 加上 `draft` 與 `replace`，拿掉所有 `run step N`。
  - `replace` 讀那次執行的 `step_0.yaml`，找不到執行或沒有 `step_6.yaml` 時什麼都不寫就停；Step 6 印出 `replace` 的 prompt。
- Step 2：draft.py 不必改
  - `draft.py runs` 的輸出已足夠；Step 0 寫明以 `checkpoint_dir` 找 `step_6.yaml`。

#### 當天成果

- 狀態：進行中——Step 1 與 Step 2 完成：SKILL.md 與 SKILL-tw.md 有了 `draft` 與 `replace` 兩個指令，`draft.py` 不必改；下一步改 README 兩份。

**表 2：2026-12-13 的 commit**

| 工作 | commit | 結果 |
| --- | --- | --- |
| 對照 Task 236 更新 | `cd1aa74c` | 收集的資料、背景、Related 跟上 Step 7 的現況 |
| 收集資料與問問題 | `396252a0` | 兩個指令的做法定案，「要做的」寫出 4 個 step |
| Step 1 | `d965235d` | asd-ste 有 `draft` 與 `replace`，SKILL.md 與 SKILL-tw.md 不再提 `run step N` |
| Step 2 | `ff6aaba1` | `draft.py` 不必改，Step 0 寫明 `checkpoint_dir` |

### 2026-12-14

#### 當天摘要

- Step 3：README 兩份
  - Overview、Dataflow 與 Files Each Step Uses 改成兩個 command，拿掉所有 `run step N`；When the Skill Is Changed 改用 `draft.py recheck` 與兩個 command。
  - README-tw.md 以 chinese skill 同一次改（run 261214.1），check_parity.py 沒有 failure。
- Step 4：驗證與 CHANGES.md
  - 在測試檔上跑了 `draft`、兩個反例與兩次 `replace`（asd-ste run 261214.1），都照 SKILL.md 的寫法進行，結果見表 1。
  - 第一次 `replace` 被拒是我寫的草稿 TW twin 有錯；那次也驗到 `--stopped` 的規則。
  - CHANGES.md 加一項；剩下的 `run step N` 訊息交給 [[Task 243]]；本 task 結案。

#### 當天成果

- 狀態：完成——asd-ste 改成 `draft` 與 `replace` 兩個 command，每個一次跑完；兩個 command 與兩個反例都在測試檔上驗過，CHANGES.md 告訴各 Forge。

**表 3：2026-12-14 的 commit**

| 工作 | commit | 結果 |
| --- | --- | --- |
| Step 3 | `ac214f87` | README.md 與 README-tw.md 改成兩個 command |
| Step 4 與結案 | 本 commit | 驗證通過，CHANGES.md 加一項，本 task 完成 |
