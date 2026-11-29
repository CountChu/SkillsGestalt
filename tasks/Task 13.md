# Task 13 - 讓其他 skill 處理檔頭引用區的依賴格式

**Status**：
- 完成——2026-10-10 新增了 check-md-deps，取代原本 check-skill 那一列，並讓它也檢查 twin 是否落後；chinese、check-wiki-doc 與 check-stop-price 三列也已完成，check-wiki-doc 後來加的兩列也都完成（見表）。

**Goal**：
- 讓 [[Task 8]] 之外的其他 skill 也處理檔頭引用區的依賴格式。
  - 有一個 skill 檢查任何 md 的依賴是否 stale、格式是否正確，也檢查 twin 是否落後。
  - chinese 把紀錄原樣帶進 twin。
  - check-wiki-doc 用依賴掃描判出要檢查的文件。
  - check-stop-price 改用共用的 `depends_on.py`。

**Raised**：
- 2026-10-10，整理「哪些 skill 會處理依賴格式」時提出，接續 [[Task 8]]。

**Depends on**：
- —

**Related**：

- —

## 1. 背景

依賴格式（Task 8）：文件開頭的檔頭引用區，每一行一個連結，後面依序是 `cited`（只算引用到的節時才寫）、確認的日期與指紋，例如 `` > [[SkillCompiler-RSDC]]  `cited`  `2026-10-10`  `bd7932a83cd3` ``。
讀寫它的是共用的 [depends_on.py](../skill-groups/common/scripts/depends_on.py)。

## 2. 結論

- 新增 check-md-deps：`scan_md_deps.py` 給出每個依賴的判定與格式問題，判為 CHANGED 時列出差異；skill 提出編號的修改意見，使用者同意後才修改或 `record`。
  它也以 chinese 的 `diff_md.py` 判斷 twin 是否跟上，取代了原本 check-skill 那一列，check-skill 不必改。
- chinese：檔頭引用區的每一行寫進 kept-English span，`scan_md.py` 與 `check_parity.py` 把 wiki link 也當成連結比對；英文檔 `record` 之後跑一次 chinese，twin 的紀錄就一致。
- check-wiki-doc：step 1 對全部納管文件跑 `scan_md_deps.py`，step 4 對比對過的下層 `record`；架構文件的檔頭逐一列出每份納管文件，文件自己的改動也由依賴掃描判出，手動打勾拿掉。
- InvLlmWiki 的投資系統架構第 2、3、4 節的 6 處 `check-doc` 改為 `check-wiki-doc`，〈文件狀態〉的說明改成由依賴掃描判出；檔頭那 17 行留給下次執行 check-wiki-doc 時補上。
- check-stop-price（InvestForge）：依賴方定為新檔 `rule-copies.md`，Fingerprint Checker 改用 `depends_on.py`，`plan_docs_hash.py` 與 `plan-docs-hash.json` 刪除；StopPriceChecker-RSDC 留 `NO_RECORD`，下次執行時重讀。
- 留下的問題：compile-skill 與 gen-skill 兩列要等觸發條件，移到 [[Task 16]]；check-md-deps 的 Dataflow 有和 [[Task 7]] 同一類的問題。
- 來源：Status、「收集的資料」的「狀態細節」與「已經會處理的」、「要做的」的表格；沒有以 `task 13:` 開頭的 commit，subject 提到這個 task 的是 `5e65804` 與 `8221dc6`，另有 `ca27de1`（chinese）與 `3dc0929`（check-wiki-doc）（只在本地的 tag `archive/master`）。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 狀態細節

compile-skill 與 gen-skill 兩列要等觸發條件，移到 [[Task 16]]。

**已經會處理的**（不必再做）：

- **gen-rsdc-skill**：Step 2 由 RSDC Checker 讀 template 檔頭的紀錄、與標準現在的內容比對，不符就停下；Step 8 在目標 skill 宣告 `> [[<system name>-RSDC]]`；Step 9 用 `record --cited` 記下；寫 RSDC 時保留 template 檔頭那兩行。
- **gen-rsdc-app**（Task 14 從 imp-app 的 `reverse` 抽出）：Step 0 對它的 design template `RSDC-App-tmp.md` 執行 `check`，template 落後於標準就停下；寫 design pair 時保留 template 檔頭那兩行（template 的刪除指示寫明只留上面連到標準的連結）。
  imp-app 的 `reverse` 改由它寫 design pair，自己不再讀寫依賴格式。
- **chinese**：連結目標與 inline code 都原樣抄進 twin，所以 twin 帶著同一份紀錄；但它不執行 `record`（見下表）。
- **check-md-deps**（2026-10-10 新增，[SKILL.md](../skill-groups/common/skills/check-md-deps/SKILL.md)）：檢查任何 md 的依賴是否過時、格式是否正確。
  它的 `scan_md_deps.py` 給出每個依賴的判定與格式問題，判為 CHANGED 時再列出確認日之後的 commit、確認當時的版本（找不到就標為近似）與被引用之節的差異；skill 依 check-wiki-doc 的報告格式，就 Format、Recorded、Current、Twin 四項提出編號的修改意見，使用者以編號同意後才修改，`record` 也一樣。
  不產出 MD report 或 YAML checkpoint。
  **Twin**：目標檔旁邊有 `<name>-tw.md` 時，scanner 以命令執行 chinese 的 `diff_md.py`（Twin Differ），依 git 判斷 twin 是否跟上——`UNCHANGED`、`INCREMENTAL`（附 change set）、`FULL`（附原因，例如 twin 從沒 commit 過，或 twin 自己有未 commit 的修改）或 `UNCHECKED`；Step 3 對使用者指名的 twin 建議執行 chinese skill。
  第一次掃 `.github/common`：20 份 twin 中 18 份 UNCHANGED；`compile-skill/references/Tasks.md` 的 twin 在 6580f9b 就沒有逐行對齊（FULL）。
  它的 Dataflow 有「Step 1、2 讀目標檔，Step 3 才改」（TW twins 也一樣），和 [[Task 7]] 是同一類問題。
  它取代了原本 check-skill 那一列：check-skill 不必改。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

**要做的**：

**表 1：各 skill 要做的事**

| Skill | 現在 | 要做什麼 | 牽涉的檔案 |
|---|---|---|---|
| check-wiki-doc | **已完成（2026-10-10）**：step 1 對全部納管文件跑 check-md-deps 的 `scan_md_deps.py`（`--root` 給 `wikiRootDir`），step 4 在有邊不是 `UNCHANGED` 的上層打 ✓，只打勾、不清除；查了第 6 條時，step 4 對比對過的每個下層 `record`——比對出矛盾也照記，因為紀錄說的是「檢查結果是對著這一版的下層做的」，矛盾寫在 `檢查結果`；文件自己的改動與新納管的文件仍手動打勾（後來由下面「文件自己的改動」一列改為依賴掃描判出），step 5 改完要重跑掃描。第 1 條加上紀錄的格式（只比對連結、不寫 `cited`、`malformed` 算缺口），第 6 條加上掃描的判定與記錄。第一次唯讀掃 InvLlmWiki：17 份中 4 份在最底層、沒有依賴，其餘 13 份的 43 條邊全是 `NO_RECORD`，所以下一次執行會把這 13 份都打 ✓ | — | `check-wiki-doc/SKILL.md`（step 1、4、5）、`references/checking-criteria.md` 第 1、6 條 |
| check-wiki-doc：文件自己的改動 | **已完成（2026-10-10）**：採 (b)。架構文件的檔頭依〈名稱〉欄的順序逐一列出每份納管文件；step 4 檢查完，不論查了哪幾條，都以 `record --target` 在那一行記下待查文件當時的指紋，缺的行補上、已不納管的刪掉。step 1 的依賴掃描連架構文件一起掃，那一行不是 `UNCHANGED` 就打 ✓——文件在上次檢查之後改過（在 Obsidian、step 5 或別的對話改的都一樣），或新納管、還沒檢查過；step 4、5 的手動打勾因此拿掉。checking-criteria.md 的開頭註明架構文件的檔頭是檢查紀錄、不是依賴宣告；第 6 條仍比對全部下層。在 scratchpad 模擬：重記文件自己的下層（改到它的檔頭）仍是 `UNCHANGED`，改了內文才判 `CHANGED` 並附上差異；架構文件多了 17 行檔頭，產生的 HTML 依賴圖不變。git 顯示 17 份納管文件在各自的檢查日期當天或之後都還有 commit，所以下一次執行補上檔頭、把 17 份都打 ✓ 是對的 | — | `check-wiki-doc/SKILL.md`（step 1、4、5）、`references/checking-criteria.md`（開頭、第 6 條） |
| check-wiki-doc：架構文件的說明 | **已完成（2026-10-10）**：投資系統架構第 2、3、4 節的 6 處 `check-doc` 改為 `check-wiki-doc`；〈文件狀態〉的說明補上一句：本文件的檔頭逐一列出每份納管文件，記著它上次檢查的日期與指紋，由 `check-wiki-doc` 寫入。`待檢查` 的三種情況改寫成由依賴掃描判出——新納管＝檔頭裡它那一行還沒有紀錄；檢查後又改過＝那一行的指紋與現在不符；下層改過＝它自己檔頭的某條邊不符或沒有紀錄。帶子項目的引言後只留一句（第 2 條的寫法）。檔頭那 17 行沒有先加，下次執行 check-wiki-doc 時由 step 4 補上 | — | InvLlmWiki 的 `config/投資系統架構.md` 第 2、3、4 節 |
| chinese | **已完成（2026-10-10）**：英文檔 `record` 之後，跑一次 chinese——它的 INCREMENTAL 更新依 git diff 只改那一行（line for line 的檔換那一行；SKILL.md 的檔頭引用區屬於 `(preamble)` 一段，整段重寫，pairing line 保留）——twin 的紀錄就和英文檔一致，「twin 只由 chinese 寫」也不變；check-md-deps 的 Twin 一項會提醒。為此把檔頭引用區的每一行（連結與其後的 inline code）寫進 kept-English span，`scan_md.py` 與 `check_parity.py` 也把 wiki link `[[name]]` 當成連結列出、比對；並修正 INCREMENTAL 那句還要「保留 twin 標題後綴」的舊規則 | — | `chinese/SKILL.md` 與 tw、`scripts/scan_md.py`、`scripts/check_parity.py` |
| check-stop-price（InvestForge） | **已完成（2026-10-10）**：依賴方定為 Rule Copies，由新檔 `rule-copies.md`（skill 根目錄，取代 `plan-docs-hash.json`）代表。不用 SKILL.md：它之後會由 gen-rsdc-skill 記 StopPriceChecker-RSDC 的 `cited` 紀錄，同一份文件對同一個目標只能有一行，兩種驗證會互相蓋掉對方的擔保。檔頭五行：四份 Plan Docs 寫成 `[名稱](<{wikiDir}/plan/...>)`，整份算；StopPriceChecker-RSDC 標 `cited`，本文引用 §2.4、§2.7，只算 Step 1 會讀的這兩節。Fingerprint Checker 改用共用的 `depends_on.py`（加 `--config config.yaml`），`plan_docs_hash.py` 與 `plan-docs-hash.json` 刪除；SKILL.md 的 glossary、CONFIGURATION、目錄樹、Data Read/Write Rules、Step 0（確認紀錄檔存在）與 Step 1 跟著改，tw 依 chinese 的 INCREMENTAL 更新（parity 結果與改前相同，`--verify` 通過）。舊紀錄：四份 Plan Docs 自 10-07 起整份 SHA-256 沒變，以新算法換算、沿用 10-07 的日期；StopPriceChecker-RSDC 自當時的 `fb1a78f` 起 §2.4、§2.7 有實質修改，不換算、留 `NO_RECORD`，下次執行時 Step 1 照規定重讀並核對常數。Plan Docs 的指紋不含它們自己的檔頭，check-wiki-doc 在那裡 `record` 不再被判為改過 | — | InvestForge 的 `check-stop-price/SKILL.md` 與 tw、`rule-copies.md`（新）、`scripts/plan_docs_hash.py` 與 `plan-docs-hash.json`（刪）；SkillsGestalt 的 `depends_on.py` 說明 |

## 5. 驗證

—

## 6. 知識

—

## 7. 日誌

### 2026-10-10

#### 當天摘要

- 提出
  - 提出：整理哪些 skill 會處理依賴格式，接續 Task 8。
- check-md-deps
  - 新增 check-md-deps，取代原本 check-skill 那一列，並讓它也檢查 twin 是否落後。
- 其他各列
  - chinese、check-wiki-doc 與 check-stop-price 三列完成，check-wiki-doc 後來加的兩列也完成。
  - compile-skill 與 gen-skill 兩列移到 Task 16。

#### 當天成果

- 狀態：完成——新增 check-md-deps，chinese、check-wiki-doc 與 check-stop-price 三列與 check-wiki-doc 後來加的兩列都完成；compile-skill 與 gen-skill 兩列移到 Task 16。

### 2026-10-16

#### 當天摘要

- 重排格式
  - 依 `tasks/CLAUDE.md` 的格式重排成六章，內容沒有改。

#### 當天成果

- 狀態：完成——2026-10-10 新增了 check-md-deps，取代原本 check-skill 那一列，並讓它也檢查 twin 是否落後；chinese、check-wiki-doc 與 check-stop-price 三列也已完成，check-wiki-doc 後來加的兩列也都完成（見表）。

### 2026-10-18

#### 當天摘要

- 改連結
  - 2026-10-16 那一行連到的 `tasks/CLAUDE.md` 已刪除，連結改成 inline code，字句沒有改（[[Task 62.1]]）。

#### 當天成果

- 狀態：完成——2026-10-10 新增了 check-md-deps，取代原本 check-skill 那一列，並讓它也檢查 twin 是否落後；chinese、check-wiki-doc 與 check-stop-price 三列也已完成，check-wiki-doc 後來加的兩列也都完成（見表）。

### 2026-11-02

#### 當天摘要

- 改連結
  - 連結的目標路徑從 `../.github/` 改成 `../skill-groups/`，字句沒有改（[[Task 97.7]]）。

#### 當天成果

- 狀態：完成——2026-10-10 新增了 check-md-deps，取代原本 check-skill 那一列，並讓它也檢查 twin 是否落後；chinese、check-wiki-doc 與 check-stop-price 三列也已完成，check-wiki-doc 後來加的兩列也都完成（見表）。

### 2026-11-27

#### 當天摘要

- 改格式
  - 拿掉 `3. 規劃` 的 1 個 date stamp，日期已在日誌的 day section 裡，意思沒有改（[[Task 158.4]]）。
  - 1 張表格補上 `**表 N：<name>**` 名稱行，表格的內容沒有改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——2026-10-10 新增了 check-md-deps，取代原本 check-skill 那一列，並讓它也檢查 twin 是否落後；chinese、check-wiki-doc 與 check-stop-price 三列也已完成，check-wiki-doc 後來加的兩列也都完成（見表）。
