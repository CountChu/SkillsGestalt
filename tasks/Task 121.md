# Task 121 - 寫清楚 asd-ste 審閱頁面上 review status 的意思

**Status**：
- 完成——審閱頁面每種標記一行，寫明 [v] 不是保留原文、要沿用原文也標 [x]，以及通過後原文整份被取代。

**Goal**：
- asd-ste 審閱頁面的說明寫清楚 review status：每種標記一行，寫明 [v] 是草稿這一處照現在的寫法通過、要沿用原文也標 [x]，以及通過後原文整份被草稿取代。
  - 改 `make_review.py` 的兩處說明，在瀏覽器確認頁面。
- asd-ste 的 SKILL.md 的 **review status** 定義補上同樣兩點，twin 由 chinese skill 一起改；照 asd-ste 的 README 做「When the Skill Is Changed」的每一項。

**Raised**：
- 2026-11-14，使用者審閱 check-rsdc 的 README-ste.md（asd-ste run 261114.1）時，問 [v] 是不是保持原文，以及「同意某一項的建議、要照它改，請標 [x]」是什麼意思；說明之後，使用者要求開 task 把頁面寫清楚。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 119]] - 新增 check-rsdc skill：對照 RSDC-Standard.md 檢查一份 RSDC | 在審閱 check-rsdc 的 README-ste.md 時發現這個問題；先把那次審閱走完，再做本 task。 |

## 1. 背景

- asd-ste 的 Step 6 由 `make_review.py` 建立審閱頁面，頁面上每一項審閱筆記都有一個方框，點一下就換一種 review status：[ ] 待審、[v] 審核通過、[?] 待解釋、[x] 不通過。
- 頁面上的說明在 `make_review.py` 第 660 行，頁面不是從 review server 開啟時，改用第 664 行：
  > 同意某一項的建議、要照它改，請標 [x]；[v] 表示草稿這一處照現狀通過。
- 這段說明有三處讓人誤會：
  - 「照現狀」沒有說是哪一份檔案；頁面把原文與草稿並排，讀者會以為是原文。
  - 只寫了「同意建議」時標 [x]；有別的改法、要沿用原文時，也都要標 [x]，而且要在對話裡說怎麼改，頁面沒有寫。
  - 沒有寫 Step 7 通過後原文會整份被草稿取代，所以沒有「保留原文」的標記。
- SKILL.md 的 **review status** 定義寫了 [v] 是「the draft passes at that place as it stands」，以及同意建議時標 [x]，但沒寫要沿用原文時怎麼標。

## 2. 結論

- 審閱頁面的說明改成每種標記一行，並寫明通過後原文整份被草稿取代；在瀏覽器確認過。
- asd-ste 的 SKILL.md 與 ReviewPage-RSDC.md 的定義跟著改，兩份 twin 也一起改。

**表 1：改了哪些檔案**

| 檔案 | 改了什麼 |
| --- | --- |
| `make_review.py` | 新增 `MEANING`，每種標記一行；`#st-note` 用 `white-space:pre-line` 顯示換行；從 review server 開啟、以檔案開啟兩種說明都用它 |
| SKILL.md、SKILL-tw.md | **review status**：[v] 不是保留原文，通過後原文被取代；[x] 也用於別的寫法與沿用原文，並在對話裡說怎麼改 |
| ReviewPage-RSDC.md、ReviewPage-RSDC-tw.md | 1.4 Unambiguous marks、2.1 Review status、2.7 每種標記的意思，同樣補上這兩點 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 實作

- 說明原本是一整段，用 `textContent` 放進 `#st-note`；改成以 `\n` 分行，並讓 `#st-note` 以 `pre-line` 顯示。
- `SCRIPT` 不是 raw string，所以 Python 原始碼中寫 `\\n`，JS 才拿到 `\n`；用 `node --check` 檢查過抽出的 JS。
- ReviewPage-RSDC.md 的規則只寫意思，不寫「每種一行」，因為版面不屬於第 2 章。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 改 `make_review.py` 第 660 行與第 664 行的說明，每種標記一行：
  - `[ ]` 待審。
  - [v]：草稿（STE 版）這一處照現在的寫法通過。
  - [?]：請 agent 在對話裡解釋這一項。
  - [x]：草稿這一處要改，包括同意筆記的建議、有別的改法，或要沿用原文；請在對話裡說怎麼改。
  - 再加一行：審核通過後，原文會整份被草稿取代。
- ✅ Step 2 - 在 asd-ste 的 SKILL.md 的 **review status** 定義補上「要沿用原文也標 [x]」與「通過後原文被取代」；SKILL-tw.md 由 chinese skill 一起改。
- ✅ Step 3 - 先讀 asd-ste 的 README.md，做「When the Skill Is Changed」列出的每一項修改。

## 5. 驗證

- 已做：run 261114.1 的原始檔已被取代、草稿已刪，所以從 eb7a28b 與 61e803a 取出 check-rsdc README 的四份檔案，用新的 `make_review.py` 建頁，放進 scratchpad 的臨時 workspace，在 port 8799 啟動 review server 開啟；`#st-note` 的 `white-space` 為 `pre-line`，說明每種標記一行，也寫了通過後原文被取代。
- 已做：SKILL.md 與 ReviewPage-RSDC.md 各自與 twin 的 parity check 沒有 failure，`diff_md.py --verify` 也沒有；`check_rsdc.py --rsdc ReviewPage-RSDC.md --tw` 為 PASS。

## 6. 知識

—

## 7. 日誌

### 2026-11-14

#### 當天摘要

- 提出
  - 建立：使用者問審閱頁面上 [v] 與 [x] 的意思，要求把頁面寫清楚。
- 改說明
  - 完成：改 `make_review.py`、asd-ste 的 SKILL.md 與 ReviewPage-RSDC.md 和它們的 twin，並在瀏覽器確認頁面。

#### 當天成果

- 狀態：完成——審閱頁面每種標記一行，寫明 [v] 不是保留原文、要沿用原文也標 [x]，以及通過後原文整份被取代。
