# Task 223 - 修正 Task 207 試跑找到的 3 個 checker 缺陷

**Status**：
- 尚未開始——3 個缺陷記在「1. 背景」，還沒有收集資料。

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

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ 每一項在所有 skill 中出現幾處，以及每種修法會多報或少報哪些。

### 收集的資料

—

### 要問使用者的問題

- ⬜ 每一項改不改、怎麼改；要不要改 criterion 與 twin；要不要再跑 check-skill。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 收集資料、問完問題之後再寫清楚。

## 5. 驗證

- `test_scan_skill.py` 的新案例在舊的 `scan_skill.py` FAIL，在新的 PASS；`check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-06

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 開 task

- [[Task 207]] 結案時，它試跑找到的 3 個 checker 缺陷另開本 task。
