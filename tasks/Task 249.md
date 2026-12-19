# Task 249 - 處理 recheck-skills 2026-12-15 那一批 gen-skill、imp-app 與 asd-ste 的 finding

**Status**：
- 尚未開始——建立了，未 commit；等使用者看過三份 review page，決定每個 finding 要不要修、怎麼修

**Goal**：
- 讓 gen-skill、imp-app 與 asd-ste 在 Skills Dashboard 上回到沒有 issue 的狀態。
  - 使用者決定要修的 finding 以 check-skill 的 Step 6 修，其餘記下不修的原因。

**Raised**：
- 2026-12-15，chore recheck-skills 在閒置時自動跑的一批，三個 skill 的 Verdict 都不是 ✅ 0 · 0，照 chore 的 step 7 建立

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 54]] - 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill | 本 task 由那個 chore 的 step 7 建立。 |
| [[Task 254]] - 建立排程工作：使用者閒置、額度夠時自動跑 recheck-skills | 這一批由那個排程工作在使用者閒置時跑。 |
| [[Task 243]] - 取消 run step N：11 個 skill、SKILL-tmp.md、gen-skill 與 check-skill 的判準 | gen-skill 的 1.4 與 6.1 是那裡改 README 時沒跟上的地方。 |
| [[Task 240]] - asd-ste 改成兩個指令：產生草稿與 review page，看過之後再取代原檔 | asd-ste 的 4 個 issue 都來自那裡加的 `draft` 與 `replace` 兩個 command。 |

## 1. 背景

**表 1：這一批的三個 skill**

| Skill | Run | Verdict | Review page |
| --- | --- | --- | --- |
| gen-skill | 261215.1 | ❌ 7 · 3 | `http://127.0.0.1:8792/261215.1/`；`checkpoints/check-skill/261215.1/review.html` |
| imp-app | 261215.2 | ❌ 4 · 6 | `http://127.0.0.1:8792/261215.2/`；`checkpoints/check-skill/261215.2/review.html` |
| asd-ste | 261215.3 | ❌ 4 · 2 | `http://127.0.0.1:8792/261215.3/`；`checkpoints/check-skill/261215.3/review.html` |

- 網址要 review server 在跑才開得了。
- 三次 run 都只跑到 check-skill 的 Step 5，做了全部 6 個 check，沒有改 skill；三個的 Needs check 都清掉，指紋都記下了。
- 下面的行號是 run 的 `entries.json` 給的 line reference，多數是 twin 的行號；每個 finding 的修法與選項在 review page 上。
- 三次 run 也記下了 checker defect，都在各自的 `entries.json`，不在本 task 的 finding 裡：
  - 261215.1：`scan_skill.py` 不比對 `linkStyle` 的編號與箭頭數；`step_saves` 把只是舉例的一行當成存檔行；criterion 6.3 沒說 Step 1 存的回答被後面的 step 讀時怎麼判。
  - 261215.2：`unlisted_links` 用檔名比對 `through`；criterion 5.9 抓不到 placeholder 填入之後才含引號的參數；沒有 criterion 檢查 README.md 內文的舊名，例如 README.md:245 的 copy maker。
  - 261215.3：沒有 criterion 比對 README 的「When the Skill Is Changed」與 step，README.md:526 還說 `stopped_at: step_7`；criterion 1.4 沒說一個 step 跑在兩個 command、只在一條路存檔時怎麼判。

### gen-skill

- Run 261215.1，❌ 7 · 3，`checkpoints/check-skill/261215.1/review.html`。

**表 2：gen-skill 的 finding**

| Entry | 種類 | Criterion | 說明 | 行號 |
| --- | --- | --- | --- | --- |
| 1.1 | issue | 1.25 | `# MUST FOLLOW` 要提早停止的執行也顯示 run record 的路徑，但 Step 0 有四處在寫出 run record 之前就停下 | SKILL-tw.md:70、63、112、121 |
| 1.2 | recommendation | 1.13 | README.md 與 README-tw.md 的 header quote 有 4 個相依檔 CHANGED | README.md:7、8、10、12 |
| 1.3 | recommendation | 1.20 | Step 5 只說 depends_on.py 在「一行指不到檔」時以 `2` 結束，script 還有別的原因 | SKILL-tw.md:331 |
| 1.4 | recommendation | 1.23 | Overview 表說 Step 1 問「一次執行能否從某個 step 接續」，Step 1 已經不問 | README-tw.md:31、183；SKILL-tw.md:164-182 |
| 4.1 | issue | 4.4 | Step 6 重述 chinese skill 會做的事 | SKILL-tw.md:343、345 |
| 4.2 | issue | 4.4 | Step 3 重述 skill-writing.md 的三條規則 | SKILL-tw.md:196、62 |
| 4.3 | issue | 4.4 | `# MUST FOLLOW` 重述 skill-writing.md「SKILL.md 不連到 README.md」的規則 | SKILL-tw.md:71-72、62 |
| 4.4 | issue | 4.4 | Step 5 重述 skill-writing.md 對 Purpose 與 scripted-versus-not 回答的規則 | SKILL-tw.md:313、315、277 |
| 6.1 | issue | 6.2 | `linkStyle` 列了不存在的箭頭 47 | README.md:118；README-tw.md:118 |
| 6.2 | issue | 6.3 | Step 7 用 Step 1 對 twin 的回答，圖上沒有 Output choices 到 Step 7 的箭頭 | SKILL-tw.md:360；README-tw.md:110-116、98 |

### imp-app

- Run 261215.2，❌ 4 · 6，`checkpoints/check-skill/261215.2/review.html`。

**表 3：imp-app 的 finding**

| Entry | 種類 | Criterion | 說明 | 行號 |
| --- | --- | --- | --- | --- |
| 1.1 | issue | 1.4 | Step 2 與 Step 4 各有一個停止點，沒有以 `--stopped` 更新 run record | SKILL-tw.md:477、608、485、557 |
| 1.2 | issue | 1.25 | Step 2、3、7 在 throwaway copy 上啟動伺服器，卻沒說要停掉它 | SKILL-tw.md:176、427、487、490 |
| 1.3 | recommendation | 1.3 | `# CONFIGURATION` 只給了 **lifecycle.py**，step 以路徑叫用的另外 8 個 script 沒有給 | SKILL-tw.md:111、114、365、381 |
| 1.4 | recommendation | 1.13 | README.md 的 header quote 有 8 個相依檔 CHANGED，gate.md 與 lifecycle.md 和它們的 twin 的 [[ste-custom]] 也 CHANGED | README.md:5-12；README-tw.md:5-12 |
| 1.5 | recommendation | 1.13 | SKILL.md 連到 **playwright-cli/SKILL.md**，header quote 與 Tracked Dependencies 卻沒有宣告它 | SKILL-tw.md:193；README-tw.md:3、14、447 |
| 1.6 | recommendation | 1.20 | Step 4 沒說要指名 run_app_tests.py 的 `undiscoveredTestFiles` | scripts/run_app_tests.py:211；SKILL-tw.md:166、608、641 |
| 1.7 | issue | 1.25 | Step 3 的 **Undoes** 要指名已結束 **cycle** 的 entry，`# MUST FOLLOW` 卻說 update 只讀這個 cycle 的 update entry | SKILL-tw.md:187、571、580、535 |
| 4.1 | recommendation | 4.1 | Step 0 寫出 **referenced notes** 目錄的字面路徑，而不是用 `# CONFIGURATION` 的名字 | SKILL-tw.md:354、112 |
| 4.2 | recommendation | 4.5 | glossary 定義了 **lifecycle**，SKILL.md 卻沒有一處用到它 | SKILL-tw.md:33、297 |
| 5.1 | issue | 5.9 | Step 3 到 Step 7 的存檔把含文字的 entry 以 JSON 直接放在命令列上 | SKILL-tw.md:587、652、670、717 |

### asd-ste

- Run 261215.3，❌ 4 · 2，`checkpoints/check-skill/261215.3/review.html`。

**表 4：asd-ste 的 finding**

| Entry | 種類 | Criterion | 說明 | 行號 |
| --- | --- | --- | --- | --- |
| 1.1 | recommendation | 1.13 | README 的 header quote 有 4 個相依檔 CHANGED | README-tw.md:7、8、10、11 |
| 1.2 | recommendation | 1.13 | ReviewPage-RSDC 的 header quote 記錄的 ste-custom.md 已改過 | references/ReviewPage-RSDC.md:7；references/ReviewPage-RSDC-tw.md:7 |
| 1.3 | issue | 1.1 | description 有 1205 字元，超過 1024 的上限 | SKILL-tw.md:4 |
| 1.4 | issue | 1.25 | MUST FOLLOW 說 `replace` command 只執行 Step 0 與 Step 7，但 Step 7 會重跑 Step 3 與 Step 6 | SKILL-tw.md:113、25、545、549 |
| 4.1 | issue | 4.4 | MUST FOLLOW 再說一次兩個 command 各執行哪些 step | SKILL-tw.md:113、24、25 |
| 6.1 | issue | 6.3 | Dataflow 沒畫 Step 7 讀 Prompt，並把 `replace` command 的 prompt 寫進 run record | SKILL-tw.md:576、116；README-tw.md:102、201 |

### 白話說明

排程工作在使用者不在時，用 check-skill 重查了三個 skill，三個都找到要修的地方，但都還沒改。
asd-ste 的 description 超過 1024 字元最要緊：loader 會直接略過這個 skill。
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

- ⬜ 表 2 到表 4 的每個 finding 要不要修；四個 decision entry 選哪個選項：imp-app 的 1.7 與 4.2，asd-ste 的 1.3 與 1.4。
- ⬜ 三次 run 記下的 checker defect 要不要另開 task，或併進 [[Task 244]]。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 照使用者的回答，對三次 run 各跑 check-skill 的 Step 6。

## 5. 驗證

- 三個 skill 修過之後再跑一次 check-skill，Skills Dashboard 上它們的 Verdict 沒有 issue，或只剩使用者決定不修的 finding。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-15

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 建立

- chore recheck-skills 閒置時自動跑的一批建立了本 task，未 commit。
