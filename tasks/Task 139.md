# Task 139 - check-skill 找出跨 skill 的 term 撞名

**Status**：
- 完成——check-skill 的 criterion 4.8 報出跨 skill 的撞名：`scan_skill.py` 列出同名的名稱，checking-criteria 只報互相矛盾或同名不同物；對 20 個 skill 只跑 4.8，找到 4 組、8 個 recommendation。

**Goal**：
- check-skill 的 check 4 報出跨 skill 的 term 撞名：
  - scan_skill.py 在 facts.yaml 列出別的 skill 同名的 term，附上路徑、行號與定義。
  - checking-criteria.md 與 twin 的 check 4 加第 8 項；兩個定義互相矛盾或同名不同物是 recommendation，定義相同、意思一致或各 skill 自己的同類東西不報。
  - check-skill 的 SKILL.md、README 與 twin 跟著改，CHANGES.md 加一則。

**Raised**：
- 2026-11-18，做 [[Task 137]] 時，check-rsdc 的 term 和 check-skill 的字撞名，要靠人對照兩個 skill 才看得出來；使用者決定開 task，不開 chore。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 137]] - check-skill 與 check-rsdc 的報告在有 twin 時以中文為主 | 找到這次的撞名，決定把 check-rsdc 的 standard 改為 **RSDC Standard**、line reference 不改名；它把 check_ste.py 不分詞性留給之後的 task，就是這個 task。 |
| [[Task 54]] - 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill | 建立 Chore 3，定期對每個 skill 跑 check-skill；這個 task 完成後，定期的 run 就會包含撞名檢查。兩者互不阻擋。 |
| [[Task 165]] - wikiDir 拆成 reportDir 與 llmWikiDir，每個 workspace 都是 vault | 它改 check-skill 與 SKILL-tmp 的共用 term；兩邊改同一個 SKILL pair 時錯開。 |
| [[Task 208]] - check_ste.py 不分詞性：只核可為形容詞的字當名詞用也 PASS | 原本是本 task 的 Step 4，使用者決定另開。 |
| [[Task 211]] - update_dashboard.py：只跑部分 criterion 的 run 不蓋掉整格 check 的舊結果 | 本 task 的驗證 run 讓這個缺陷出現。 |

## 1. 背景

- [[Task 137]] 對照 check-skill 與 check-rsdc 的 SKILL.md，找到 9 組撞名，見它的「寫進 Step 4」之後各節的撞名表。
  - 兩個 skill 都在 glossary 定義、定義不同：**line reference**，check-skill 是 `{{<file>:N}}`（check-skill/SKILL.md:47），check-rsdc 是 `{{en:N}}` 與 `{{tw:N}}`（check-rsdc/SKILL.md:60）。
- 現在的 check-skill 只看一個 skill：
  - [scan_skill.py](../skill-groups/common/skills/check-skill/scripts/scan_skill.py) 的 `glossary_entries` 只讀被檢查的 skill 的 `TERMINOLOGY`，和 SKILL-tmp.md 的 glossary 比。
  - [checking-criteria.md](../skill-groups/common/skills/check-skill/references/checking-criteria.md) 的 check 4 有 7 項，都在一個 skill 之內比 glossary 與 prose；沒有一項比別的 skill。
- 別的 skill 已經有同一個 term、定義不同的例子：**RSDC standard** 在 gen-rsdc-app、gen-rsdc-skill、imp-app 的 glossary 都有，定義有兩三種寫法。
- [[Task 201]] 又做出一組：**structurizr** 在兩個 skill 定義不同。
  - c4/SKILL.md:49：「the `structurizr` command, which Homebrew installs with `brew install structurizr`; it needs Java.」
  - gen-rsdc-skill/SKILL.md:77：「the `structurizr` command, which the c4 skill also runs; Step 6 runs it to validate the C4 model and to export the views again.」
  - check-skill run 261202.2 對 gen-rsdc-skill 沒有報它，因為 check-skill 一次只看一個 skill。
- check_ste.py 只比對字、不分詞性的問題，2026-12-02 移到 [[Task 208]]。

### 白話說明

check-skill（用來檢查別的 skill 寫得對不對的 skill；skill 是給 AI agent 照著做的一份操作說明）現在一次只看一個 skill，看不出兩個 skill 把同一個專有名詞定義成不同的意思。
例如 line reference（指向文件某一行的寫法）在兩個 skill 裡寫法不同，讀者容易混淆，之前是靠人對照兩份文件才發現。
這個 task（一項記錄在案、可以跨多次工作接著做的待辦工作）要讓 check-skill 自動找出這種撞名：定義不同就提出建議，定義相同就不報。
另外，檢查簡化技術英文的 script（一支小程式）check_ste.py 不分詞性的問題，已另開 Task 208 處理。
撞名的規則、嚴重度、比對哪幾節與放在哪一項檢查都已和使用者談定。
接著依序改掃描程式、檢查準則與相關文件，最後重現撞名來驗證。
一句話：讓 check-skill 能抓出不同 skill 對同一個詞的不同定義。

## 2. 結論

- 做了什麼
  - `scan_skill.py` 讀每個 skill 的 glossary 兩節與 `# CONFIGURATION`，在 facts 檔的 `terminology.cross_skill_terms` 列出同名的名稱；跳過 SKILL-tmp.md 任一節定義的名稱與只給路徑或連結的行。
  - checking-criteria pair 的 check 4 加 criterion 4.8：同一個東西的兩個定義互相矛盾，或一個名稱指不同種類的東西，是 recommendation；字相同、意思一致的換句話說與各 skill 自己的同類東西不報。
  - check-skill 的 SKILL 與 README pair 跟著改；CHANGES.md 一則。
- 怎麼驗證
  - check-skill run 261202.6 對 20 個 skill 只跑 4.8：57 個同名、字不同的名稱裡，4 組是真的衝突，共 8 個 recommendation，見表 1；其他是自己的同類東西或意思一致。
- 沒做的
  - 這 8 個 recommendation 還沒修。
  - 驗證 run 讓 Skills Dashboard 的 check 4 被 4.8 的結果蓋掉；已用之前的列還原，`update_dashboard.py` 的缺陷另開 [[Task 211]]。
  - check_ste.py 不分詞性另開 [[Task 208]]。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ scan_skill.py 怎麼讀 glossary，check-skill 改動時要一起改哪些檔。

### 收集的資料

- 照選定的規則，[[Task 137]] 的 **standard** 不會被報，因為 check-skill 沒有在 glossary 定義 standard；能重現的是 **line reference** 與 **RSDC standard**。
- `scan_skill.py` 的 `glossary_entries(lines, heading)` 讀一節 `- **X** —` 的定義，連後面縮排的行；`main()` 用它讀 SKILL-tmp.md 的 `TERMINOLOGY`，給 criterion 1.17。
- c4 的 **structurizr** 定義在 CONFIGURATION（c4/SKILL.md:49），只比 glossary 兩節抓不到它。
- check-skill 的 README 說：改 `scan_skill.py` 要一起改 SKILL.md 的 Step 2 與 checking-criteria.md；`scan_skill.py` 沒有自己的 test，`test_lint_skill.py` 把它當 module 載入。

### 要問使用者的問題

- ✅ 驗證要不要改用 **line reference** 與 **RSDC standard** 這兩組，或規則要不要也包含「一邊是 term、另一邊是一般的字」。
- ✅ SKILL-tmp.md 定義的共用 term 怎麼處理。
- ✅ check_ste.py 不分詞性怎麼做：例如在 ste-custom.md 記下字的詞性，或只記錄已知的例外。

### 使用者的回答

- 撞名值不值得做 chore：做成 task。
  task 讓 check-skill 會找撞名，之後每次 `/check-skill` 都會檢查；定期對每個 skill 跑 check-skill 是 [[Task 54]] 的 chore。
- 範圍：跨 skill 的撞名檢查，加上記錄並處理 check_ste.py 不分詞性的問題；run 261117.11 的 5.1（check_rsdc.py 的 `--work-dir`）不在範圍內。
- 撞名的規則：兩個 skill 的 glossary 有同一個 term（不分大小寫），定義不同才報；定義相同不報。
- 嚴重度：recommendation，skill 照樣能跑，但讀者會把兩個意思混在一起；修法通常是改名，或確認意思相同後寫成一樣的定義。
- 位置：check 4 新增第 8 項；scan_skill.py 在 facts.yaml 列出別的 skill 的同名 term 與它的定義、行號。
- 和 [[Task 54]] 的關係只寫在 Related，兩者互不阻擋。
- 驗證：重現撞名，再對現在所有的 skill 跑一次，每個結果都是真的。
- 開 task 時只建立 task，狀態 ⬜。
- 2026-12-02：比對 `# TERMINOLOGY`、`# DEDICATED TERMINOLOGY` 與 `# CONFIGURATION` 三節的 `- **X** —`；SKILL-tmp.md 任一節定義的名稱都跳過，那是 criterion 1.17 的事。
- 2026-12-02：script 給兩邊的定義與字是否相同；字相同不報，字不同時由 check 判斷意思，意思或重點不同是 recommendation，Fix 是改名或寫成一樣的定義。
- 2026-12-02：驗證對所有 skill 只跑新的 criterion 4.8；驗證用 line reference、RSDC standard 與 structurizr 三組。
- 2026-12-02：check_ste.py 不分詞性現在就另開 [[Task 208]]，本 task 的 Goal 拿掉它；每個 Step 一個 commit。
- 2026-12-02，Step 3：每個 skill 對自己同一類東西用的名稱不報，例如各 skill 的 **Gate**。
- 2026-12-02，Step 5：同一個東西、意思一致的換句話說也不報，只報意思衝突或同名不同物。
- 2026-12-03，Step 5：驗證 run 蓋掉的 dashboard 用之前的列還原，`update_dashboard.py` 的缺陷另開 [[Task 211]]；驗證預期改成這次找到的 4 組，然後結案。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」；開 [[Task 208]]。
- ✅ Step 2 - scan_skill.py：讀每個 skill group 每個 skill 的 `TERMINOLOGY`、`DEDICATED TERMINOLOGY` 與 `CONFIGURATION`，在 facts.yaml 的 `terminology` 列出和被檢查的 skill 同名（不分大小寫）的名稱，附上別的 skill、行號、定義與字是否相同；跳過 SKILL-tmp.md 定義的名稱。
- ✅ Step 3 - checking-criteria.md 與 twin：check 4 加第 8 項「跨 skill 的撞名」，字相同不報，意思或重點不同是 recommendation，Fix 是改名或寫成一樣的定義。
- ✅ Step 4 - check-skill 的 SKILL.md、README 與 twin 跟著改；twin 走 chinese skill；CHANGES.md 加一則。
- ✅ Step 5 - 驗證，見「驗證」一章。

## 5. 驗證

- 對現在所有的 skill 只跑 criterion 4.8，每個結果都是真的衝突：同一個東西的定義互相矛盾，或同名不同物；定義相同、意思一致或自己的同類東西不報。
- 結果：通過；check-skill run 261202.6 找到 4 組、8 個 recommendation，見表 1。
  - Step 5 依使用者的決定改了 criterion 4.8，所以原本預期的 **line reference**、**RSDC standard** 與 **structurizr** 都不再被報：前者是各 skill 自己的同類東西，後兩者意思一致。

**表 1：run 261202.6 找到的衝突**

| 名稱 | skill | 衝突 |
| --- | --- | --- |
| **app name** | gen-rsdc-app、imp-app | 一邊取 prompt 給的名稱，一邊取 app dir 的最後一段，卻都用它命名同一份 design pair |
| **design pair** | gen-rsdc-app、imp-app | 一邊寫到 prompt 的 output dir，一邊到 `{appDir}\docs\` 讀 |
| **item** | clean-checkpoints、reduce-md | `checkpoints\` 的資料夾或檔，對清單項目 |
| **skill template** | check-rsdc、gen-skill | `RSDC-Skill-System-tmp.md`，對 `SKILL-tmp.md` |

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-18

#### 當天摘要

- 提出
  - 從 [[Task 137]] 的撞名對照開出，範圍是跨 skill 的撞名檢查與 check_ste.py 不分詞性；狀態 ⬜。
  - 建立前問了兩輪 7 個問題，使用者都照建議選；決定見「規劃」一章的「使用者的回答」。

#### 當天成果

- 狀態：尚未開始——要讓 check-skill 的 check 4 報出別的 skill 以不同定義用同一個 term，並記下 check_ste.py 不分詞性的問題。

### 2026-12-02

#### 當天摘要

- 更新背景
  - 行號與 skill 清單改成現況；拿掉已改名的 **standard**；加 [[Task 201]] 做出的 **structurizr**。
- Step 1：收集資料與問問題
  - 問了兩輪 8 題，使用者都選了建議；check_ste.py 不分詞性另開 [[Task 208]]。
- Step 2：scan_skill.py
  - 加 `cross_skill_terms`；CONFIGURATION 只給路徑的行不比對；`test_lint_skill.py` 43 個 case 都過。
- Step 3：checking-criteria pair
  - 加 criterion 4.8；各 skill 自己的同類東西不報；中文版用 chinese run 261202.23。
- Step 4：SKILL 與 README pair
  - Step 2 與 Dataflow 寫出讀其他 skill 的 `SKILL.md`；中文版用 chinese run 261202.24 與 261202.25；CHANGES.md 一則。

#### 當天成果

- 狀態：進行中——Step 4 改好 check-skill 的 SKILL 與 README pair；還要做 Step 5 的驗證。

### 2026-12-03

#### 當天摘要

- Step 5：驗證
  - 第一次對 20 個 skill 只跑 4.8，**step saver** 也被報出：SKILL-tmp.md 在 CONFIGURATION 給它路徑，被「跳過路徑行」一起濾掉；改成 template 定義的名稱不論有沒有路徑都跳過。
  - 57 個名稱字不同，多數是意思一致的換句話說；使用者決定只報意思衝突或同名不同物，criterion 4.8 與中文版跟著改，用 chinese run 261202.28。
  - run 261202.6 找到 4 組、8 個 recommendation，見表 1。
  - 這次 run 讓 Skills Dashboard 的 check 4 被「4.8 only」蓋掉；用 `10632f2b` 之前的列還原 18 個 skill，拿掉 playwright-cli 一列，另開 [[Task 211]]。

#### 當天成果

- 狀態：完成——check-skill 的 criterion 4.8 報出跨 skill 的撞名：`scan_skill.py` 列出同名的名稱，checking-criteria 只報互相矛盾或同名不同物；對 20 個 skill 只跑 4.8，找到 4 組、8 個 recommendation。
- commit 是 c9caa8e6、124e997f、f6094679、c63ecab0 與本次結案，都只在本地的 m1。

### 2026-12-13

#### 當天摘要

- 改 Related 的標題
  - [[Task 54]] 的標題把 Chore 3 改成 chore recheck-skills，Related 表跟著改；意思沒有改。

#### 當天成果

- 狀態：完成——check-skill 的 criterion 4.8 報出跨 skill 的撞名：`scan_skill.py` 列出同名的名稱，checking-criteria 只報互相矛盾或同名不同物；對 20 個 skill 只跑 4.8，找到 4 組、8 個 recommendation。
