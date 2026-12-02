# Task 197 - 放回 reduce-md 誤刪的 imp-app Step 1 內容

**Status**：
- 完成——Step 1 放回 7 處被誤刪的內容，含 Change 與 Test，twin 經 chinese run 261201.9，run_skill_checks.py 0 個 FAIL

**Goal**：
- 決定 imp-app `SKILL.md` Step 1 在快照 `0e746427` 被刪的每一處是不是有意的，把不是有意的放回。
  - twin 經 chinese skill 改，跑 `run_skill_checks.py imp-app`。

**Raised**：
- 2026-12-01，Task 177 的 Step 2 跑 imp-app vibe，發現 Step 1 的子項從 1 跳到 4

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 177]] - AppDock：把 imp-home 的 seed 做成所有 Forge 共用的 home app | 它的 Step 2 跑 imp-app run 261201.1 的 vibe 時發現 Step 1 少了 Change 與 Test；本 task 不改它。 |
| [[Task 182]] - reduce-md skill：逐行標記 md 能不能刪，先用在 imp-app 的 SKILL.md | 刪除來自它的 reduce-md run 261130.2；本 task 找到的 reduce-md 缺陷記在「知識」一章。 |
| [[Task 184]] - 修正 Task 181 的試跑與 check-skill 找到的既有問題 | 也修 imp-app 的既有問題，但它的範圍是它的表 1，所以本事另開 task。 |

## 1. 背景

- 快照 `0e746427`（2026-11-30）帶進 reduce-md run 261130.2 的結果：imp-app 的 `SKILL.md` 從 966 行減到 674 行。
- [[Task 177]] 的 Step 2 照 Step 1 做 vibe 時，看到子項只剩 Locate、Prove、Record，編號是 1、4、5，但仍做了 Change 與 Test。
- 快照來自 countdell，所以不知道每一處刪除是否有意，由使用者決定。

### 白話說明

reduce-md 是一個幫忙刪掉 Markdown 裡重複句子的工具：它標出「別處已說過」的行，使用者勾選後刪掉。
這次它在 imp-app 的說明書刪掉了「改程式」與「寫測試」兩個子 step，理由是別處有說；但「別處」那一行也被勾掉了，於是這條規則整個不見。
另外，勾了一個項目的第一行，它下面標成「要留」的子項也一起被刪。
這個 task 把該留的放回，並記下工具的缺陷。
一句話：把 reduce-md 從 imp-app Step 1 誤刪的內容放回去。

## 2. 結論

- 表 1 列出 Step 1 的 8 處刪除；依使用者的回答放回 7 處，皆照 `0e746427` 之前的原文，twin 用當時的譯文。

**表 1：Step 1 每一處刪除的決定**

| 刪除的內容 | reduce-md 的標記 | 為什麼不是有意的 | 決定 |
| --- | --- | --- | --- |
| 2. **Change.** 與它的一行 | cut-restated，來源 L66 | 標記寫「刪時要重編號」卻沒重編 | 放回 |
| 3. **Test.** 與它的一行 | cut-restated，來源 L228 | 來源 L227 被勾刪，L228–229 跟著走，規則已不在檔中 | 放回 |
| Locate 下「server 與 python kernel 的邊界」那句 | cut-restated，來源 L206 | 來源還在 MUST FOLLOW | 不放回 |
| Prove 下的存 probe 檔與停 server | cut-restated，來源 L293 與 L243 | 存檔的動作只在這裡；L243 也被勾刪 | 放回 |
| Write the app to the fixed shape 與 adopted 那行 | adopted 行標 keep-rule，沒勾 | 跟著被勾的父項一起刪 | 放回 |
| Append the round to the prompt log 與它的 entry 內容 | 父項 cut-restated，子項 keep-rule | 子項沒勾卻跟父項一起刪 | 放回第一句與子項；「reverse 之前 docs 唯一的部分」那行不放回 |
| Append to the lifecycle record 與它的範例 | cut-restated，來源 L253；範例 keep-example | 來源 L253–254 也被勾刪 | 放回 |
| Say what comes next 與兩行 | 父項 cut-restated，子項 keep-rule | 子項沒勾卻跟父項一起刪 | 放回 |

- 沒放回的：開頭的「Runs for the vibe command only」、`agreed` 那行、後面一輪先讀 prompt log 那行、`unit-tests-{K}.json` 那行、Append to the round list 三行；這些的來源還在，或使用者沒選。
- MUST FOLLOW 的 L227–229、L243–245、L253–254 三條規則也在同一次被刪；使用者決定本 task 只修 Step 1，這三條與 reduce-md 的缺陷留給 follow-up，見「知識」一章的「不算知識」。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ `git show 0e746427` 刪掉的 Step 1 內容，與 twin 的對應行。
- ✅ reduce-md run 261130.2 的 `marks-*.json` 與 `review-status.json`：每一行的標記、來源與是否被勾。
- ✅ 每一處的來源行在目前的 `SKILL.md` 還在不在。

### 收集的資料

- 見「結論」一章的表 1。

### 要問使用者的問題

- ✅ Change 與 Test 怎麼處理。
- ✅ Locate 下那句要不要放回。
- ✅ Step 1 的其他損失要放回哪些。
- ✅ 日誌記在哪個 task。
- ✅ MUST FOLLOW 的三條規則這次要不要也放回。
- ✅ prompt log 那一項的兩個理由句怎麼處理。
- ✅ reduce-md 的缺陷怎麼處理。
- ✅ adopted 那行要不要放回。

### 使用者的回答

- Change 與 Test：兩項都照原文放回。
- Locate 下那句：不放回。
- 其他損失：lifecycle record 的 append、prompt log entry 的內容、probe 存檔與停 server、Say what comes next，全部放回。
- 日誌：用 `new_task.py` 開新 task。
- MUST FOLLOW：這次只修 Step 1。
- prompt log 的理由句：第一句原文放回，第二行不放。
- reduce-md 的缺陷：記在新 task，並提議 follow-up session。
- adopted 那行：放回，連父項一起。

## 4. 要做的

- ✅ Step 1 - 在 `skill-groups/common/skills/imp-app/SKILL.md` 的 Step 1 照原文放回表 1 中決定放回的內容；twin 經 chinese run 261201.9 改；跑 `check_parity.py`、`diff_md.py --verify` 與 `run_skill_checks.py imp-app`；用 `commit_own.py --file` commit。

## 5. 驗證

- Step 1 的子項是 1 到 5，沒有跳號。
  ——結果：Locate 是 1，Record 是 5，中間是 Change、Test、Prove。
- `check_parity.py` 與 `diff_md.py --verify` 0 個 failure。
  ——結果：0 個 failure；4 個 WARN 與改動前相同，都是一般用字。
- `run_skill_checks.py imp-app` 沒有 FAIL。
  ——結果：0 failure、3 warning：twin 的 4 個 WARN、README.md 的 5 個既有相依、change-tree 的 WARN 在 commit message 以 `No change:` 說明。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- reduce-md 的三個缺陷，[[Task 182]] 已完成，要另一個 task 修：
  - 一行標 cut-restated，它的來源行自己也被勾刪時，規則就從檔中消失；review page 沒有警告。
  - 勾了一個項目的第一行，它下面標 keep-rule 或 keep-example 的子項也一起被刪。
  - 標記寫了「刪時要重編號」，但刪除之後沒有重編號。
- 同一次 run 也刪了 imp-app MUST FOLLOW 的 L227–229、L243–245、L253–254，它們還影響 Step 3 與 Step 7；check-md-deps 的 run 261130.1 也可能有同樣的情形。

## 7. 日誌

### 2026-12-01

#### 當天摘要

- 找出刪除的原因
  - `0e746427` 帶進 reduce-md run 261130.2；讀它的標記與勾選，Change 與 Test 的來源 L227–229 也被刪，另有標 keep-rule 的子項跟著父項被刪。
- 問使用者
  - 3 輪共 8 個問題，決定放回哪些、MUST FOLLOW 留給 follow-up，並開本 task。
- 放回 Step 1
  - `SKILL.md` 與 twin 放回 8 處中的 7 處，twin 經 chinese run 261201.9，檢查都沒有 FAIL。

#### 當天成果

- 狀態：完成——Step 1 放回 7 處被誤刪的內容，含 Change 與 Test，twin 經 chinese run 261201.9，run_skill_checks.py 0 個 FAIL
- imp-app `SKILL.md` 的 Step 1 多 26 行，子項回到 1 到 5；`SKILL-tw.md` 同步。
- reduce-md 的三個缺陷與 MUST FOLLOW 的三條規則記在「知識」一章，留給 follow-up。
