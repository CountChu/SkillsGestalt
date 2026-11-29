# Task 125 - 給 check-rsdc 一個審核頁，在頁面上選要套用的 item

**Status**：
- 完成——check-rsdc 的審核頁在 run 261115.5 實際用過，Step 5 讀到的選擇正確；`/check-skill check-rsdc` 三次找到的 8 項都已套用，run 261115.11 六項全 ✅。

**Goal**：
- check-rsdc 有一個像 asd-ste 那樣的審核頁，使用者在頁面上選要套用的 item，不必在對話打編號。
  - 照與使用者定下的設計（表 1）寫 `make_review.py` 與 `review_server.js`，改 SKILL.md、README.md 與 twin，CHANGES.md 加一條。
  - 真的跑一次 `/check-rsdc` 時，審核頁上的選擇與 Step 5 套用的 item 一致。
- 跑 `/check-skill check-rsdc`，處理它的 finding，最後沒有未處理的 finding。

**Raised**：
- 2026-11-15，使用者對 InvFinSight-RSDC.md 跑了四次 check-rsdc（run 261115.1 到 261115.4），每次都要在對話打 `5.1–5.5, 5.6(a)` 這種編號，問能不能像 asd-ste 一樣有審核頁。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 119]] - 新增 check-rsdc skill：對照 RSDC-Standard.md 檢查一份 RSDC | 新增 check-rsdc 並把 `check_rsdc.py` 搬到 `scripts/`；本 task 給它加審核頁。 |
| [[Task 121]] - 寫清楚 asd-ste 審閱頁面上 review status 的意思 | 寫清楚 asd-ste 審核頁上 review status 的意思；本 task 的卡片選擇參考了它的「待解釋」。 |

## 1. 背景

check-rsdc 的 Step 4 只在對話中呈現報告，使用者在對話打編號選要套用的 item，Step 5 照編號改 RSDC。
item 一多，要對照 RSDC 與 twin 的某一行，得自己開檔案找；選了什麼也只留在對話裡。
asd-ste 的 Step 6 已經有審核頁：`make_review.py` 產生 `step_6-review.html`，`review_server.js` 在 127.0.0.1:8790 服務頁面，把標記存進 `step_6-status.json`。
本 task 給 check-rsdc 做一個同樣用途的審核頁。

## 2. 結論

**表 1：與使用者定下的設計（2026-11-15，兩輪提問）**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 伺服器 | check-rsdc 自己一支 `review_server.js`，port 8791；asd-ste 的伺服器與它的 ReviewPage-RSDC.md 都不動 |
| 2 | Working Dir | 整個從 Temp Dir 改成 Checkpoint Dir `checkpoints/check-rsdc/{yymmdd}.{N}/`：狀態檔要留到 Step 5，Step 5 可能在另一個 session |
| 3 | 卡片上的選擇 | direct fix：套用・略過・待解釋；decision item：option 字母・略過・待解釋；另有一行備註。待解釋的 item 不套用，由 agent 在對話說明 |
| 4 | Step 5 怎麼開始 | 使用者在對話回 `apply`，Step 5 讀狀態檔；對話直接打編號仍可用，且以打的為準，並列出與頁面不同之處 |
| 5 | 審核頁的設計文件 | 先不寫（不仿 asd-ste 寫 ReviewPage-RSDC.md），之後要再用 gen-rsdc-app 補 |
| 6 | 資料格式 | agent 在 Step 4 寫 `items.json`，`make_review.py` 檢查行號後建頁；狀態存 `review-status.json` |
| 7 | 多份 RSDC | 一次執行一頁，每份 RSDC 一個分頁 |
| 8 | 紀錄 | CHANGES.md 加一條；開本 task；做完由使用者 commit |

**表 2：改動的檔案**

| 檔案 | 改動 |
| --- | --- |
| [make_review.py](../skill-groups/common/skills/check-rsdc/scripts/make_review.py) | 新增。`build` 由 `items.json` 建 `review.html`，規則不符或行號不存在時每項一行 `[FAIL]`、結束碼 1、不寫頁；`selections` 印出狀態檔的選擇與選取行 |
| [review_server.js](../skill-groups/common/skills/check-rsdc/scripts/review_server.js) | 新增，從 asd-ste 的伺服器改寫。port 8791，服務 `checkpoints/check-rsdc`，首頁列出每次執行與進度；拒絕頁面上沒有的 key 或選項 |
| [SKILL.md](../skill-groups/common/skills/check-rsdc/SKILL.md) 與 SKILL-tw.md | description、glossary（Checkpoint Dir、items file、line reference、review page、choice、status file、review builder、review server）、CONFIGURATION、MUST FOLLOW、Step 4（寫 items file、建頁、確認伺服器）、Step 5（讀選擇） |
| [README.md](../skill-groups/common/skills/check-rsdc/README.md) 與 README-tw.md | DFD 加上 items file、review page、status file、Review server 與 Choices，藍色箭頭重新編號；Step Purposes、Files Each Step Uses、When the Skill Is Changed |
| [CHANGES.md](../skill-groups/common/CHANGES.md) | 2026-11-15 一條：Forge 要 Node.js 才能用審核頁，`temp/check-rsdc/` 改成 `checkpoints/check-rsdc/` |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 設計與實作

- 讀了 asd-ste 的 Step 6、`make_review.py`、`review_server.js` 與 ReviewPage-RSDC.md，check-rsdc 的 SKILL.md 與 README.md，skill-writing.md 與 run-data-rules.md。
- 衝突：check-rsdc 原本的 MUST FOLLOW 說它不寫 step 檔、報告只在對話、用 Temp Dir。
  改成：仍不寫 step 檔與 MD report，報告在對話與審核頁，Working Dir 改 Checkpoint Dir；狀態檔只由 review server 寫，不屬於任何 step。
- item 的 key 是 `<RSDC 編號>:<item 編號>:<內容 hash 前 8 碼>`，所以 item 內容改了，舊的選擇不會跑到新 item 上。
- Original 行由 builder 從檔案讀出整行，agent 不必抄，也不會抄錯。
- 以 scratchpad 的假 workspace 與 InvFinSight-RSDC.md 測試：建頁、點行號捲到 RSDC 與 twin 的同一行、點選後存進 `review-status.json`、重建後保留選擇、`selections` 印出 `2.1, 2.2(a)`；錯的行號、錯的 item 編號、不存在的推薦 option 都得到 `[FAIL]` 而不寫頁；伺服器拒絕不存在的 key 與選項。

#### 檢查

**表 3：README 列的檢查**

| 檢查 | 結果 |
| --- | --- |
| `check_parity.py` SKILL.md／SKILL-tw.md | 0 failure；1 個 warning（`check` 不加粗的次數），改之前就有 |
| `check_parity.py` README.md／README-tw.md | 0 failure |
| `diff_md.py --verify` | 兩份 twin 在 change set 之外都逐字未動 |
| `depends_on.py check` README.md | 14 個都 UNCHANGED |
| reformat_md.py（md-style） | 對副本跑，兩份檔案與 twin 都沒有變動 |
| `check_ste.py` SKILL.md、README.md | 兩份都 PASS（改寫過長句、分號與一段超過 6 句） |
| check-skill 的 `scan_skill.py` | 沒有缺少的 step、沒有多寫入者的 record、沒有無來源的資料 |
| `/check-skill check-rsdc` 全部 check | run 261115.5：2 個 issue、4 個 recommendation，全部套用；run 261115.6：1 個 issue（6.1 DFD 沒畫 Step 0 讀 checked RSDC）、1 個 recommendation（4.1 **RSDC** 的定義重述 MUST FOLLOW），是 [[Task 124]] 改了 criteria 之後判出的，也已套用；run 261115.11：六項全 ✅，Skills Dashboard 的 needs check 清除 |
| `/check-rsdc` InvFinSight-RSDC.md | run 261115.5：7 個 item，使用者在頁面上選了 5 個、標 2 個待解釋；`selections` 讀出 `4.2, 4.3(a), 5.1, 7.1, 7.2(a)`，與頁面一致 |

- chinese 的 run record：SKILL.md 是 261115.12，README.md 是 261115.11。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 以真的 `/check-rsdc` 跑一次（run 261115.5）。
  README 說 check 2 應找到約 20 處 forward reference，已過時，已改成七項 check 都執行、審核頁顯示每個 item、Step 5 套用頁面上選的 item。
- ✅ Step 2 - 跑 `/check-skill check-rsdc`，處理它的 finding（run 261115.5、261115.6、261115.11）。
- ✅ Step 3 - commit 本 task 的檔案。

## 5. 驗證

- 表 3 每一項都通過，最後兩項跑過且沒有未處理的 finding。
- 真的跑一次時，審核頁上的選擇與 Step 5 套用的 item 一致。

## 6. 知識

—

## 7. 日誌

### 2026-11-15

#### 當天摘要

- 提出並實作
  - 提出並實作：兩輪提問定下設計（表 1），新增兩支腳本，改 SKILL.md、README.md 與兩個 twin，CHANGES.md 加一條；腳本檢查都通過（表 3），還沒以真的 `/check-rsdc` 跑。
- 第一次真的用審核頁
  - check-rsdc run 261115.5 第一次真的使用審核頁：`make_review.py` 在 `.venv` 的 Python 3.10 上因 f-string 運算式含反斜線而無法執行（先前用系統 python3 測試沒發現），已改成先算好 `init_json`；之後建頁、伺服器、存檔與 `selections` 都正常。
- check-skill 的 finding
  - check-skill run 261115.5 檢查 check-rsdc：本 task 把 description 加長到 1126 字元，超過 loader 上限 1024，也沒提到常駐的 review server；另有 4 個 recommendation。
    全部在同一天套用，description 改成 1010 字元；check-skill 的審核頁另開 [[Task 127]]。
- 改用 Run Number 261115.11
  - 重新檢查時先用了 Run Number 261115.10，但另一個 session 已經用它跑 `/check-skill asd-ste`（只做到 Step 1）；掃描器把 check-rsdc 的 facts file 寫進了它的 `checkpoints/check-skill/261115.10/`。
    那個目錄是我的掃描器建的、只有我的檔，已移除，改用 261115.11，並先寫 run record 占住號碼再掃描。
- 結案
  - check-skill run 261115.6 的 4.1、6.1 補做 Step 6 套用；run 261115.11 重新檢查 check-rsdc，六項全 ✅；README 改掉過時的檢查說明（約 20 處 forward reference）。
    task 完成。

#### 當天成果

- 狀態：完成——check-rsdc 的審核頁在 run 261115.5 實際用過，Step 5 讀到的選擇正確；`/check-skill check-rsdc` 三次找到的 8 項都已套用，run 261115.11 六項全 ✅。
