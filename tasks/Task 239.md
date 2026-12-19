# Task 239 - 評估支援 run step N 的長 skill 能否切成小 skill，目標是取消 run step N

**Status**：
- 完成——11 個 skill 都取消 `run step N`；只有要等 review page 回答的 asd-ste、reduce-md 與 explain-findings 改成兩個指令（[[Task 240]] 到 [[Task 242]]），取消由 [[Task 243]] 做。

**Goal**：
- 評估支援 `run step N` 的 12 個 skill，各自能不能切成幾個小 skill，讓每個小 skill 一次跑完，不再需要 `run step N`。
  - 本 task 只做評估與建議；要切的 skill 之後各開一個 task。

**Raised**：
- 2026-12-13，[[Task 236]] 處理 asd-ste 的 finding 1.9（Step 0 沒說 run step N 怎麼接續）時，使用者想讓所有 skill 不再用 run step N

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 236]] - 處理 recheck-skills 第一次執行的 finding：build-bundle、asd-ste、reformat-md | asd-ste 的 finding 1.9 引出本 task；1.9 在那裡略過，等本 task 的結論。 |

## 1. 背景

- check-skill run 261213.93 的 asd-ste finding 1.9：Step 0 解析 `run step N`，卻一律取新的 Run Number；criterion 1.4 要求 Step 0 說明 `run step N` 怎麼接續上一次執行。
  - reformat-md（run 261213.94）的 finding 1.4 是同一種問題，使用者在 [[Task 236]] 也選了等本 task；check-skill 的 criterion 1.17 與 gen-skill 的 run-step-n.md 也有衝突。
- 2026-12-13，common 的 22 個 skill 裡，12 個支援 `run step N`：asd-ste、c4、check-wiki-doc、chinese、clean-checkpoints、compile-skill、explain-findings、gen-rsdc-skill、imp-app、imp-dodo-ctl、reduce-md、reformat-md；另外 10 個寫明不支援，SKILL-tmp.md 的預設也是不支援。
- `run step N` 讓長的 skill 停在中途後接著做，或只重做一步；取消它，Step 0 就不必說明怎麼接續，但長的 skill 只能整個重跑。
- 使用者的想法：把長的 skill 切小，讓每個小 skill 一次跑完，就不需要 `run step N`。

### 白話說明

有些 skill 很長，中途停下時可以用 `run step N` 從某一步接著做。
這個功能讓每個 skill 的開頭都要寫一段怎麼接續的規則，也常常寫錯。
本 task 先量出這些長 skill 有多長，看能不能切成幾個短的 skill，每個一次跑完，就可以拿掉這個功能。
一句話：評估把長 skill 切小，好取消 `run step N`。

## 2. 結論

- `run step N` 從 2026-11-14 有執行紀錄以來實際使用 0 次，所以 11 個 skill 都取消它；imp-dodo-ctl 由 [[Task 252]] 封存，不評估。
- 只有 asd-ste、reduce-md 與 explain-findings 會停下等使用者在 review page 回答；這 3 個像 imp-app 一樣改成一個 skill、兩個指令，每個指令一次跑完。
- 其他 8 個不切：imp-app 已經是一個指令一步；gen-rsdc-skill 雖長，中途不等回答，step 之間的資料很密；其餘都短，或只在同一個對話裡問。
- 後續的 task 見表 1；[[Task 243]] 依賴另外 3 個。

**表 1：後續的 task**

| Task | 做什麼 |
| --- | --- |
| [[Task 240]] | asd-ste 改成兩個指令：做草稿與 review page，看過之後再取代原檔 |
| [[Task 241]] | reduce-md 改成兩個指令：做 review page，回答之後再刪行 |
| [[Task 242]] | explain-findings 改成兩個指令：做 review page，之後再讀回答 |
| [[Task 243]] | 取消 11 個 skill、SKILL-tmp.md、gen-skill 與 check-skill 裡的 `run step N`；接手 [[Task 236]] 的 asd-ste 1.9 與 reformat-md 1.4 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 12 個 skill 各自的 step 數、SKILL.md 行數、一次執行要等使用者回答的地方，以及實際用過 `run step N` 的紀錄（database/skill-runs 裡的 prompt）。
- ✅ 每個 skill 的 step 之間怎麼傳資料：哪些 step 讀前面 step 寫的檔，切開後要怎麼交接。

### 收集的資料

- 以 `locate.py` 找到各 skill 的 SKILL.md，數 `## Step` 與行數；「等回答」以 ask the user 等字粗算，再讀相關的 step 確認；執行次數取自本機 `database/skill-runs`（2026-11-14 起，git 不收）。
- 整個 `database/skill-runs` 裡，以 `run step N` 叫 skill 的 prompt 是 0 個；唯一出現這幾個字的是一個 chinese 紀錄裡的檔名文字。
- step 之間的資料：多數 skill 由後面的 step 讀前面的 step file；check-wiki-doc 與 imp-dodo-ctl 的 step 之間沒有 step file。

**表 2：12 個支援 run step N 的 skill**

| Skill | Step 數 | 行數 | 執行次數 | 中途等使用者 |
| --- | --- | --- | --- | --- |
| asd-ste | 8 | 566 | 7 | Step 7 等使用者看完 review page，常在之後的對話 |
| c4 | 7 | 371 | 35 | 不等 |
| check-wiki-doc | 6 | 264 | 0 | 不等 |
| chinese | 5 | 422 | 883 | Step 4 問 commit，在同一個對話裡 |
| clean-checkpoints | 4 | 210 | 0 | Step 2 問要不要移走，在同一個對話裡 |
| compile-skill | 5 | 263 | 0 | 不等 |
| explain-findings | 5 | 246 | 5 | Step 4 讀 review page 的回答，常在之後的對話 |
| gen-rsdc-skill | 13 | 700 | 3 | 不等；step 之間的資料最密 |
| imp-app | 8 | 849 | 8 | 不等；已經是一個指令只跑 Step 0 與一步 |
| imp-dodo-ctl | 12 | 450 | 0 | 不等；由 [[Task 252]] 封存 |
| reduce-md | 5 | 289 | 4 | Step 4 依 review page 的回答刪行，常在之後的對話 |
| reformat-md | 3 | 257 | 0 | 不等 |

### 要問使用者的問題

- ✅ 每個 skill 切或不切、切成哪幾個；不切的 skill 是否仍取消 `run step N`。

### 使用者的回答

- 2026-12-13，在 [[Task 236]] 決定：
  - 範圍：支援 `run step N` 的 12 個 skill，量 step 數與行數。
  - 本 task 先評估；要切的 skill 之後各開 task。
  - 只建立，先做完 [[Task 236]]。
- 2026-12-13，使用者說開始做（[[Task 236]] 還在進行中）；看過表 2 之後問了兩輪 8 題，都選建議：
  - 11 個都取消 `run step N`；只處理等回答的 3 個，各改成一個 skill、兩個指令，像 imp-app；第二個指令的名稱由各自的 task 問。
  - gen-rsdc-skill 與其他 7 個都不切。
  - 開一個取消的 task 加 3 個改指令的 task；[[Task 236]] 的 asd-ste 1.9 與 reformat-md 1.4 交給取消的 task。
  - 結論、新 task 與結案一個 commit。

## 4. 要做的

- ✅ Step 1 - 收集資料，寫成一張表：skill、step 數、行數、等使用者的地方、`run step N` 的使用紀錄。
- ✅ Step 2 - 每個 skill 給一個建議：不切、切成哪幾個小 skill，以及取消 `run step N` 的影響；問使用者。
- ✅ Step 3 - 照使用者的決定，為要切的 skill 各開一個 task；寫結論，結案。

## 5. 驗證

- 12 個 skill 都有建議與使用者的決定；要切的 skill 都有自己的 task。
  - 結果：表 2 的 12 個 skill 都在結論裡有決定；改指令的 3 個是 [[Task 240]] 到 [[Task 242]]，取消是 [[Task 243]]。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 各 skill 的 step 數與行數是 2026-12-13 的量測，會隨修改變動。

## 7. 日誌

### 2026-12-13

#### 當天摘要

- 開 task
  - [[Task 236]] 回答 asd-ste 的 1.9 時，使用者要另開本 task，目標是取消 `run step N`。
- 評估
  - 量了 12 個 skill 的 step 數、行數、執行次數與等使用者的地方；`run step N` 實際使用 0 次。
  - 只有 asd-ste、reduce-md 與 explain-findings 要等 review page 的回答。
- 決定與結案
  - 問了兩輪 8 題，都選建議；開了 [[Task 240]] 到 [[Task 243]]，在 [[Task 236]] 記一筆。

#### 當天成果

- 狀態：完成——11 個 skill 都取消 `run step N`；只有要等 review page 回答的 asd-ste、reduce-md 與 explain-findings 改成兩個指令（[[Task 240]] 到 [[Task 242]]），取消由 [[Task 243]] 做。
