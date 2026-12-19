# Task 241 - reduce-md 改成兩個指令：產生 review page，看過之後再刪行

**Status**：
- 完成——reduce-md 改成 `mark` 與 `cut`，不再支援 `run step N`；check-skill 複查 ⚠️ 0 · 2，port 衝突交給 [[Task 248]]

**Goal**：
- reduce-md 分成兩個指令，每個指令一次跑完，不再需要 `run step N`。
  - 第一個指令列出並標出要刪的行，做 review page；第二個指令在使用者回答之後刪行並 commit。

**Raised**：
- 2026-12-13，[[Task 239]] 評估支援 `run step N` 的 skill 之後，使用者決定開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 239]] - 評估支援 run step N 的長 skill 能否切成小 skill，目標是取消 run step N | 本 task 由它的評估與使用者的決定開出。 |
| [[Task 248]] - reduce-md 與 explain-findings 的 review server 都用 port 8793 | 本 task 決定另開的 task。 |

## 1. 背景

- reduce-md 有 5 個 step、289 行：Step 1 到 Step 3 列出行、標出要刪的行、做 review page；Step 4 依使用者的回答刪行並 commit。
- Step 4 讀 Step 1 與 Step 3 的檔；它的 Prompt 2 就是 `run step 3`，用來重做 review page。

### 白話說明

reduce-md 先做一頁讓使用者選要刪哪些行，使用者選完，才真的刪。
現在靠「從某一步接著做」，改成兩個指令就不必這樣接。
一句話：reduce-md 分成「做 review page」與「刪行」兩個指令。

## 2. 結論

- reduce-md 改成兩個 command：`mark` 跑 Step 0 到 3，列行、標記、做 review page；`cut` 跑 Step 0 與 4，接回同一次執行刪行、改 twin、跑檢查，使用者答應才 commit。
  - `cut` 找最新一次做好 review page、還沒 cut 過的執行，或第 4 行給的 Run Number；`make_review.py runs --file` 列出各次執行與狀態。
  - `done` 與 Prompt 2 的 `run step 3` 拿掉；依 [[Task 243]] 的決定，「This skill has no `run step N` selector」這句也拿掉。
- check-skill run 261213.105 的 10 個 finding 都套用了；term **mark** 改名 **line mark**，**item** 改名 **list item**，**candidate source** 拿掉。
- 複查 run 261214.1：⚠️ 0 · 2。
  - 4.1（Step 1 寫「items」）與兩個改名留下的缺陷（「an **list item**」、粗體句子裡的粗體 term）直接修了。
  - 1.1（Step 4 沒說 `selections` 與 `apply_cuts.py` 以 1 或 2 結束時怎麼做）是原有的，留著沒改。
- 留給之後的事：
  - port 8793 的衝突：[[Task 248]]。
  - checker defect：criterion 6.6 的 command 例外沒涵蓋 `cut` 接續 `mark` 同一個 Run Number 時讀後面 step 的 record；冠詞與粗體斷開沒有 criterion 會抓。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ Step 4 讀前面哪些 step 的檔，以及 Prompt 2 的 `run step 3` 要改成什麼。
- ✅ imp-app 怎麼以指令分流，哪些做法可以照用。

### 收集的資料

- Step 4 讀 `step_0.yaml` 的 target file 與 twin、Step 1 的 lines.json、Step 2 的 marks files 與 review_server.js 寫的 review-status.json；`make_review.py selections` 與 `apply_cuts.py` 都以 `--run` 找 Working Dir。
- 現在 Step 4 在使用者寫 `done` 或 `run step 4` 時才做；Prompt 2 的 `run step 3` 只重做 review page。
- imp-app：prompt 的第 3 行是 command；Workflow 開頭寫明「Step 0 都跑，其他 step 各屬一個 command」；Step 0 以 `resolve_session.py` 決定開新的執行或接回舊的，接回時存 Step 0 加 `--prompt` 與 `--model`。
- asd-ste 的 `draft.py runs` 以 JSON 列出一個原檔的執行，新的在前，可以照這個做法找執行。

### 要問使用者的問題

- ✅ 第二個指令叫什麼；兩個指令怎麼找到同一次執行（例如以原檔或 run 編號）；第一個指令結束時怎麼告訴使用者下一個指令。

### 使用者的回答

- 2026-12-13，問了兩輪 8 題：
  - 兩個指令都在 prompt 的第 3 行加字：`mark` 做 review page，`cut` 刪行並 commit。
  - `cut` 接回同一個 target file 最新、還沒刪行的那次執行；第 4 行可以給 Run Number 指定；加一個 `make_review.py runs --file` 列出執行與狀態。
  - `cut` 用同一個 Run Number 與 Working Dir，Step 4 第一次存檔時加 `--prompt` 與 `--model`。
  - 只認 `cut` 指令，`done` 不再刪行；`mark` 結束時告訴使用者 `cut` 怎麼寫。
  - 拿掉 Prompt 2 的 `run step 3`：要重做 review page 就再跑一次 `mark`。
  - 維持 Step 0 到 4：Step 0 都跑，`mark` 跑 Step 1 到 3，`cut` 跑 Step 4。
  - 這次就拿掉 reduce-md 的 `run step N`，[[Task 243]] 少一個 skill。
  - 驗證：`test_reduce_md.py` 加 case，對一個小檔實跑 `mark` 與 `cut`，再跑一次 check-skill；一個 commit。
- 2026-12-14，看過 check-skill run 261213.105 之後問了 5 題，都選建議：
  - 本 task 造成的 4 個直接修正（1.2、1.3、5.1、6.1）照 fix 改。
  - 原有的 6 個在 review page 上選，一起改。
  - term **mark**（一行的判定結果）改名為 **line mark**，指令仍是 `mark`。
  - reduce-md 與 explain-findings 的 review server 都用 port 8793：另開 task。
  - 套用之後重跑 check-skill 確認，再一個 commit 結案。

## 4. 要做的

- ✅ Step 1 - 改 reduce-md：SKILL.md、README 與中文版；`make_review.py` 加 `runs`；`test_reduce_md.py` 加 case。
- ✅ Step 2 - 驗證：對一個小檔實跑 `mark` 與 `cut`（不 commit 那個檔），跑 check-skill。
- ✅ Step 3 - 寫結論，commit，結案。

## 5. 驗證

- 兩個指令各跑一次，第二個依 review page 的回答刪行；SKILL.md 不再提 `run step N`。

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
- 收集資料與問題
  - 查了 Step 4 讀的檔、imp-app 的指令分流與 asd-ste 的 `draft.py runs`；問了使用者 8 題，見「使用者的回答」。

#### 當天成果

- 狀態：進行中——問完 8 題；subagent 照回答改 reduce-md
- 使用者的 8 個回答；[[Task 243]] 記下 reduce-md 由本 task 拿掉 `run step N`。

### 2026-12-14

#### 當天摘要

- 改 reduce-md 與實跑
  - subagent 把 reduce-md 改成 `mark` 與 `cut`，`make_review.py` 加 `runs`，`test_reduce_md.py` 15/15；對一個小檔實跑兩個指令，試用檔已刪。
  - `mark` 在 Step 3 以 `--last` 存檔，和 [[Task 240]]、[[Task 242]] 不同；`cut` 再以 `--last` 存 Step 4。
- check-skill 與套用
  - run 261213.105 ❌ 3 · 7，問了使用者 5 題；使用者說套用之後，10 題與兩個改名都改了，中文版照 chinese run 261214.2 與 261214.3 改。
  - 開 [[Task 248]]；CHANGES.md 加一筆給 Forge。

#### 當天成果

- 狀態：進行中——10 個 finding 都套用了，check-skill 複查中
- reduce-md 的 SKILL.md、README.md、兩份中文版與 3 支 script；[[Task 248]]。

### 2026-12-15

#### 當天摘要

- 複查與結案
  - check-skill run 261214.1：⚠️ 0 · 2；4.1 與兩個改名留下的缺陷直接修了，中文版照 chinese run 261215.1 改；1.1 原有，留著。
  - 依 [[Task 243]] 的決定拿掉「This skill has no `run step N` selector」這句。
  - 記下 fingerprint，存 run 261213.105 的 Step 6；寫結論，一個 commit 結案。

#### 當天成果

- 狀態：完成——reduce-md 改成 `mark` 與 `cut`，不再支援 `run step N`；check-skill 複查 ⚠️ 0 · 2，port 衝突交給 [[Task 248]]
- reduce-md 的 SKILL.md 與 SKILL-tw.md 再改 3 處；Task 241 的結論。
