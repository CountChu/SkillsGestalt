# Task 156 - check-skill 比對 MUST FOLLOW 與 Workflow 開頭跟 step 的動作

**Status**：
- 完成——check-skill 有了準則 1.25，比對 `# MUST FOLLOW` 與 `# Workflow` 開頭跟各 step；imp-app 的 adopted 那一處已修，重跑不再報出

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
| [[Task 216]] - 修正 check-skill run 261203.4 到 261203.6 找到的 3 個 checker 誤判與 2 個 criterion 空白 | 它的 Step 9 讓 criterion 1.4 抓 step 自己寫 run record，是本 task 主題的一個特例。 |

## 1. 背景

- check-skill 的 [checking-criteria.md](../skill-groups/common/skills/check-skill/references/checking-criteria.md) 沒有一條判準比對 `# MUST FOLLOW` 或 `# Workflow` 開頭的承諾與 step 的動作，所以這種不一致只能記成 checker defect。
- imp-app 的三個例子：
  - Step 1 的 Prove 與 Step 2 的頁面掃描啟動 app，卻沒說停掉它，而 MUST FOLLOW 說 vibe、reverse、update 與 doc 不留伺服器在跑；[[Task 153]] 的 `1192eec` 已修。
  - MUST FOLLOW 說「Every command appends to the lifecycle record」，但 test 與 start 不寫；[[Task 153]] 的 `1192eec` 改了說法。
  - 還沒修：MUST FOLLOW（SKILL.md:172、180）與 Workflow 開頭（SKILL.md:310）說 test 與 start 不寫 app dir，但 Step 0（SKILL.md:394）對 **adopted** app dir 不分 command 都寫 lifecycle record 與一筆 `adopted`，而 test 與 start 可以對它執行。
- 行號是 commit `19cfe9ec` 時 imp-app 的 SKILL.md；check-skill run 261120.6 的 `checker_defects` 也記著第三個例子。
- 一個特例已有專門的準則：[[Task 216]] 的 Step 9 讓 criterion 1.4 把「step 自己寫 run record、不用 save_step.py」算成 issue，這是 MUST FOLLOW 說用 save_step.py、step 卻自己寫的不一致；新準則不必再管這一種。

### 白話說明

check-skill（用來檢查別的 skill 寫得對不對的 skill；skill 是給 AI agent 照著做的一份操作說明）有一份檢查準則，但少了一條：比對 skill 開頭的總規則，跟後面各 step（其中的一段操作）實際做的事。
例如 imp-app 這個 skill 開頭說測試與啟動這兩個 command（skill 的子指令）不寫入 app 的資料夾，但有一步對接手的舊 app 不分 command 都會寫入，前後矛盾。
這種矛盾以前只能記成「檢查工具本身的缺陷」，因為沒有一條準則管它，所以這個 task（一項記錄在案、可以跨多次工作接著做的待辦工作）要補上這條準則。
已記下 imp-app 的三個例子，其中兩個已在別的 task 修好，另一個還沒修。
2026-12-12 加了新準則 1.25，用它檢查 imp-app，報出了還沒修的那一處。
2026-12-13 改了 imp-app 的 Step 0，讓測試與啟動不寫入接手來的舊 app；重跑檢查，不再報出。
一句話：替 check-skill 加一條準則，抓出 skill 開頭的總規則與後面 step 不一致的地方。

## 2. 結論

- check-skill 的準則 1.25「MUST FOLLOW and the steps」：在 Workflow 允許的路徑上，step 做了總規則禁止的事，或沒做總規則承諾的事，是 issue；1.4、1.22、6.4 與 4.4 已管的不重複報。
- imp-app 的 adopted 那一處已修：Step 0 只對 vibe、reverse、update、doc 與 deploy 寫 adopted 那筆；deploy 的例外寫進 SKILL.md:174 與 310。
- 詳細見日誌的 2026-12-12 與 2026-12-13。

**表 1：check-skill 的 run**

| check-skill run | 範圍 | 結果 |
| --- | --- | --- |
| 261212.1 | imp-app，1.25 | 1 個 issue：entry 1.1，使用者選 (a) |
| 261213.1 | imp-app，1.25 | 0 個 issue |

**表 2：改的檔**

| 改的檔 | 改了什麼 | commit |
| --- | --- | --- |
| check-skill 的 `checking-criteria.md`、`SKILL.md`、`README.md` 與 twin，`CHANGES.md` | 加準則 1.25 | d646b0e7 |
| imp-app 的 `SKILL.md`、`README.md`、`scripts/lifecycle.md` 與 twin | adopted 那筆只由會寫入的 command 寫 | d755c5b2 |

- 留下的：其他 skill 沒有逐一用 1.25 檢查；下一次對它們跑 `/check-skill` 時才會報出。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ checking-criteria.md 的 check 1、check 3 現有判準，哪一條最接近這種比對。
- ✅ 其他 skill 的 MUST FOLLOW 與 Workflow 開頭有多少「哪些 command 或 step 做或不做」的句子，試算新判準會報出多少。
- ✅ `scan_skill.py` 能不能列出這種句子與它們說到的 command 或 step。
- ✅ check-skill 的 README.md 的 When the Skill Is Changed 與它列的檢查。

### 收集的資料

- 最接近的準則：
  - 1.20 比對 step 說的與 script 做的，1.24 比對 step 的標題與內容；兩條都讀全文，比對同一個 skill 裡兩處的說法。
  - check 3 比的是 frontmatter 的 description，不是 MUST FOLLOW。
  - 已有專門準則的承諾：1.4（用 save_step.py 寫 run record）、1.22（commit 前先問）、6.4（每個 record 只有一個 writer）。
- 其他 skill 的句子：
  - 21 個 common skill 的 MUST FOLLOW 都有講到 command 或 step 的句子，多數是 template 的 `run step N` 與 save_step.py 那幾句。
  - template 之外的承諾：imp-app 的 test、start、deploy 三句；clean-checkpoints 的「Step 0、1、2 不動 Checkpoints」；check-md-deps 的「使用者選之前只寫 run record」；compile-skill 的「只寫 Compiled Script 與 run record」；gen-rsdc-app 的「不改 code，只留 Structurizr local 在跑」。
  - 沒有逐一試算會報出多少；使用者選只對 imp-app 跑。
- `scan_skill.py`：
  - 只從 `# MUST FOLLOW` 與 `# CONFIGURATION` 取 backtick 裡的檔名，沒有列出這種句子的 fact。
  - 用 regex 挑句子容易漏，例如「Write only the Compiled Script and the run record」沒有 command 這個字。
- README.md 的 When the Skill Is Changed：
  - checking-criteria.md 與它的 twin 一起改；不加 scanner fact 就不動 `scan_skill.py` 與它的 test。
- imp-app：
  - gate.md 的 rule 1 讓 adopted app dir 接受每個 command，所以 test 與 start 真的會走到 Step 0 寫 lifecycle record 那一句。
  - 2026-12-12 的行號是 SKILL.md:174、180、310 與 394，跟 `19cfe9ec` 時一樣。

### 要問使用者的問題

- ✅ 新判準放在 check 1、check 3，還是另一個 check？
- ✅ 不一致是 issue 還是 recommendation？
- ✅ 比對哪些句子，已有專門準則的要不要排除？
- ✅ 要不要加 scanner fact？
- ✅ adopted app dir 那一處怎麼修？
- ✅ 怎麼試新判準？
- ✅ 每步 commit 嗎？
- ✅ 新判準舉哪個例子？

### 使用者的回答

- 新判準比對 `# MUST FOLLOW` 與 `# Workflow` 開頭，不比 glossary：glossary 重述規則已由準則 4.4 管。
- 背景放 [[Task 153]] 的兩處與 adopted app dir 這一處。
- adopted app dir 那一處，等新判準做好、用它跑 `/check-skill imp-app` 報出來之後，再照使用者的選擇修。
- 放在哪個 check，等收集資料之後再問。
- 2026-12-12 的 8 題，都選建議：
  - 放在 check 1 的新準則 1.25。
  - 矛盾是 issue：agent 只能照一邊做，另一邊的承諾一定被打破。
  - 比對 `# MUST FOLLOW` 與 `# Workflow` 開頭；1.4、1.22、6.4 已管的承諾交給它們，1.25 不重複報。
  - 不加 scanner fact，agent 讀全文。
  - imp-app 改 Step 0：只有 vibe、reverse、update、doc 與 deploy 寫 adopted 那筆；test 與 start 只說 app dir 是 adopted，總規則不改。
  - 只對 imp-app 跑 1.25。
  - 每步 commit，中途不再問；check-skill 的 Step 6 照它自己的規則請使用者在 review page 選 entry。
  - 準則的例子用 imp-app 的 adopted。

## 4. 要做的

- ✅ Step 1 - checking-criteria.md 加準則 1.25：比對 `# MUST FOLLOW` 與 `# Workflow` 開頭跟各 step 的動作，矛盾是 issue，排除 1.4、1.22、6.4 已管的，例子是 imp-app 的 adopted；twin 用 chinese；CHANGES.md 加一則；跑 check-skill 的 README 列的檢查。
- ✅ Step 2 - 只選 1.25 跑 `/check-skill imp-app`，確認報出 adopted app dir 那一處；再對 `1192eec` 之前的 imp-app 套 1.25，確認報出 [[Task 153]] 修過的兩處。
- ✅ Step 3 - 改 imp-app 的 Step 0：只有 vibe、reverse、update、doc 與 deploy 寫 adopted 那筆，test 與 start 只說 app dir 是 adopted；twin 用 chinese；再套 1.25，不再報出。
- ✅ Step 4 - 結案：寫結論與知識，Status 與摘要表改成完成。

## 5. 驗證

- 把 imp-app 還原到 `1192eec` 之前的副本，新判準報出 [[Task 153]] 修過的兩處。
  - 結果：以 `git show 1192eec` 的舊句套 1.25，兩處都會報出（2026-12-12）。
- 新判準報出 adopted app dir 那一處；修好後重跑，不再報出。
  - 結果：run 261212.1 報出 entry 1.1；run 261213.1 是 0 個 issue。
- check-skill 的 README 列的檢查都通過。
  - 結果：三支 test 通過，`run_skill_checks.py check-skill` 沒有 FAIL；`/check-skill check-skill` 的完整自我檢查沒有跑。

## 6. 知識

### 適合寫成新 topic

#### Skill 的總規則與 step 不一致

- 定義：
  - skill 開頭的 `# MUST FOLLOW` 與 `# Workflow` 開頭說一次 run、一個 command 或一個 step 做什麼、不做什麼；後面的 step 卻做了相反的事，或沒做。
  - agent 只能照其中一邊做，所以 run 不是違反規則，就是略過 step 的工作。
- 怎麼找：
  - 讀這兩節，再讀規則寫出的每一個 step，以及規則寫出的 command 的每一個 step。
  - 只看 Workflow 與 gate 允許的路徑；被 gate 擋下的路徑不算。
- 例子：
  - imp-app 說 test 與 start 不寫入 app dir，Step 0 卻對 adopted 的 app dir 不分 command 都寫 lifecycle record。
  - 修的時候也要查 script 的規則：lifecycle.py 要 deploy 之前先有 lifecycle record，所以 deploy 不能省掉 adopted 那筆。
- 來源：
  - [[Task 156]]，check-skill run 261212.1 與 261213.1。

### 適合併進現有 topic

—

### 不算知識

- `commit_own.py` 以整個檔 stage：兩個 session 同時改同一個檔時，一個 session 的 commit 會帶到另一個 session 還沒 commit 的行；本 task 的 Step 1 遇到，先把自己的改動移出 working tree。

## 7. 日誌

### 2026-11-20

#### 當天摘要

- 建立 task
  - 從 [[Task 153]] 的 Step 7 開出：兩輪提問定下比對 MUST FOLLOW 與 Workflow 開頭、三個例子、adopted app dir 由本 task 修、放在表 2.1、狀態尚未開始；放在哪個 check 留到規劃。

#### 當天成果

- 狀態：尚未開始——已記下 imp-app 的三個例子，還沒收集資料、問使用者新判準放在哪裡
- 開了本 task，記下 imp-app 的三個例子。

### 2026-11-27

#### 當天摘要

- 收到 [[Task 174]] 分派的一點
  - check-skill run 261127.3 沒有準則比對 step file 存的 key 與 MUST FOLLOW 的「step file 寫出它存的檔」：imp-app Step 2 存了 `reverse-{K}-{what}.yaml` 與 `reverse-{K}-server.log`，`step_2.yaml` 的 key 卻沒寫出它們。
  - 這個例子已由 [[Task 173]] Step 8 修好，缺的準則是本 task 的主題。

#### 當天成果

- 狀態：尚未開始——已記下 imp-app 的三個例子，還沒收集資料、問使用者新判準放在哪裡
- 記下 [[Task 174]] 交來的一點。

### 2026-12-04

#### 當天摘要

- 查證現況
  - imp-app 的第三個例子仍未修：SKILL.md:180 與 310 說 test 與 start 不寫 lifecycle record，Step 0 的 SKILL.md:394 對 **adopted** app dir 不分 command 都寫；背景的行號改成 commit `19cfe9ec` 時的行號。
  - [[Task 216]] 的 Step 9 讓 criterion 1.4 抓 step 自己寫 run record，這是本 task 主題的一個特例；記進背景與 Related。

#### 當天成果

- 狀態：尚未開始——已記下 imp-app 的三個例子，第三個例子 2026-12-04 仍未修；還沒收集資料、問使用者新判準放在哪裡
- 背景、Related 與白話說明跟上現況。

### 2026-12-12

#### 當天摘要

- 收集資料與提問
  - 收集完「規劃」的四項資料：最接近的是 1.20 與 1.24；template 之外的承諾在 imp-app、clean-checkpoints、check-md-deps、compile-skill 與 gen-rsdc-app；`scan_skill.py` 沒有這種 fact。
  - 問了兩輪 8 題，都選建議：新準則 1.25，矛盾是 issue，不加 scanner fact，imp-app 改 Step 0，每步 commit；「要做的」寫成 4 步。
- Step 1：準則 1.25
  - checking-criteria.md 的 §1 加了 1.25；check-skill 的 SKILL.md 與 README.md 把它列進讀整份 SKILL.md 的準則；CHANGES.md 加一則；twin 由 chinese run 261212.23 到 261212.25 更新。
  - 寫到一半時，SG 3 的 [[Task 140]] commit 把整個檔 stage 進去，帶到了 1.25；先把 1.25 移出 working tree，等它 commit 完再放回。
  - 三支 test 通過；`run_skill_checks.py check-skill` 沒有 FAIL。
- Step 2：用 1.25 檢查 imp-app
  - check-skill run 261212.1 報出 1 個 issue，entry 1.1：SKILL.md:394 對 adopted 的 app dir 不分 command 都寫 lifecycle record，與 SKILL.md:174、180、310 衝突。
  - deploy 也走到這一句，且 lifecycle.md 的 rule 2 要它先有 lifecycle record；選項 (a) 因此也補一句 deploy 的例外。
  - 對 `1192eec` 之前的 imp-app 套 1.25，也會報出 [[Task 153]] 修過的兩處。

#### 當天成果

- 狀態：進行中——Step 2 完成：check-skill run 261212.1 以 1.25 報出 adopted 那一處；等使用者在 review page 選 entry 1.1 的選項，再做 Step 3
- commit：64ad9f24（規劃）、d646b0e7（Step 1）、f2d11402（Step 2）。

### 2026-12-13

#### 當天摘要

- Step 3：修 imp-app
  - 使用者選 `fix 1.1(a)`：SKILL.md:394 只對 vibe、reverse、update、doc 與 deploy 寫 adopted 那筆，test 與 start 只說 app dir 是 adopted。
  - SKILL.md:174 與 310 補一句 deploy 的例外；README.md 與 `scripts/lifecycle.md` 重述同一件事的句子一起改，lifecycle.md 那句拆成兩行以符合 STE。
  - twin 由 chinese run 261213.1 到 261213.3 更新；parity、STE 檢查與 `test_lifecycle.py` 都通過。
- Step 4：重跑與結案
  - check-skill run 261213.1 以 1.25 檢查 imp-app，0 個 issue；Skills Dashboard 的 imp-app 那一列是 `(1.25: ✅ 0 · 0 2026-12-13)`。
  - 結論、驗證的結果與知識都寫好；狀態改成完成。

#### 當天成果

- 狀態：完成——check-skill 有了準則 1.25，比對 `# MUST FOLLOW` 與 `# Workflow` 開頭跟各 step；imp-app 的 adopted 那一處已修，重跑不再報出
- commit：d755c5b2（Step 3）與結案的 commit。
