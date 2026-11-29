# Task 145 - 修正 check-skill run 261118.20 找到的 7 個 checker 缺陷

**Status**：
- 完成——7 個缺陷都照表 5 改好，run 261119.4 重新檢查都沒有再出現；重新檢查找到的漏改（表 3）與缺口（表 4）也已補好，run 261119.8 與 261119.11 確認

**Goal**：
- check-skill 不再漏判或誤判表 1 的 7 種情形：
  - 準則 4.4 能判 `# MUST FOLLOW` 的一項重述 reference，也寫明「它遵循的 reference」包含哪些檔。
  - `scan_skill.py` 不把引號中另一份文件的 heading 讀成 term 的 variant。
  - 有準則比對 script 文字中的 step 編號、CONFIGURATION 寫的 Working Dir 內容、SKILL.md 的 scripted-versus-not 句與 reference 的 header quote。

**Raised**：
- 2026-11-19，[[Task 129]] 以 check-skill run 261118.20 重新檢查 c4、check-skill 與 gen-skill，報告另外列出 7 個新的 checker 缺陷；使用者決定另開 task，7 個都放在這裡。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 129]] - 修正 check-skill run 261115.7 找到的 3 個 checker 缺陷 | 它的 run 261118.20 找到本 task 的 7 個缺陷，記在它的表 6 |
| [[Task 140]] - 修正 check-skill run 261118.4 找到的 3 個 checker 缺陷 | 也改 checking-criteria.md 與 `scan_skill.py`，但改的是別的準則；兩個 task 各自做，做時避開對方正在改的檔 |
| [[Task 24]] - 把其餘 skill 改成 SKILL.md 與 README.md 的新格式 | 缺陷 6 先在它的 run 261118.14 與 261118.18 遇到，只記在它的日誌；改由本 task 修 |

## 1. 背景

[[Task 129]] 修好 run 261115.7 的 3 個 checker 缺陷之後，以 check-skill run 261118.20 重新檢查 c4、check-skill 與 gen-skill，6 個 check 全做。
那 3 個缺陷都沒有再出現，但三個 subagent 的報告另外列出表 1 的 7 個缺陷。
checker 缺陷是 check-skill 自己的問題：它讓 check 漏判或誤判，但不計入任何 skill 的 finding。
那次也再遇到 [[Task 140]] 的 3 個缺陷，由 Task 140 修，不在表 1。
行號是 commit `70a3910` 時的；報告資料在 `checkpoints/check-skill/261118.20/entries.json` 的 `checker_defects`。

**表 1：run 261118.20 找到的 checker 缺陷**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | 準則 4.4 | 不判 `# MUST FOLLOW` 的一項重述它遵循的 reference | c4 SKILL.md:96-103 與 c4-modeling-rules.md:35-39、130-132；gen-skill SKILL-tw.md:89-90 與 skill-writing.md |
| 2 | 準則 4.4 | 沒說「它遵循的 reference」是否包含 step 交出工作的另一個 skill，或 MUST FOLLOW 要整個 run 遵循的檔 | gen-skill SKILL-tw.md:353 重述 chinese skill；SKILL-tw.md:246、253 與 run-data-rules.md 相同 |
| 3 | `scan_skill.py` 的 variant | 把引號中另一份文件的 heading 讀成 term 的 variant | c4 SKILL.md:236、242 的「Updating a Workspace File」被列成 **workspace file** 的 variant |
| 4 | 沒有準則 | script 文字中的 step 編號不和 SKILL.md 比對 | c4 `open_viewer.py:2` 寫 Step 5，執行它的是 Step 6 |
| 5 | 沒有準則 | CONFIGURATION 寫的 Working Dir 內容不和 script 實際寫的檔比對 | c4 SKILL.md:69 說 `check.json` 附有指令輸出，`check_dsl.py` 卻寫進 4 個 `.txt` |
| 6 | 準則 1.11 與 `readme_content_in_skill_md` | 不認 SKILL.md 裡 scripted-versus-not 的粗體句 | check-skill SKILL.md:305、346、505；run 261118.14（ask-note）與 261118.18（gen-imp-app）也遇到 |
| 7 | 準則 1.13 | 只讀 README.md 的 header quote，不讀 reference 的 | check-skill checking-criteria.md:3 記的 [[README-tmp]] 是 CHANGED，沒有報出 |

## 2. 結論

- 7 個缺陷都照表 5 改了，每個缺陷一個 commit（Step 1 到 7）；缺陷 1 到 6 各在 CHANGES.md 加一條，缺陷 3 只少了一個誤報，不加。
- check-skill run 261119.4 重新檢查，7 個缺陷都沒有再出現（表 2）；三個 skill 的 entry 只報告，沒有套用。
- 重新檢查找到本 task 漏改的 6 處（表 3），已在一個 commit 補好；run 261119.8 以 check 1、4、6 檢查 check-skill，確認 run 261119.4 的 6.1、6.2 不再出現。
- run 261119.8 又找到本 task 留下的 3 個缺口（表 4），已補好；run 261119.11 只做 check 6，確認 run 261119.8 的 6.2 不再出現，新報的圖例漏了 check 3 也已補上。
- check-skill 還有幾項在本 task 之前就有的 finding，使用者決定只記下（見「不算知識」），留給套用 check-skill 的 entry 時處理。

**表 2：check-skill run 261119.4 重新檢查的結果**

| Skill | Verdict | 表 1 的 7 個缺陷 |
| --- | --- | --- |
| c4 | ❌ 7 個 issue、8 個 recommendation | 1、3、4、5 不再出現，有驗到；2 只驗到 step 指名的 reference；6、7 沒有例子可驗 |
| check-skill | ❌ 6 個 issue、1 個 recommendation | 1、4、5、6、7 不再出現，有驗到；2 驗到 Obey 行指名的檔；3 以 c4 的 facts 驗到 |
| gen-skill | ❌ 7 個 issue、1 個 recommendation | 1、2 不再出現，有驗到，包括交出工作的 chinese skill；3 到 7 沒有例子可驗 |

**表 3：重新檢查找到本 task 漏改的地方**

| # | 在哪裡 | 漏改 |
| --- | --- | --- |
| 1 | check-skill README 的 Dataflow（check-skill 的 entry 6.1） | 節點 DECL 寫「files the README declares」，Step 2 現在也讀其他 Markdown 檔的 header quote |
| 2 | check-skill README 的 Dataflow（entry 6.2） | Step 3 為 4.4 讀交出工作的 skill 的 `SKILL.md`，圖上沒有 |
| 3 | SKILL.md 的 Step 3 表 check 4 列與 README:203 | 只給 skill directory 裡的 reference，Obey 行指名的檔（例如 run-data-rules.md）在目錄外 |
| 4 | SKILL.md 的 Step 3 表 check 1 列 | 判準 1.4 要讀整份 `SKILL.md` 與 reference，表只為 1.15、1.18 給整份 `SKILL.md` |
| 5 | 判準 1.4 的例子 | 寫 c4 的 Steps 1 and 2 遵循 modeling rules，實際是 Step 1 到 4 |
| 6 | `working_dir.configuration_lines` | 只給 Working Dir 那一行，說內容的續行不在 fact 裡，判準 1.15 只看 fact 會漏 |

**表 4：run 261119.8 找到本 task 留下的缺口**

| # | 在哪裡 | 缺口 |
| --- | --- | --- |
| 1 | check-skill README 的 Dataflow（run 261119.8 的 entry 6.2） | Step 3 為判準 4.4 讀 Obey 行指名的檔，圖上沒有這個節點與箭頭；SKILL.md:119 的讀取清單也沒列 |
| 2 | SKILL.md 的 Step 3 表 check 4 列 | 只給 skill directory 裡 step 遵循的 reference；step 指名、在目錄外的 reference（例如 forge-setup.md）判準 4.4 也算 |
| 3 | SKILL.md 的 Step 3 表 check 1 列 | 判準 1.4 要讀它判斷的 reference，表沒有給 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ check-skill 的 README.md 的 When the Skill Is Changed 與它列的檢查。
- ✅ checking-criteria.md 的準則 1.11、1.13、4.4 與 check 2、6 的現有準則，看缺陷 4、5 能放進哪一條。
- ✅ `scan_skill.py` 的 variant、`readme_content_in_skill_md` 與 header quote 的 fact 怎麼產生。
- ✅ [[Task 140]] 這時改到哪些檔，避免同時改同一段。

### 收集的資料

- check-skill 的 README 的 When the Skill Is Changed：準則改 checking-criteria.md 與 twin，facts 改 `scan_skill.py`，SKILL.md 的 Step 2、3 跟著改；改完跑 `scan_skill.py`、`check_parity.py`、`depends_on.py check` 與 `/check-skill check-skill`。
- SKILL-tmp 的 `# MUST FOLLOW` 不抄 rules 檔的內容，只寫一行 `Obey [<file>](…) for <what>.`，例如 report-md-rules.md 與 run-data-rules.md。
- c4 的 MUST FOLLOW 對 run-data-rules.md 有 Obey 行，對 c4-modeling-rules.md 沒有，而是抄了兩條規則（SKILL.md:96-100）。
- 準則 4.4 判 glossary 條目與 step 重述 reference；準則 1.4 只判 step-by-step、`run step N` 與輸出三項宣告。
- 準則 1.15 判 Working Dir 那一行，1.16 判 script 有沒有被指名，1.11 讀 `readme_content_in_skill_md`，1.13 讀 `readme_shape.header_quote`。
- `scan_skill.py`：`terminology()` 以 `same_term` 或 heading 的 title case 分 used 與 variants；`readme_content_in_skill_md()` 只找 Dataflow 與 Steps at a Glance 的 heading、Purpose 行與 Purpose 的引言；`header_quote()` 只對 README.md 跑。
- 7 個 skill 的 SKILL.md 有 scripted-versus-not 的粗體句：asd-ste、check-rsdc、check-skill、chinese、gen-rsdc-app、imp-app、imp-home。
- [[Task 140]] 尚未開始，它改 check 4 的 term 判法與準則 2.4；本 task 改到 check 4 時避開它要改的那幾句。

### 要問使用者的問題

- ✅ 缺陷 1：放寬準則 4.4 讓它也判 MUST FOLLOW，還是另加一條準則？
- ✅ 缺陷 2：「它遵循的 reference」要不要包含交出工作的 skill 與 MUST FOLLOW 要整個 run 遵循的檔？
- ✅ 缺陷 3：改 `scan_skill.py` 略過引號中的 heading，還是只在準則 4.3 寫明不判？
- ✅ 缺陷 4：放寬現有準則，還是加新準則？
  要不要讓 scanner 列出 script 文字中的 step 編號？
- ✅ 缺陷 5：放寬準則 6.5，還是加新準則？
- ✅ 缺陷 6：改 `readme_content_in_skill_md` 認得這種句子，還是只改準則 1.11？
  準則 4.7 的例子要不要換掉？
- ✅ 缺陷 7：準則 1.13 也讀 reference 的 header quote，要不要讓 scanner 對 reference 跑 `depends_on.py check`？

### 使用者的回答

**表 5：7 個缺陷的修法**

| 缺陷 | 決定 |
| --- | --- |
| 1 | 放寬準則 4.4：`# MUST FOLLOW` 的一項重述 reference 的規則也是副本；修法是換成 SKILL-tmp 形式的 Obey 行，不能只刪掉；準則 1.4 也判「整個 run 遵循的 reference 沒有 Obey 行」，是 recommendation |
| 2 | 「它遵循的 reference」包含 step 指名的 reference、MUST FOLLOW 的 Obey 行指名的檔，以及 step 交出工作的另一個 skill；重述其中任何一個的規則都報 |
| 3 | 改 `scan_skill.py`：引號裡、每個字都大寫的 term 不列成 variant；準則 4.3 加一句「另一份文件的 heading 也不算」 |
| 4 | 新準則 1.19，`scan_skill.py` 列出每支 script 文字裡的 Step N 與執行它的 step；不合是 recommendation |
| 5 | 放寬準則 1.15：比對 Working Dir 那一行說的內容與 step、script 實際寫的檔，說錯或漏列是 recommendation |
| 6 | `readme_content_in_skill_md` 也列出 SKILL.md 裡講 script 的粗體句，準則 1.11 判 issue，4.7 的例子換掉 |
| 7 | `scan_skill.py` 對 skill 目錄裡每個有 header quote 的 Markdown 檔跑同樣的檢查，準則 1.13 以同樣的嚴重度判 |
| — | 每個缺陷一個 commit，含準則、scanner、twin 與 CHANGES.md 的一條 |

## 4. 要做的

- ✅ Step 1 - 缺陷 1：放寬準則 4.4 判 MUST FOLLOW 的副本，準則 1.4 判少了 Obey 行。
- ✅ Step 2 - 缺陷 2：準則 4.4 寫明「它遵循的 reference」包含的三種。
- ✅ Step 3 - 缺陷 3：改 `scan_skill.py` 的 variant 與準則 4.3。
- ✅ Step 4 - 缺陷 4：新準則 1.19 與 `scan_skill.py` 的新 fact。
- ✅ Step 5 - 缺陷 5：放寬準則 1.15。
- ✅ Step 6 - 缺陷 6：`readme_content_in_skill_md` 與準則 1.11、4.7。
- ✅ Step 7 - 缺陷 7：`scan_skill.py` 讀每個檔的 header quote，準則 1.13 跟著改。
- ✅ Step 8 - 以 `/check-skill c4, check-skill, gen-skill` 6 個 check 全做，確認表 1 的缺陷不再出現，並更新 Skills Dashboard。

## 5. 驗證

- 每個 step 照 check-skill README 的 When the Skill Is Changed 一起改，README 列的檢查都通過：`check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED。
- Step 8 的報告沒有再列出表 1 的缺陷；表 1 的例子若已在別的 task 修好，就在 scratchpad 做一份還原的副本來測。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- check-skill 在本 task 之前就有、本 task 不修的 finding：SKILL.md:117、267 重述 run-data-rules.md（判準 4.4）；Step 0 讀 checking criteria，Dataflow 沒有 `CRIT --> S0`（判準 6.3）；Step 6 在之後的 session 沒有 Run Number 的來源（判準 6.5）；Step 3 表的 check 6 列沒給交出工作的 skill 的 `SKILL.md`。
- 重新檢查時，subagent 找到的新 checker 缺陷：step 用了 reference 的規則卻沒讀那一節；判準 1.19 只比對 script，不比對 reference 裡的 step 編號；Obey 行的「for …」範圍算不算；Obey 行列出本 skill 沒有的東西；判準 6.3 的豁免句沒處理 Step 0 既檢查又讀內容的檔。
- 準則 1.4、1.15、1.19、4.4、6.5 的例子引用 c4 現在的缺陷；c4 套用 entry 之後，這些例子要換掉。

## 7. 日誌

### 2026-11-19

#### 當天摘要

- 開 task
  - 記下 check-skill run 261118.20 的 7 個 checker 缺陷（表 1）。
  - 兩輪提問定下：7 個都放在這裡，缺陷 6 也由本 task 修，[[Task 140]] 只寫在 Related。
  - 每個缺陷一個問題與一個 step，最後一個 step 重新檢查。
- 規劃
  - 收集「要收集的資料」的 4 項。
  - 使用者在三輪提問定下 7 個缺陷的修法（表 5）；缺陷 1 由使用者提出改用 MUST FOLLOW 的 Obey 行。
  - Status 改成進行中。
- Step 1
  - 判準 1.4：規則適用於整次執行的 reference 要有 Obey 行；判準 4.4：`# MUST FOLLOW` 重述 reference 的規則也是副本。
  - SKILL.md 的 Step 3 表與 README 把 `# MUST FOLLOW` 遵循的 reference 也交給 check 4。
  - 3 份 twin 照 chinese run 261119.31 到 261119.33 改；CHANGES.md 加一條。
- Step 2
  - 判準 4.4：step 遵循的 reference 包括 step 或 Obey 行寫出名稱的，以及 step 交出工作的另一個 skill。
  - SKILL.md 的 Step 3 表與 README 把那個 skill 的 `SKILL.md` 也交給 check 4。
  - 3 份 twin 照 chinese run 261119.34 到 261119.36 改；CHANGES.md 那一條加一句。
- Step 3
  - `scan_skill.py` 加 `QUOTED`：引號裡寫成 title case 的 term 是另一份文件的標題，不算 use 也不算 variant。
  - common 的 25 個 skill 的 variant 由 25 個變成 23 個。
  - 判準 4.3 與 SKILL.md 的 Step 2 各加一句，twin 照 chinese run 261119.37 與 261119.38 改；CHANGES.md 不加，只少了一個誤報。
- Step 4
  - `scan_skill.py` 加 `script_step_references()`，列出寫出 `Step N` 的 script 與執行它的 step。
  - 11 個 skill 的 17 支 script 有 step 編號；抓到表 1 的例子，c4 的 `open_viewer.py`。
  - 新判準 1.19；twin 照 chinese run 261119.39 與 261119.40 改；CHANGES.md 加一條。
- Step 5
  - 判準 1.15：比對 Working Dir 行說的內容與 step、script 實際寫進去的檔；例子是 c4 的 `check.json`。
  - Step 3 表與 README 把整份 `SKILL.md` 與 step 執行的 script 交給判準 1.15。
  - 3 份 twin 照 chinese run 261119.41 到 261119.43 改；CHANGES.md 加一條。
- Step 6
  - `scan_skill.py` 的 `readme_content_in_skill_md` 多一種 `scripted rule`，改用成對的粗體。
  - `found` 由 54 項變成 76 項，多的 22 項在 10 個 skill。
  - 判準 1.11 與 4.7 跟著改；twin 照 chinese run 261119.45 與 261119.46 改；CHANGES.md 加一條。
- Step 7
  - `scan_skill.py` 加 `other_header_quotes()`，列出 README.md 之外有 header quote 的 Markdown 檔與每一項依賴的狀態。
  - 29 個檔有 header quote，5 個檔有不是 UNCHANGED 的依賴。
  - 判準 1.13 與 SKILL.md 的 Step 2 跟著改；twin 照 chinese run 261119.47 與 261119.48 改；CHANGES.md 加一條。
  - 寫 CHANGES.md 時發現它變成 0 byte，從 HEAD 還原後再加。
- Step 8
  - check-skill run 261119.4 以 6 個 check 重新檢查 c4、check-skill 與 gen-skill，共 30 個 entry（表 2）。
  - 表 1 的 7 個缺陷都沒有再出現。
  - 找到本 task 漏改的 6 處（表 3），以及新的 checker 缺陷。
  - c4 的 subagent 指出判準 1.4 的例子不準，查過屬實。
- 補改
  - 照使用者兩輪的回答補表 3 的 6 處：Dataflow、Step 3 表、判準 1.4 的例子、`configuration_lines` 的 `continuation`。
  - 3 份 twin 照 chinese run 261119.61 到 261119.63 改。
  - run 261119.8 只做 check 1、4、6：261119.4 的 6.1 與 6.2 不再出現；新報的問題中有 3 個缺口是本 task 留下的（表 4）。
- 補缺口
  - 照使用者兩輪的回答補表 4 的 3 個缺口：Dataflow 的 FOLLOWED 節點、Step 3 表的 check 4 與 check 1 列、Files Each Step Uses 拆成兩行。
  - 2 份 twin 照 chinese run 261119.68、261119.69 與 261119.72 改；CHANGES.md 不記。
  - run 261119.11 只做 check 6：261119.8 的 6.2 不再出現；新報的圖例漏了 check 3，已補上。
- 結案
  - 使用者決定結案；Status 改成完成，摘要表的列離開表 1 與表 2，表 3 改成 ✅。

#### 當天成果

- 狀態：完成——7 個缺陷都照表 5 改好，run 261119.4 重新檢查都沒有再出現；重新檢查找到的漏改（表 3）與缺口（表 4）也已補好，run 261119.8 與 261119.11 確認
- 7 個 checker 缺陷都照表 5 修好，每個缺陷一個 commit（`cfc998a` 到 `9c44d86`）：
  - checking-criteria.md 的判準 1.4、4.4、4.3、1.19、1.15、1.11 與 1.13。
  - `scan_skill.py` 的 `QUOTED`、`script_step_references()`、`scripted rule`、`other_header_quotes()` 與 `configuration_lines` 的 `continuation`。
  - check-skill 的 SKILL.md、README 與它們的 twin 跟著改；CHANGES.md 除了缺陷 3 都有記錄。
- 重新檢查找到的漏改（表 3，`35a175e`）與缺口（表 4，`f28d417`）都補好。
- check-skill run 261119.4、261119.8 與 261119.11 確認表 1 的缺陷不再出現；結案是 `8eaaccc`。

### 2026-11-27

#### 當天摘要

- 改格式
  - 表號照表格在檔案中的位置重編，內文引用的表號跟著改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——7 個缺陷都照表 5 改好，run 261119.4 重新檢查都沒有再出現；重新檢查找到的漏改（表 3）與缺口（表 4）也已補好，run 261119.8 與 261119.11 確認
