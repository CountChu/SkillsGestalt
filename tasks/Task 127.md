# Task 127 - 給 check-skill 一個審核頁，在頁面上選要套用的 item

**Status**：
- 完成——check-skill 有了自己的審核頁（port 8792），以 `/check-skill check-skill` 實際跑過兩次：第一次找到的 4 項在頁面上選取、回 `apply` 套用，第二次六項全 ✅。

**Goal**：
- check-skill 有自己的審核頁：在頁面上選要套用的 item，Step 6 照頁面上的選擇套用。
  - check-skill 的 scripts/ 另有一份 `make_review.py` 與 `review_server.js`，port 8792；line reference 指名檔案，每個受檢 skill 一個分頁。
  - Working Dir 改成 Checkpoint Dir，讓狀態檔留到 Step 6。
  - SKILL.md、README.md 與兩個 twin 跟著改，CHANGES.md 加一條。
- 實際跑一次 `/check-skill`，頁面上的選擇與 Step 6 套用的 item 一致；再以 `/check-skill check-skill` 檢查改過的 skill。

**Raised**：
- 2026-11-15，[[Task 125]] 給 check-rsdc 做了審核頁之後，使用者對 check-rsdc 跑 `/check-skill`（run 261115.5），要 check-skill 也有一樣的審核頁。

**Depends on**：
- [[Task 124]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 124]] - 修正 check-skill run 261115.3 找到的 3 個 checker 缺陷 | 正在改 check-skill 的準則；本 task 等它 commit。 |
| [[Task 125]] - 給 check-rsdc 一個審核頁，在頁面上選要套用的 item | check-rsdc 的審核頁；本 task 照它的做法，另做一份。 |

## 1. 背景

check-skill 的 Step 4 只在對話中呈現報告，使用者以 `fix 1.1 3.2` 這類編號回答，Step 6 照編號改受檢的 skill。
[[Task 125]] 給 check-rsdc 做了審核頁：Step 4 寫 `items.json`，`make_review.py` 建 `review.html`，`review_server.js`（port 8791）把卡片上的選擇存進 `review-status.json`，Step 5 在使用者回 `apply` 後讀它。
check-skill 的 item 格式與 check-rsdc 相同（direct fix：Problem → Fix；decision item：Original → Problem → Options），所以可照同一套做法。

## 2. 結論

**表 1：與使用者定下的設計（2026-11-15，兩輪提問）**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 程式 | check-skill 另做一份 `make_review.py` 與 `review_server.js`，放在 check-skill/scripts/；不與 check-rsdc 或 asd-ste 共用 |
| 2 | Port | 8792（asd-ste 8790、check-rsdc 8791） |
| 3 | Working Dir | 從 Temp Dir 改成 Checkpoint Dir `checkpoints/check-skill/{yymmdd}.{N}/`：狀態檔要留到 Step 6，Step 6 可能在另一個 session；`scan_skill.py` 寫 `facts.yaml` 的位置跟著改 |
| 4 | 檔案欄 | 每個受檢 skill 一個分頁；下半部左欄英文檔、右欄它的 `-tw` twin（沒有 twin 就一欄）；點 line reference 時切到該檔，例如 SKILL.md、README.md、scripts 或 references 的某一行 |
| 5 | 時機 | 等 [[Task 124]] commit 它對 check-skill 的 SKILL.md、README.md、checking-criteria.md 與 twin 的改動之後才動 check-skill |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 提出

- check-skill run 261115.5 檢查 check-rsdc，六項 check 全做：2 個 issue（1.1 description 1126 字元，超過 1024；3.1 沒提到常駐的本機 review server），4 個 recommendation（1.2、4.1、4.2、4.3）；兩個 issue 都是 [[Task 125]] 加長 description 時造成的。
- 使用者選 fix all，Step 6 在同一天套用，description 改成 1010 字元，Skills Dashboard 上 check-rsdc 標了 needs check。
- 那次的 checker 缺陷：`scan_skill.py` 只認得寫在同一行的粗體句，Files Each Step Uses 的答案拆成兩行時讀成沒有回答。

#### 兩支程式

- [make_review.py](../skill-groups/common/skills/check-skill/scripts/make_review.py)：`build` 由 `items.json` 建 `review.html`，`selections` 印出 `fix check-rsdc 4.1, …` 這種 Step 6 讀得懂的選取行。
  `items.json` 以 `skills` 列出每個受檢 skill（`n`、`skill`、`group`、`dir` 絕對路徑、`verdict`、`totals`、只含有跑的 check 的 `checks`）；每個 item 另有 `severity` 與 `criterion`；line reference 是 `{{<相對於 skill 目錄的檔案>:N}}`，指到 `-tw.md` 時在英文檔那一組的右欄標出。
  不在 skill 目錄裡的檔案、不存在的行、格式不對的 `{{…}}`、編號不連續、沒有跑的 check 都會 `[FAIL]` 而不寫頁。
- [review_server.js](../skill-groups/common/skills/check-skill/scripts/review_server.js)：從 check-rsdc 的那支改，port 8792，服務 `checkpoints/check-skill`，首頁列出每次執行的 skill 與進度。
- 以 scratchpad 的假 workspace 測：兩個 skill 的分頁、下拉選檔、點 script 與 twin 的行號、存檔、重建保留選擇、`selections`、拒絕不存在的 key、Python 3.10 編譯，都正常。

#### 文件與掃描器

- [SKILL.md](../skill-groups/common/skills/check-skill/SKILL.md)：description 原本已有 1016 字元，加上審核頁後重寫成 977 字元；glossary 的 Temp Dir 換成 Checkpoint Dir，新增 items file、line reference、review page、choice、status file；CONFIGURATION 加 Review Builder、Review Server 與四個檔名；MUST FOLLOW 寫明每個檔的寫入者；Step 0 檢查兩支新程式；Step 4 寫 items file、建頁、確認伺服器；Step 6 收到 `apply` 時讀 status file。
- [README.md](../skill-groups/common/skills/check-skill/README.md)：DFD 加上 items file、review page、status file、Review Server 與 Choices，藍色箭頭補上 42–45、49–51；Step Purposes、Files Each Step Uses（Steps 2、4、5 執行 script）、When the Skill Is Changed。
- `scan_skill.py` 的 facts file 改寫到 `checkpoints/check-skill/{yymmdd}.{N}/facts.yaml`。
- 兩個 twin 照 chinese skill 改（run record 261115.20、261115.21）：parity 都是 0 failure，`diff_md.py --verify` 確認改動範圍外未動；改到的行把「腳本」改為 script。

**表 2：README 列的檢查**

| 檢查 | 結果 |
| --- | --- |
| `scan_skill.py` asd-ste、gen-skill、check-skill | README 沒有缺少的標題，Step Purposes 與 Files Each Step Uses 都沒有缺少的 step；asd-ste 的 header quote 有一項 CHANGED（`depends_on.py`，2026-10-16 記錄），與本 task 無關 |
| `check_parity.py` | 兩組都是 0 failure |
| `depends_on.py check` README.md | 8 個都 UNCHANGED |
| md-style（reformat_md.py 對副本） | 沒有變動 |
| `/check-skill check-skill` | run 261115.8：2 個 issue、2 個 recommendation，經審核頁全部套用；run 261115.9：六項全 ✅，Skills Dashboard 的 needs check 清除 |

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 確認 [[Task 124]] 已 commit，再讀 check-skill 的 [README.md](../skill-groups/common/skills/check-skill/README.md)，照 When the Skill Is Changed 一起改。
- ✅ Step 2 - 以 check-rsdc 的 [make_review.py](../skill-groups/common/skills/check-rsdc/scripts/make_review.py) 與 [review_server.js](../skill-groups/common/skills/check-rsdc/scripts/review_server.js) 為底，寫 check-skill 的兩支程式：line reference 要指名檔案（例如 `{{SKILL.md:44}}`、`{{README.md:216}}`），一頁多個 skill 分頁，port 8792。
- ✅ Step 3 - 改 check-skill 的 SKILL.md（glossary、CONFIGURATION、MUST FOLLOW、Step 4、Step 6）、README.md（Dataflow、Step Purposes、Files Each Step Uses）與兩個 twin；`scan_skill.py` 的 Working Dir 改成 Checkpoint Dir。
- ✅ Step 4 - CHANGES.md 加一條（Forge 要 Node.js 才能用審核頁；`temp/check-skill/` 改成 `checkpoints/check-skill/`）。
- ✅ Step 5 - 實際跑一次 `/check-skill`，在頁面上選 item，確認 Step 6 讀到的選擇正確；再以 `/check-skill check-skill` 檢查改過的 skill。

## 5. 驗證

- check-skill README 列的檢查都通過，`check_ste.py` 對改過的 SKILL.md 與 README.md 是 PASS，description 不超過 1024 字元。
- 實際跑一次時，審核頁上的選擇與 Step 6 套用的 item 一致。

## 6. 知識

—

## 7. 日誌

### 2026-11-15

#### 當天摘要

- 提出
  - 提出：兩輪提問定下設計（表 1）；check-skill run 261115.5 對 check-rsdc 的 5 個 item 已套用。
- 寫兩支程式
  - 寫好 check-skill 的 `make_review.py` 與 `review_server.js` 並測過（第 3 章）；check-skill 的 SKILL.md 等文件還沒改。
- 改 SKILL.md、README.md 與 twin
  - 改好 check-skill 的 SKILL.md、README.md、兩個 twin 與 `scan_skill.py`，CHANGES.md 加一條；README 列的腳本檢查都通過（表 2）。
- 第一次真的用審核頁
  - check-skill run 261115.8 以改過的 check-skill 檢查它自己，第一次真的用 8792 的審核頁：2 個 issue（3.1 description 寫成 every file、4.1 Temp Dir 沒有定義）與 2 個 recommendation（1.1 Review Builder 與 Review Server 的說明寫在 CONFIGURATION、4.2 Step 4 重述會繼續運作）；使用者在頁面上全部選套用，回 `apply` 後 Step 6 以 `selections` 讀到 `fix 1.1, 3.1, 4.1, 4.2` 並套用，Skills Dashboard 標 needs check。
- 列出 twin 的行號
  - 使用者要求審核頁每個行號旁也列出 twin 的對應行，例如 SKILL.md:15 (SKILL-tw.md:19)：check-skill 與 check-rsdc 的 `make_review.py` 都改成以「同一個標題下、相同距離」對應行號，twin 的 description（folded block）往下一行；點任一個連結時，兩欄各自標出自己的那一行。
    check-skill run 261115.8 與 check-rsdc run 261115.5 的頁面已重建，保留了既有的選擇。
- 結案
  - check-skill run 261115.9 重新檢查 check-skill，六項全 ✅；task 完成。

#### 當天成果

- 狀態：完成——check-skill 有了自己的審核頁（port 8792），以 `/check-skill check-skill` 實際跑過兩次：第一次找到的 4 項在頁面上選取、回 `apply` 套用，第二次六項全 ✅。
