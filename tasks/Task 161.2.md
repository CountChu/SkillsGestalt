# Task 161.2 - RSDC-Standard 加上「RSDC 用 STE 寫」，check-rsdc 檢查它

**Status**：
- 完成——RSDC Standard 升為 261121，規定英文的 RSDC 以 STE 寫；check_rsdc.py 執行 check_ste.py，目前只報 WARN，check-rsdc 多了第 8 項 check

**Goal**：
- [RSDC-Standard.md](../skill-groups/common/references/RSDC-Standard.md) 加一條：填好的 RSDC 用 STE 寫；它本身已是 STE，改完以 `check_ste.py` 檢查，中文版跟著改。
- check-rsdc 與 `check_rsdc.py` 呼叫 `check_ste.py` 檢查 RSDC，STE 的 FAIL 寫進報告。
- 記錄 RSDC-Standard.md 的檔重記；CHANGES.md 告訴 Forge 它們的 RSDC 也要改成 STE。

**Raised**：
- 2026-11-21，[[Task 161]] 的評估之後，使用者選了做法 A：全部改成 STE，並在 RSDC-Standard.md 加一條：填好的 RSDC 用 STE 寫。

**Depends on**：
- [[Task 161.1]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 32]] - 人工審核 STE 草稿，通過後由 asd-ste 取代原檔 | 以 asd-ste 產生草稿、審核、取代原檔的做法。 |

## 1. 背景

- RSDC-Standard.md 是 STE 檔，但沒有規定填好的 RSDC 用 STE。
- 沒有這條規則，新寫或修改的 RSDC 會慢慢退回一般英文，check-rsdc 也沒有依據檢查（[[Task 161]] 的表 5）。
- InvestForge 有至少 9 份 RSDC；它們由 InvestForge 照 CHANGES.md 自己改。

## 2. 結論

- RSDC-Standard.md 升為 261121：Core Writing Principle 多一條「Write the RSDC in STE」，Changes in This Version 多一節 261121；檔仍是 STE，`check_ste.py --ste` 是 PASS，WARN 與改之前相同。
  中文版跟著改。
- `check_rsdc.py --rsdc` 執行 `check_ste.py --ste`，帶出 verdict、每個 `[FAIL]` 行與字的警告數；給 `--work-dir` 時，完整輸出寫進 `ste/<RSDC name>.txt`。
  RSDC 不是 STE 時是 `[WARN]`；`STE_FAILS` 改成 `True` 就變 `[FAIL]`，由 [[Task 161.5]] 做。
- 4 份 RSDC 的其他輸出和改之前一樣，只多了 STE 那一項，見表 1。
- check-rsdc 多了第 8 項 check「STE」：SKILL.md 的 glossary、Step 2 的 checker 說明與 Step 3 的表，README 的 Step Purposes、Files Each Step Uses 與 When the Skill Is Changed，以及四份檔的中文版；`make_review.py` 與 `review_server.js` 接受 8 項。
- 兩份 template 與中文版記錄標準的版本 261121 與指紋，`check_rsdc.py --standard` 是 PASS。
- 重記：check-rsdc 的 README 與中文版；gen-rsdc-app、gen-rsdc-skill、imp-app 與 imp-home 的 README 與中文版重記 `check_rsdc.py`。
- 留下 CHANGED 的檔：4 份 RSDC 與中文版（對標準與 template，等 [[Task 161.5]] 改成 STE），imp-app 的 README 與中文版、gen-imp-app 的 README（對標準，等 [[Task 161.4]]）。
- CHANGES.md 在 2026-11-21 加一筆。

**表 1：4 份 RSDC 的 STE 檢查**

| RSDC | check_rsdc.py 的 verdict | STE 一項 |
| --- | --- | --- |
| Home-RSDC.md | PASS | WARN，2,215 個字的警告 |
| ReviewPage-RSDC.md | PASS | WARN |
| SkillCompiler-RSDC.md | PASS | WARN |
| MermaidView-RSDC.md | FAIL（改之前就是 FAIL） | WARN |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ RSDC-Standard.md 哪一節放這條規則。
- ✅ `check_rsdc.py` 怎麼呼叫 `check_ste.py`，以及結果算 FAIL 或 WARN。

### 收集的資料

- RSDC-Standard.md 的 Versioning：改一條規則就升版本，並在 Changes in This Version 加一節。
- `check_rsdc.py --standard` 檢查 template 記錄的標準版本與指紋；標準一升版，兩份 template 要重記，否則 gen-rsdc-skill 的第一步會 FAIL。
- 每份 RSDC 與中文版都記錄 RSDC-Standard.md 的指紋，標準一改就是 CHANGED。
- `check_ste.py --ste` 要求 STE 檔的 header quote 有 `[[ASD-STE100_ISSUE9.pdf]]` 與 `[[ste-custom]]`，header note 有 `Technical words:` 行；現在的 RSDC 都沒有，所以都會 FAIL。
- `check_rsdc.py` 也由 gen-rsdc-app、gen-rsdc-skill 與 imp-app 執行；STE 的結果若是 FAIL，在 161.4 與 161.5 完成之前，它們與 InvestForge 都會 FAIL。
- check-rsdc 有 7 項 check；它的 README 說，新的規則可以是新的 check，或 Step 3 的表的一行。
- `make_review.py` 只接受 7 項 check，`review_server.js` 的 entry key 只接受 check 1 到 7。

### 要問使用者的問題

- ✅ STE 的檢查在 check-rsdc 是 FAIL 或 WARN；在 161.5 改完之前，現有的 RSDC 會被報出。
- ✅ check-rsdc 怎麼加這項檢查。
- ✅ 規則要不要也要求 RSDC 有 STE 的 header。
- ✅ `check_rsdc.py` 帶出 `check_ste.py` 的哪些結果。
- ✅ 中文版的 RSDC 怎麼辦。
- ✅ CHANGES.md 要告訴 Forge 什麼。

### 使用者的回答

- 做法：[[Task 161]] 選了表 5 的做法 A：全部改成 STE，並在 RSDC-Standard.md 加一條：填好的 RSDC 用 STE 寫。
- 改成 STE 的方法：用 asd-ste skill 產生草稿，使用者在審核頁審核，再取代原檔，和 [[Task 32]] 一樣。
- 中文版：改完英文，同一次以 chinese skill 改中文版。
- 規則放在 Core Writing Principle 的清單，版本升為 261121。
- STE 沒過時先報 WARN，[[Task 161.5]] 做完之後改成 FAIL。
- check-rsdc 新增第 8 項 check「STE」，讀 checker output 的 STE 結果。
- 規則也要求 RSDC 有 STE 的 header，和其他 STE 檔一樣。
- `check_rsdc.py` 帶出 `check_ste.py` 的 verdict 與每個 `[FAIL]` 行，字的 WARN 只給個數；完整輸出另存在 Working Dir。
- 規則只管英文的 RSDC；中文版照英文翻譯，不跑 STE。
- CHANGES.md 告訴 Forge：標準升版、RSDC 要改成 STE、現在只報 WARN 之後會改成 FAIL、記錄標準的檔要重記。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完問題。
- ✅ Step 2 - RSDC-Standard.md 與中文版：Core Writing Principle 加「Write the RSDC in STE」，版本升為 261121，Changes 加一節；Technical words 加 header note、header quote 與 technical word；`check_ste.py --ste` 的結果和改之前相同。
- ✅ Step 3 - `check_rsdc.py`：新增 `check_ste()`，在 `--rsdc` 時執行；`STE_FAILS` 決定 WARN 或 FAIL；說明文字跟著改。
- ✅ Step 4 - check-rsdc：SKILL.md、README 與中文版寫第 8 項 check；`make_review.py` 與 `review_server.js` 接受 8 項。
- ✅ Step 5 - 兩份 template 與中文版記錄版本 261121 與標準的指紋；重記 check-rsdc 的 README，以及 gen-rsdc-app、gen-rsdc-skill、imp-app、imp-home 的 README 記錄的 `check_rsdc.py`。
- ✅ Step 6 - CHANGES.md 加一筆；[[Task 161.3]]、[[Task 161.4]] 與 [[Task 161.5]] 寫下本 task 留給它們的工作。

## 5. 驗證

- RSDC-Standard.md 的 `check_ste.py --ste` 是 PASS，中文版的 `check_parity.py` 與 `diff_md.py --verify` 都是 0 failure。
  結果：通過；WARN 與改之前相同。
- 以 check-rsdc 檢查一份 RSDC，報告有 STE 的結果。
  結果：以 `check_rsdc.py --rsdc` 檢查 4 份 RSDC，都有 STE 那一項，其他輸出和改之前一字不差；`--work-dir` 下寫出 `ste/Home-RSDC.txt`。
- 兩份 template 的 `check_rsdc.py --standard` 是 PASS；check-rsdc 四份檔的 `check_parity.py` 與 `diff_md.py --verify` 都是 0 failure，README 的 STE 結果和改之前相同，改過的檔照 `reformat_md.py --mode clean` 不必再改。
  結果：通過。

## 6. 知識

—

## 7. 日誌

### 2026-11-21

#### 當天摘要

- 提出
  - [[Task 161]] 選了做法 A，拆成 5 個 sub task，本檔是其中之一。
- 收集資料與問使用者
  - 查了 Versioning、`check_rsdc.py --standard`、記錄標準的檔，以及 check-rsdc 的 7 項 check。
  - 分兩輪問了 7 個問題。
- 實作
  - RSDC-Standard.md 升為 261121，加「Write the RSDC in STE」；改寫成 STE 之後，`check_ste.py --ste` 回到 PASS。
  - `check_rsdc.py` 新增 `check_ste()`，目前只報 WARN。
  - check-rsdc 多了第 8 項 check；兩份 template 記錄新版本；重記記錄 `check_rsdc.py` 的 README。
  - CHANGES.md 加一筆，161.3、161.4、161.5 寫下留給它們的工作。

#### 當天成果

- 狀態：完成——RSDC Standard 升為 261121，規定英文的 RSDC 以 STE 寫；check_rsdc.py 執行 check_ste.py，目前只報 WARN，check-rsdc 多了第 8 項 check
- 改了 RSDC-Standard.md、`check_rsdc.py`、check-rsdc 的四份檔與兩支 script、兩份 template，結果見「結論」與表 1。
- 這天的 commit 只在本機的 repository。
