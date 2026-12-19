# Task 223 - 修正 Task 207 試跑找到的 3 個 checker 缺陷

**Status**：
- 完成——`scan_skill.py` 修正了表 1 的三項，test 與 21 個 skill 的 facts 比對都確認只有這三項變；SKILL.md、準則、twin 與 CHANGES.md 跟著改

**Goal**：
- 表 1 的每一個缺陷都決定改不改，要改的就改 `scan_skill.py`。
  - 改完後以 `test_scan_skill.py` 的新案例與對 imp-dodo-ctl、check-skill 的試跑確認。

**Raised**：
- 2026-12-06，[[Task 207]] 第 5 項與第 6 項的試跑找到表 1，Task 207 結案時使用者決定另開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 207]] - 修正 check-skill run 261202.3 與 Task 206 找到的 6 個 checker 缺陷 | 它的試跑找到表 1；表 1 第 1 項是它第 5 項的反面。 |
| [[Task 216]] - 修正 check-skill run 261203.4 到 261203.6 找到的 3 個 checker 誤判與 2 個 criterion 空白 | 它加了粗體名稱後的 Step N 算別份文件的規則，表 1 第 1 項由此而來。 |
| [[Task 222]] - 修正 imp-dodo-ctl 在 check-skill run 261205.1 與 261205.2 的 RSDC finding | 表 1 第 2、3 項出自同兩次 run 的 imp-dodo-ctl facts。 |

## 1. 背景

表 1 是 check-skill 的 `scan_skill.py` 算錯的 3 個地方。

**表 1：Task 207 試跑找到的 checker 缺陷**

| 項 | 缺陷 | 例子 | 找到的地方 |
| --- | --- | --- | --- |
| 1 | 粗體名稱後的 Step N 一定被當成別份文件的 step，即使它指本 skill 的 step | check-skill `SKILL.md` L240「the **Run Number** Step 0 got」；L297、L421 與 compile-skill L198 也是 | [[Task 207]] 第 5 項收集的資料 |
| 2 | `undefined_names` 把句首的動詞加專有名詞當成一個名稱 | imp-dodo-ctl `SKILL.md` L211「Confirm Node and `doit` are available」列出 **Confirm Node** | run 261205.1 與 261205.2 的 facts |
| 3 | 一個 term 被較長的 term 包住時，仍算成用到短的 term | imp-dodo-ctl L221 只有 **app config keys**，**app config** 的 `used` 卻列出 L221 | run 261205.1 的 facts |

- 第 1 項目前的例子都是往回提，所以沒有漏報；若一個粗體名稱後接本 skill 後面的 step，forward reference 就會漏報。

### 白話說明

check-skill 先用 script 收集事實，再由 AI 判斷；這 3 個地方是 script 收集錯了。
第 1 個可能讓真正往後引用的 step 漏報；第 2、3 個讓 AI 看到不存在的名稱或不存在的用法。
一句話：修好 `scan_skill.py` 收集錯的 3 種事實。

## 2. 結論

- 表 1 的三項都改了 `scan_skill.py`：
  - 第 1 項：粗體名稱或 code span 後的 Step N，只有在檔裡寫過「名稱 Step N *標題*」時才算別份文件的 step；其他的往後提列為 forward reference。
  - 第 2 項：一般的行或清單項的第一個字當成指令的動詞，Confirm Node、Translate Chinese、Preserve Traditional Chinese 不再是 undefined name。
  - 第 3 項：較長的 glossary term 或檔名之內的字不算短 term 的 use；本身是檔名的 term 在路徑裡仍算。
- 21 個 skill 的 facts 中，23 個 term 的 use 只少不多；imp-app 的 **lifecycle** 變成 unused，下一次 `/check-skill imp-app` 會報出。
- Goal 說的試跑以 facts 比對代替：比對涵蓋 imp-dodo-ctl 與 check-skill，使用者選了不另跑 `/check-skill`。
- 詳細見日誌的 2026-12-13。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 每一項在所有 skill 中出現幾處，以及每種修法會多報或少報哪些。

### 收集的資料

2026-12-13 對 common 的 21 個 skill 跑 `scan_skill.py`（暫用的 run 261213.90），得到表 2。

**表 2：三項在所有 skill 中的數量**

| 項 | 出現 | 影響 |
| --- | --- | --- |
| 1 | 粗體或 code 名稱後接 Step N 共 25 處：compile-skill 的 **SKILL-Compile.md** 多半接 `Step N *標題*`，是別份文件；check-skill 的 **Run Number**、**facts.yaml**、**checker defect**，compile-skill 的 **source fingerprint**，gen-skill 的 `SKILL.md`、`README.md` 是本 skill 的 step | 本 skill 的那幾處都是往前提，現在沒有漏報 |
| 2 | 每次出現都在句首的 undefined name 有 5 個 | 3 個是動詞加專有名詞（Confirm Node、Translate Chinese、Preserve Traditional Chinese）；Citation Check（粗體）與 Amazon Web Services（冒號後）是真的名稱 |
| 3 | 15 個 term 共 117 個假的 use，例如 imp-app 的 lifecycle 37 個中有 35 個在 lifecycle record 或 lifecycle.py 裡，asd-ste 的 draft 有 18 個在 draft.py 裡 | 沒有一個 term 因此從 unused 變成 used，但 use 的清單不對 |

- 第 1 項的判斷：本 skill 的那幾處，Step N 後面接動詞（got、wrote、recorded、printed、copies）；別份文件的那幾處，同一個名稱在 skill 裡至少一次接 `Step N *標題*`。
  只看後面是不是動詞不夠：compile-skill 的「**SKILL-Compile.md** Step 1 gives:」也接動詞。

### 要問使用者的問題

- ✅ 每一項改不改、怎麼改；要不要改 criterion 與 twin；要不要再跑 check-skill。

### 使用者的回答

- 2026-12-13 的 7 題，都選建議：
  - 第 1 項：一個名稱只要在同一個 skill 裡寫過「名稱 Step N *標題*」，就是別份文件；其他名稱後的 Step N 算本 skill 的，往後提會報出。
  - 第 2 項：名稱在一行或一個清單項的開頭、沒有粗體時，第一個字當成指令的動詞拿掉。
  - 第 3 項：一處已經是較長的 glossary term 或一個檔名（如 `draft.py`）的一部分時，不算短 term 的 use。
  - 文件：check-skill 的 SKILL.md Step 2、checking-criteria.md 說到這些行為的句子與 `scan_skill.py` 的說明一起改，twin 用 chinese。
  - 驗證：`test_scan_skill.py` 加案例，舊版 FAIL、新版 PASS；對 common 的所有 skill 比對改前改後的 facts，只有這三項變；不另跑 `/check-skill`。
  - 每步 commit，中途不再問。
  - CHANGES.md 記一則。

## 4. 要做的

- ✅ Step 1 - `scan_skill.py` 改三項；`test_scan_skill.py` 加案例，舊版 FAIL、新版 PASS。
- ✅ Step 2 - check-skill 的 SKILL.md Step 2、checking-criteria.md 與 `scan_skill.py` 的說明跟著改；twin 用 chinese；CHANGES.md 加一則；跑 check-skill 的 README 列的檢查。
- ✅ Step 3 - 對 common 的所有 skill 比對改前改後的 facts，確認只有這三項變；寫結論與知識，結案。

## 5. 驗證

- `test_scan_skill.py` 的新案例在舊的 `scan_skill.py` FAIL，在新的 PASS；`check_tasks.py` 通過。
- 對 common 的所有 skill，改前改後的 facts 只差在這三項。

## 6. 知識

### 適合寫成新 topic

#### 以改前改後的 facts 驗證 scanner 的規則

- 定義：
  - 改 scanner 的一條比對規則之前，先對所有 skill 掃一次存下 facts；改完再掃一次，逐項比對。
  - 每一個變動都應該是這次要改的，而且方向對：要去掉的誤報只少不多。
- 為什麼：
  - test 只驗證寫好的例子；比對會找出沒想到的例子。
- 例子：
  - Task 223 第一版連 **save_step.py** 這種檔名 term 也跳過檔名裡的字，路徑 `scripts/save_step.py` 裡的 use 跟著少了；test 都通過，比對才發現，改成本身是檔名的 term 不跳過。
- 來源：
  - [[Task 223]] 日誌的 2026-12-13。

### 適合併進現有 topic

—

### 不算知識

- 三項都是 `scan_skill.py` 的比對規則，寫在它的程式、SKILL.md 與 checking-criteria.md 裡，不另寫 topic。

## 7. 日誌

### 2026-12-06

#### 當天摘要

- 開 task
  - [[Task 207]] 結案時，它試跑找到的 3 個 checker 缺陷另開本 task。

#### 當天成果

- 狀態：尚未開始——3 個缺陷記在「1. 背景」，還沒有收集資料。
- 開了本 task，記下表 1。

### 2026-12-13

#### 當天摘要

- 收集資料與提問
  - 對 common 的 21 個 skill 跑 `scan_skill.py`，數出三項各有幾處，寫成表 2；問了兩輪 7 題，都選建議。
- Step 1：改 `scan_skill.py`
  - 第 1 項看檔裡有沒有「名稱 Step N *標題*」；第 2 項拿掉行首的動詞；第 3 項跳過較長 term 與檔名裡的字，本身是檔名的 term 除外。
  - `test_scan_skill.py` 加了 6 個案例、改了 1 個：新行為的 4 個在舊版 FAIL，73 個在新版 PASS。
  - 21 個 skill 的 facts 比對（run 261213.90 與 261213.91）：23 個 term 的 use 只少不多，3 個 undefined name 消失，imp-app 的 **lifecycle** 變成 unused。
- Step 2：改文件
  - SKILL.md Step 2 與 checking-criteria.md 的 1.7、§4、4.7 跟著改；twin 用 chinese run 261213.6 與 261213.7，0 failure；CHANGES.md 加一則。
- Step 3：結案
  - 寫結論與知識；facts 比對在 Step 1 已做完。

#### 當天成果

- 狀態：完成——`scan_skill.py` 修正了表 1 的三項，test 與 21 個 skill 的 facts 比對都確認只有這三項變；SKILL.md、準則、twin 與 CHANGES.md 跟著改
- commit：b4f8fdd7（規劃）、0f2bd120（Step 1）、9da61afa（Step 2）。
