# Task 259 - 處理 recheck-skills 2026-12-20 那一批 build-bundle、check-skill 與 explain-findings 的 finding

**Status**：
- 尚未開始——建立了，未 commit；等使用者看過三份 review page，決定每個 finding 要不要修、怎麼修

**Goal**：
- 讓 build-bundle、check-skill 與 explain-findings 在 Skills Dashboard 上回到沒有 finding 的狀態。
  - 使用者決定要修的 finding 以 check-skill 的 Step 6 修，其餘記下不修的原因。

**Raised**：
- 2026-12-20，chore recheck-skills 在閒置時自動跑的一批，三個 skill 的 Verdict 都不是 ✅ 0 · 0，照 chore 的 step 7 建立

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 54]] - 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill | 本 task 由那個 chore 的 step 7 建立。 |
| [[Task 254]] - 建立排程工作：使用者閒置、額度夠時自動跑 recheck-skills | 這一批由那個排程工作在使用者閒置時跑。 |
| [[Task 244]] - 處理 check-skill 自我檢查 run 261213.104 的 recommendation 與幾個 checker defect | check-skill 的 1.2、2.1、3.1、4.1、4.2、4.4 在 run 261213.104 已經找到，還沒處理。 |
| [[Task 249]] - 處理 recheck-skills 2026-12-15 那一批 gen-skill、imp-app 與 asd-ste 的 finding | 上一批；兩批的 checker defect 有幾個相同，例如 `files_scanned` 把 `.md` 記成 script。 |

## 1. 背景

**表 1：這一批的三個 skill**

| Skill | Run | Verdict | Review page |
| --- | --- | --- | --- |
| build-bundle | 261220.1 | ⚠️ 0 · 2 | `http://127.0.0.1:8792/261220.1/`；`checkpoints/check-skill/261220.1/review.html` |
| check-skill | 261220.2 | ⚠️ 0 · 10 | `http://127.0.0.1:8792/261220.2/`；`checkpoints/check-skill/261220.2/review.html` |
| explain-findings | 261220.3 | ❌ 1 · 7 | `http://127.0.0.1:8792/261220.3/`；`checkpoints/check-skill/261220.3/review.html` |

- 網址要 review server 在跑才開得了。
- 三次 run 都只跑到 check-skill 的 Step 5，做了全部 6 個 check，沒有改 skill；三個的 Needs check 都清掉，指紋都記下了。
- 下面的行號是 run 的 `entries.json` 給的 line reference；每個 finding 的修法與選項在 review page 上。
- 三次 run 也記下了 checker defect，都在各自的 `entries.json`，不在本 task 的 finding 裡：
  - 261220.1：criterion 1.23 沒有像 1.16 那樣排除測試 script，但 `overview.files_not_listed` 排除了 `scripts/test_build_bundle.py`。
  - 261220.2：`twin_literal_group_links` 把反引號裡的示範連結也算進去；`script_step_references` 列出引號內例句的 Step 1；`hardcoded_paths` 把 test_*.py 的測試資料當成路徑，也把字串裡的 `f:\n` 當成磁碟機代號；`files_scanned` 把 `scripts/lint_skill.md` 記成 script；沒有 criterion 比對 README 的 Files Each Step Uses 裡 Step 0 的清單；`terms_defined_in_configuration` 不分大小寫，漏了 4.4；英文檔 checking-criteria.md 的寫死連結不在任何 fact 裡。
  - 261220.3：`files_scanned` 把 `scripts/render_findings.md` 記成 script；`hardcoded_paths` 把 test_render_findings.py 的測試資料當成路徑；criterion 6.6 沒說同一個 command 先檢查、後寫的檔怎麼判；criterion 4.4 沒說 glossary 重述規則算 issue 還是 recommendation。

### build-bundle

- Run 261220.1，⚠️ 0 · 2，`checkpoints/check-skill/261220.1/review.html`。

**表 2：build-bundle 的 finding**

| Entry | 種類 | Criterion | 說明 | 行號 |
| --- | --- | --- | --- | --- |
| 1.1 | recommendation | 1.3 | `# CONFIGURATION` 沒有給 Step 1 執行的 build_bundle.py | SKILL.md:96、97、18-19 |
| 1.2 | recommendation | 1.13 | README.md 的 header quote 有 3 個相依檔 CHANGED | README.md:6、7、9 |

### check-skill

- Run 261220.2，⚠️ 0 · 10，`checkpoints/check-skill/261220.2/review.html`。

**表 3：check-skill 的 finding**

| Entry | 種類 | Criterion | 說明 | 行號 |
| --- | --- | --- | --- | --- |
| 1.1 | recommendation | 1.13 | README.md 的 header quote 有 4 個依賴是 CHANGED | README-tw.md:7-8、10-11；README.md:7-8、10-11 |
| 1.2 | recommendation | 1.13 | checking-criteria.md 與 lint_skill.md 的 header quote 有 3 個依賴是 CHANGED | references/checking-criteria-tw.md:3-4；scripts/lint_skill-tw.md:4 |
| 1.3 | recommendation | 1.20 | Step 2 沒說 scan_skill.py exit 1 與 lint_skill.py exit 2 時怎麼辦 | SKILL-tw.md:285；scripts/lint_skill.py:367、373；scripts/scan_skill.py:1948 |
| 1.4 | recommendation | 1.20 | Step 5 沒說 update_dashboard.py 出錯結束時怎麼辦 | SKILL-tw.md:477、484；scripts/update_dashboard.py:211、238、314 |
| 2.1 | recommendation | 2.4 | checking-criteria-tw.md 有 8 個連結把 skill group 的根寫死 | references/checking-criteria-tw.md:71、98、103、124、158、335、410 |
| 3.1 | recommendation | 3.2 | description 沒提 Step 2 每次都寫的 lint.txt | SKILL-tw.md:3、283 |
| 4.1 | recommendation | 4.1 | 內文用 inline code 寫 `# CONFIGURATION` 的檔名，而不是粗體的 term | SKILL-tw.md:101、103、241、311、468 |
| 4.2 | recommendation | 4.4 | Step 2 用「該 script」，但這個 step 執行兩支 script | SKILL-tw.md:250、252 |
| 4.3 | recommendation | 4.4 | glossary 的 **choice** 重述了 Step 6 的預設套用規則 | SKILL-tw.md:55-56、500 |
| 4.4 | recommendation | 4.5 | `# CONFIGURATION` 的 **Checked skill** 指目錄，但沒有一處用它指目錄 | SKILL-tw.md:88 |

### explain-findings

- Run 261220.3，❌ 1 · 7，`checkpoints/check-skill/261220.3/review.html`。

**表 4：explain-findings 的 finding**

| Entry | 種類 | Criterion | 說明 | 行號 |
| --- | --- | --- | --- | --- |
| 1.1 | recommendation | 1.3 | `# CONFIGURATION` 沒有給 Step 1 用的 render_findings.md 與 Step 2 執行的 review_server.js | SKILL.md:36、188、195、214、217 |
| 1.2 | recommendation | 1.12 | Files Each Step Uses 的粗體句沒提 Step 0 執行 `render_findings.py --runs` | README.md:148、157-158 |
| 1.3 | recommendation | 1.13 | README.md 的 header quote 有 3 個依賴是 CHANGED | README.md:6-7、9 |
| 1.4 | recommendation | 1.20 | Step 4 只說 exit 2 是 answers.json 讀不到，script 還有其他 exit 2 的原因 | SKILL.md:255；scripts/render_findings.py:434-436、450-452、516-520、525-537 |
| 3.1 | recommendation | 3.5 | description 沒有「review page」；description 已有 1023 字元，加字就要刪字 | SKILL.md:3 |
| 4.1 | issue | 4.4 | **findings.yaml** 與 **highlights.yaml** 的 glossary 條目重抄 render_findings.md 的形狀，且已經漏了欄位 | SKILL.md:27、29；scripts/render_findings.md:27-70、112 |
| 4.2 | recommendation | 4.4 | glossary 的 **answers.json** 重述了 MUST FOLLOW 的單一寫入者規則 | SKILL.md:31、63 |
| 6.1 | recommendation | 6.2 | findings.yaml 到 Step 4 的箭頭應是藍色：option 的 label 從它進入 step_4.yaml | README.md:99、106、128 |

### 白話說明

排程工作在使用者不在時，用 check-skill 重查了三個 skill，三個都找到要修的地方，但都還沒改。
只有 explain-findings 有一個 issue：它的 glossary 抄了另一份文件的欄位，已經抄漏了；其餘都是 recommendation。
一句話：看三份 review page，決定每個 finding 修不修、怎麼修。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ 三份 review page 上每個 entry 的修法與選項，以及使用者在 page 上設的 choice。

### 收集的資料

—

### 要問使用者的問題

- ⬜ 表 2 到表 4 的每個 finding 要不要修、怎麼修。
- ⬜ check-skill 的 finding 與 [[Task 244]] 重疊的部分，要在本 task 修，還是併進 [[Task 244]]。
- ⬜ 三次 run 記下的 checker defect 要不要另開 task，或併進 [[Task 244]]。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 照使用者的回答，對三次 run 各跑 check-skill 的 Step 6。

## 5. 驗證

- 三個 skill 修過之後再跑一次 check-skill，Skills Dashboard 上它們的 Verdict 沒有 finding，或只剩使用者決定不修的 finding。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-20

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 建立

- chore recheck-skills 閒置時自動跑的一批建立了本 task，未 commit。
