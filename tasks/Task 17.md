# Task 17 - 讓 gen-rsdc-app 與 imp-app 跟上對齊後的 App template

**Status**：
- 完成——2026-10-11 三項都做完（見下方「做了什麼」）。

**Goal**：
- 讓 gen-rsdc-app、imp-app 與 gen-imp-app 跟上 [[Task 12]] 對齊後的 App template。
  - gen-rsdc-app 寫 design pair 的規則加上 Optional 節的例外。
  - 「每個 component 一列 acceptance」改成 4.5 以主張為列的 Verification Obligations，imp-app 的 update 與 test 依新的表找 component。
  - gen-rsdc-app 寫完 design pair 之後執行 RSDC Checker，只屬 skill system 的檢查不誤報。

**Raised**：
- 2026-10-10，從 [[Task 12]] 拆出：App template 對齊之後，用到它的 skill 還沒跟上。

**Depends on**：
- [[Task 12]]

**Related**：

- —

## 1. 背景

[App template](../skill-groups/common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md)在 Task 12 改了三件 skill 會碰到的事：

- **可省略的節**：2.6 Derivation Rules 與 4.4 Platform Traps 標為 Optional，template 開頭寫明 app 沒有可寫的內容就省略，之後各節依序遞補。
  [gen-rsdc-app](../skill-groups/common/skills/gen-rsdc-app/SKILL.md) 寫 design pair 的規則卻是「template 有的節都寫，沒有的都不寫」，沒有提到 Optional。
- **4.5 Verification Obligations 改成以主張為列**：表頭是 `| Claim | Rule | Proven by | Performed by |`，3.1 的每個 component 至少出現在一列，尚未證明的主張標 *not verified*。
  gen-rsdc-app（EN、tw 各 6 處）與 imp-app（各 10 處）仍以「每個 component 一列 acceptance」描述它：glossary 的 **acceptance**、寫 design pair 時「每個 component 一列」、交回與記錄的 Components 表的 Acceptance 欄，以及 imp-app 的 update（Step 3）補改 acceptance 列、test（Step 4）從 acceptance 列讀出 Component。
  gen-imp-app 的 glossary 也有 **acceptance**。
- **RSDC Checker 讀得了 App template**（Task 12 的丙）：以 App template 為形狀（`--template`、`--tw-template` 指向 gen-rsdc-app 的 template）檢查 template 本身，12 項通過；2 項失敗只是 Twin 連結的 placeholder，和 Skill-System template 的自我檢查相同。
  但 gen-rsdc-app 與 imp-app 都不執行它，app 的 RSDC 仍然沒有機械檢查。

其他關係：

**相關**：gen-rsdc-app 是 [[Task 14]] 建立的。
Task 14 的第 2 期（在新位置做 template 對齊）已由 Task 12 做完；它的「要決定的」第 5 點也提到 Checker 的支援放在 gen-rsdc-app。

## 2. 結論

- 三項都做完。
- gen-rsdc-app（EN 與 twin）寫 design pair 時，標 Optional 而 app 沒有內容的那一節省略，之後各節依序遞補編號。
- acceptance 改名為 **verification obligation**：gen-rsdc-app、imp-app（EN 與 twin）與 gen-imp-app 的 glossary 與 step 都改了；Components 表的 Acceptance 欄改為 Obligations 欄，YAML 的 `acceptanceRows` 改為 `verificationObligations`。
- gen-rsdc-app 的 Step 1 寫完並記錄之後，先對英文檔、再對這一對執行 RSDC Checker，有 FAIL 就改到通過。
- `check_rsdc.py`：template 有 Directory Structure 或 Presentation Form 時不再禁止這兩節；沒有 CLI 節時改用 3.1 的 component 檢查。
- design pair 檔頭連到 template 並 `record`，已由 [[Task 10]] 第 2 點做完，這個 task 不必再做。
- 驗證通過：合成樣本修改前 2 項 FAIL、修改後全部通過；反向測試抓得到沒有執行者的 stage 與 4.5 沒提到的 component；既有 7 份 RSDC 的 Checker 輸出不變；兩份 twin parity 0 失敗，`diff_md.py --verify` 通過。
- 來源：Status、「收集的資料」的「做了什麼」與 Task 10 第 2 點那段、「要做的」與「驗證」；commit 是以 `task 17:` 開頭的 1 個，`507db2e`（只在本地的 tag `archive/master`）。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

**[[Task 10]] 第 2 點已做的**：gen-rsdc-app 的 Step 1（EN 與 tw）已規定在 design pair 的檔頭連到 `> [[RSDC-App-tmp]]`，並以 `depends_on.py record … --config config.yaml` 記下，這一項不必再做。
`check_rsdc.py` 也已改成從檔頭讀出 template：第 3 點執行 RSDC Checker 時，連到 template 的 app RSDC 不必再指定 `--template`；而檢查英文 RSDC 時，沒有連到 template 會判 FAIL。

**做了什麼**：

1. gen-rsdc-app（EN 與 tw）寫 design pair 的規則加上例外：標 Optional 而 app 沒有內容的那一節省略，之後各節依序遞補編號。
2. 「acceptance」改名為 **verification obligation**：4.5 Verification Obligations 的一列，每個 component 至少出現在一列，尚未證明的標 *not verified*。
   - gen-rsdc-app、imp-app（EN 與 tw）與 gen-imp-app 的 glossary 與 step 都改了；Components 表的 Acceptance 欄改為 Obligations 欄，YAML 的 `acceptanceRows` 改為 `verificationObligations`。
   - imp-app 的 update 補或改提到所改 component 的列；test 由 Proven by 或 Performed by 提到該 test 的那一列找出 component。
     gen-imp-app 的 Step 3 第 4 部分也改成以主張為列。
3. gen-rsdc-app 的 Step 1 寫完並記錄之後執行 RSDC Checker（先英文檔、再這一對），有 FAIL 就改到通過，交回的內容附上結果；Dataflow 與 Steps at a Glance 一起改。
   - `check_rsdc.py`：template 有 Directory Structure 或 Presentation Form 時不再禁止這兩節；沒有 CLI 節時，「每個 stage 有 component 執行」與「4.5 提到每個 component」改用 3.1 的 component 檢查。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

**要做的**：

- ✅ Step 1 - gen-rsdc-app 寫 design pair 的規則加上 Optional 的例外（EN 與 tw）。
- ✅ Step 2 - 「acceptance」改成 4.5 的主張列：gen-rsdc-app、imp-app、gen-imp-app 的 glossary 與 step，以及交回、記錄 components 的表格欄位；imp-app 的 update 與 test 改成依新的表找 component 與要補的列。
- ✅ Step 3 - gen-rsdc-app 寫完 design pair 之後執行 RSDC Checker。
  先拿一份照新 template 填好的 app RSDC 試跑，確認只屬 skill system 的檢查不會誤報。

**牽涉的檔案**：gen-rsdc-app、imp-app 的 `SKILL.md` 與 tw；gen-imp-app 的 `SKILL.md`；若有只屬 skill system 的檢查要跳過，還有 `check_rsdc.py`。

## 5. 驗證

**驗證**：App template 與 tw 機械填成的合成樣本（另一份省略 4.4、之後遞補），修改前 Checker 判 2 項 FAIL（就是那兩節），修改後英文檔與 pair 全部通過；反向測試抓得到沒有執行者的 stage（FAIL）與 4.5 沒提到的 component（WARN）。
既有 7 份 RSDC 的 Checker 輸出與修改前逐字相同。
兩份 twin 依 chinese 的 INCREMENTAL 更新，parity 0 失敗，`diff_md.py --verify` 通過。

## 6. 知識

—

## 7. 日誌

### 2026-10-10

#### 當天摘要

- 提出
  - 提出：從 Task 12 拆出，App 範本對齊之後，用到它的 skill 還沒跟上。

#### 當天成果

- 狀態：尚未開始——提出，三項都還沒做。

### 2026-10-11

#### 當天摘要

- 三項
  - 三項都做完：gen-rsdc-app 與 imp-app 跟上對齊後的 App 範本，並執行 RSDC Checker。
- template 連結
  - gen-rsdc-app 的 Step 1 規定連到 `RSDC-App-tmp`，`check_rsdc.py` 改成從檔頭讀出範本。

#### 當天成果

- 狀態：完成——三項都做完，gen-rsdc-app 與 imp-app 跟上對齊後的 App template，並執行 RSDC Checker。

### 2026-10-16

#### 當天摘要

- 重排格式
  - 依 `tasks/CLAUDE.md` 的格式重排成六章，內容沒有改。

#### 當天成果

- 狀態：完成——2026-10-11 三項都做完（見下方「做了什麼」）。

### 2026-10-18

#### 當天摘要

- 改連結
  - 2026-10-16 那一行連到的 `tasks/CLAUDE.md` 已刪除，連結改成 inline code，字句沒有改（[[Task 62.1]]）。

#### 當天成果

- 狀態：完成——2026-10-11 三項都做完（見下方「做了什麼」）。

### 2026-11-02

#### 當天摘要

- 改連結
  - 連結的目標路徑從 `../.github/` 改成 `../skill-groups/`，字句沒有改（[[Task 97.7]]）。

#### 當天成果

- 狀態：完成——2026-10-11 三項都做完（見下方「做了什麼」）。

### 2026-11-27

#### 當天摘要

- 改格式
  - 拿掉 `3. 規劃` 的 2 個 date stamp，日期已在日誌的 day section 裡，意思沒有改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——2026-10-11 三項都做完（見下方「做了什麼」）。
