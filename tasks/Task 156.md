# Task 156 - check-skill 比對 MUST FOLLOW 與 Workflow 開頭跟 step 的動作

**Status**：
- 尚未開始——已記下 imp-app 的三個例子，還沒收集資料、問使用者新判準放在哪裡

**Goal**：
- check-skill 有一條判準，比對 `# MUST FOLLOW` 與 `# Workflow` 開頭對整個 run 的承諾，跟各 step 實際的動作：
  - 一句說「哪些 command 做或不做某件事」，就看對應的 step 有沒有照做。
  - scanner 需要時提供 fact，讓判準不必只靠讀全文。
- 用新判準跑 `/check-skill imp-app`，它報出 adopted app dir 那一處，並照使用者的選擇修好。

**Raised**：
- 2026-11-20，[[Task 153]] 的 check-skill run 261119.22 與 261120.6 都把 MUST FOLLOW 與 step 的不一致記成 checker defect，因為沒有判準比對它們；使用者決定另開 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 153]] - imp-app 的 MUST FOLLOW 與 step 不一致的兩處 | 它修的兩處是這種不一致的例子，它的 Step 7 開了本 task |
| [[Task 145]] - 修正 check-skill run 261118.20 找到的 7 個 checker 缺陷 | 也替 check-skill 加過判準與 scanner fact，例如 1.19 |
| [[Task 165]] - wikiDir 拆成 reportDir 與 llmWikiDir，每個 workspace 都是 vault | 它改 check-skill 的連結與 Skills Dashboard 的位置；兩邊改同一個 SKILL pair 時錯開。 |

## 1. 背景

- check-skill 的 [checking-criteria.md](../skill-groups/common/skills/check-skill/references/checking-criteria.md) 沒有一條判準比對 `# MUST FOLLOW` 或 `# Workflow` 開頭的承諾與 step 的動作，所以這種不一致只能記成 checker defect。
- imp-app 的三個例子：
  - Step 1 的 Prove 與 Step 2 的頁面掃描啟動 app，卻沒說停掉它，而 MUST FOLLOW 說 vibe、reverse、update 與 doc 不留伺服器在跑；[[Task 153]] 的 `1192eec` 已修。
  - MUST FOLLOW 說「Every command appends to the lifecycle record」，但 test 與 start 不寫；[[Task 153]] 的 `1192eec` 改了說法。
  - 還沒修：MUST FOLLOW（SKILL.md:229、247）與 Workflow 開頭（SKILL.md:377）說 test 與 start 不寫 app dir，但 Step 0（SKILL.md:448）對 **adopted** app dir 不分 command 都寫 lifecycle record 與一筆 `adopted`，而 test 與 start 可以對它執行（SKILL.md:459）。
- 行號是 commit `029004cb` 時 imp-app 的 SKILL.md；check-skill run 261120.6 的 `checker_defects` 也記著第三個例子。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ checking-criteria.md 的 check 1、check 3 現有判準，哪一條最接近這種比對。
- ⬜ 其他 skill 的 MUST FOLLOW 與 Workflow 開頭有多少「哪些 command 或 step 做或不做」的句子，試算新判準會報出多少。
- ⬜ `scan_skill.py` 能不能列出這種句子與它們說到的 command 或 step。
- ⬜ check-skill 的 README.md 的 When the Skill Is Changed 與它列的檢查。

### 收集的資料

—

### 要問使用者的問題

- ⬜ 新判準放在 check 1、check 3，還是另一個 check？
- ⬜ 不一致是 issue 還是 recommendation？
- ⬜ 要不要加 scanner fact？
- ⬜ adopted app dir 那一處的修法由跑出來的 entry 決定，還是先定好？
- ⬜ 要不要記進 CHANGES.md？

### 使用者的回答

- 新判準比對 `# MUST FOLLOW` 與 `# Workflow` 開頭，不比 glossary：glossary 重述規則已由準則 4.4 管。
- 背景放 [[Task 153]] 的兩處與 adopted app dir 這一處。
- adopted app dir 那一處，等新判準做好、用它跑 `/check-skill imp-app` 報出來之後，再照使用者的選擇修。
- 放在哪個 check，等收集資料之後再問。

## 4. 要做的

- ⬜ Step 1 - 照「規劃」收集資料、問完問題之後再寫清楚。
- ⬜ Step 2 - 用新判準跑 `/check-skill imp-app`，照使用者選的 entry 修好 adopted app dir 那一處。

## 5. 驗證

- 把 imp-app 還原到 `1192eec` 之前的副本，新判準報出 [[Task 153]] 修過的兩處。
- 新判準報出 adopted app dir 那一處；修好後重跑，不再報出。
- check-skill 的 README 列的檢查都通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-20

#### 當天摘要

- 建立 task
  - 從 [[Task 153]] 的 Step 7 開出：兩輪提問定下比對 MUST FOLLOW 與 Workflow 開頭、三個例子、adopted app dir 由本 task 修、放在表 2.1、狀態尚未開始；放在哪個 check 留到規劃。

#### 當天成果

- 狀態：尚未開始——已記下 imp-app 的三個例子，還沒收集資料、問使用者新判準放在哪裡
- 開了本 task，記下 imp-app 的三個例子。

### 2026-11-27

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 收到 [[Task 174]] 分派的一點

- check-skill run 261127.3 沒有準則比對 step file 存的 key 與 MUST FOLLOW 的「step file 寫出它存的檔」：imp-app Step 2 存了 `reverse-{K}-{what}.yaml` 與 `reverse-{K}-server.log`，`step_2.yaml` 的 key 卻沒寫出它們；這個例子已由 [[Task 173]] Step 8 修好，缺的準則是本 task 的主題，[[Task 174]] 把它交給本 task。
