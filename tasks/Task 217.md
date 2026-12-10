# Task 217 - CONFIGURATION 的名字改用檔名：評估後修改

**Status**：
- 完成——common 與 archived 的 skill 裡，指向單一檔案的 `# CONFIGURATION` 名字與 glossary term 都改用檔名；規則、`scan_skill.py` 與 checking-criteria.md 都跟著改；check-skill run 261204.5 確認改名造成的 entry 都不見了。

**Goal**：
- 評估 `# CONFIGURATION` 指向單一檔案的行，名字改用檔名，例如 `- **DFD.md** — <路徑>` 取代 `- **DFD notation** — <路徑>`，並寫出建議。
  - 不是單一檔案的項目，例如 **Working Dir** 與 **Run record**，保留名字。
- 使用者看過評估、同意改法之後，修改 `SKILL-tmp.md`、gen-skill、check-skill 的規則與程式，再分批修改各 skill 與 twin。

**Raised**：
- 2026-12-04，Task 140 缺陷 1 的候選 (d)：使用者提議 CONFIGURATION 的名字直接寫檔名

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 140]] - 修正 check-skill run 261118.4 找到的 3 個 checker 缺陷 | 本 task 是它缺陷 1 的候選 (d)；它的 Step 1 等本 task 的結果。 |
| [[Task 139]] - check-skill 找出跨 skill 的 term 撞名 | 準則 4.8 比對 `# CONFIGURATION` 的名字，跳過只給路徑或連結的行；名字改成檔名後要重看它。 |
| [[Task 199]] - 修正共用 script 與檢查程式在 Task 175 試跑找到的問題 | `unused_terms` 也列出 `# CONFIGURATION` 定義、其他行都沒用的名字。 |

## 1. 背景

- [[Task 140]] 的缺陷 1：`# CONFIGURATION` 給一個檔取名字，例如 **DFD notation**，後文卻有時用名字、有時寫路徑或連結；check-skill 沒有規則判這算不算錯，每次靠 agent 自己判斷。
- 使用者提議第四種做法：名字直接寫檔名，後文寫檔名、連結或路徑都指同一個東西，就沒有該用名字還是路徑的問題。
- 使用者選擇先評估，看過評估再決定怎麼改，再分批改。

### 白話說明

每個 skill 的說明書有一節設定區，替會用到的檔取名字，例如把 DFD.md 叫做「DFD notation」。
後面的 step 提到它時，有時用這個名字，有時直接寫檔名或路徑，檢查工具不知道該不該算錯。
使用者提議乾脆讓名字就是檔名，寫法自然一致。
這個 task 先算出要改多少地方、會碰到哪些規則，給出建議；使用者同意後再分批改。
一句話：評估並改成「設定區的名字就是檔名」。

## 2. 結論

- `# CONFIGURATION` 裡指向單一檔案的行，以及 glossary 裡代表一個 script 或資料檔的 term，名字就是檔名，例如 **DFD.md**、**save_step.py**、**gate.py**；別的 skill 的 `SKILL.md` 帶 skill 目錄，例如 **chinese/SKILL.md**。
- 給多個檔、目錄、pattern 或檔的一部分的名字保留；檔名會和同一個 skill 的另一個檔撞名、名字是 role 或 component、或 rule doc 與 script 訊息也用這個名字時，也保留。
- gen-skill Step 3 照這個規則寫，checking-criteria.md 1.3 判它；`scan_skill.py` 的 `cross_skill_terms` 與 `literal_uses` 跳過名字是檔名的 term。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 各 skill 的 `# CONFIGURATION` 有幾行指向單一檔案，後文用了幾次名字。
- ✅ `SKILL-tmp.md` 定義、多個 skill 共用的名字。
- ✅ 和現有規則與程式的關係：準則 4.3、4.8、`unused_terms`、`lint_skill.py`、`scan_skill.py`、gen-skill Step 3。

### 收集的資料

- 18 個 skill 的 `# CONFIGURATION` 共有 176 行 `- **名字** — 值`：101 行指向單一檔案，75 行不是，例如 **Run record** 16 行、**Working Dir** 11 行。
  - 101 行裡，沒有一行的名字已經是檔名。
  - 後文以粗體用這 101 個名字共 421 次；以 check-skill、compile-skill、gen-rsdc-app 與 imp-app 最多，見表 1。
  - 有些名字後文一次都沒用到粗體，例如 gen-skill 的 **DFD notation**、**Types of data** 與 **skill-writing rules**：這正是 [[Task 140]] 缺陷 1 的寫法，改成檔名後自然一致。
- 同一個檔在不同 skill 取了不同名字，見表 2：例如 `ste-custom.md` 是 **project rules** 也是 **project-approved words**，`md-style.md` 是 **MD style rules** 也是 **Markdown style rules**；改用檔名就統一了。
- 檔名不能直接當名字的情形：指向另一個 skill 的行都是 `SKILL.md`，例如 **chinese skill**、**c4 skill**、**playwright-cli**、**Skill Source**，同名會分不出來；要另訂寫法，例如 skill 的名字或 `chinese/SKILL.md`。
- template 的名字：`SKILL-tmp.md` 的 **Step saver** 在 14 個 skill 的 `# CONFIGURATION` 裡；`lint_skill.py` 的規則 14、15 與 `scan_skill.py` 的 `STEP_SAVER_NAME` 已經同時認 `save_step.py` 與 step saver，改名不會讓它們失效。
- 要跟著改的規則與程式：
  - `scan_skill.py` 第 266–267 行：`# CONFIGURATION` 開頭是路徑或連結的行算給值，不算定義；名字變成檔名後，這條要改成也放過「名字就是檔名」的行，準則 4.8 才不會把兩個 skill 都寫 `DFD.md` 當成撞名。
  - `scan_skill.py` 第 1367 行起：以粗體名字找出「執行某個 script 的 step」，名字變成 `**save_step.py**` 時要能對上。
  - checking-criteria.md 準則 4.3（glossary placement）與 `unused_terms` 的說明，要寫明名字就是檔名的行怎麼判。
  - gen-skill Step 3 寫 `# CONFIGURATION` 的說明：`- **<name>** — <path>`，「use the bold name in those steps」。
  - `SKILL-tmp.md` 的 `{TOOL_1}` 行，以及它的 twin。
- 建議：可行，而且解決 [[Task 140]] 缺陷 1、也統一了表 2 的不同名字；但指向 `SKILL.md` 的行要另訂寫法，**Step saver** 要一起決定。
  量大，照使用者的選擇先改 template、gen-skill 與 check-skill，再分 4 批左右改 18 個 skill。

**表 1：各 skill 指向單一檔案的 `# CONFIGURATION` 行與後文的粗體用法**

| Skill | 行數 | 粗體用法 |
| --- | --- | --- |
| check-skill | 15 | 63 |
| gen-rsdc-skill | 12 | 37 |
| asd-ste | 12 | 27 |
| reduce-md | 8 | 10 |
| gen-skill | 8 | 15 |
| gen-rsdc-app | 8 | 58 |
| check-rsdc | 7 | 35 |
| compile-skill | 5 | 66 |
| check-md-deps | 5 | 14 |
| c4 | 5 | 24 |
| imp-app | 3 | 47 |
| write-topic | 2 | 4 |
| write-note | 2 | 7 |
| chinese | 2 | 12 |
| write-note-new-files | 2 | 1 |
| reformat-md | 2 | 1 |
| clean-checkpoints | 2 | 0 |
| build-bundle | 1 | 0 |

**表 2：同一個檔在不同 skill 的不同名字**

| 檔 | 名字 |
| --- | --- |
| `ste-rules.md` | STE rules、STE rules digest |
| `ste-custom.md` | project rules、project-approved words |
| `depends_on.py` | Dependency Checker、dependency checker |
| `save_step.py` | Step saver、step saver |
| `make_review.py` | Review Builder、review builder |
| `md-style.md` | MD style rules、Markdown style rules |
| `RSDC-Standard.md` | RSDC Standard、RSDC standard |
| `SKILL.md` | Skill Source、c4 skill、chinese skill、playwright-cli |

### 要問使用者的問題

- ✅ 照評估的建議改嗎；改的話，指向 `SKILL.md` 的行用什麼名字。
- ✅ **Step saver** 要不要也改成 `save_step.py`。
- ✅ 同一個檔在不同 skill 取了不同名字時，是否一起統一。
- ✅ 分幾批、每批哪幾個 skill。

### 使用者的回答

- 獨立 task；[[Task 140]] 的 Step 1 依賴本 task。
- 評估後直接改，但改之前先停下來，使用者看過評估再問改法。
- 評估涵蓋影響清單、template 的名字、與現有規則的關係；不是單一檔案的項目保留名字。
- 先改 `SKILL-tmp.md`、gen-skill 與 check-skill，再每批 4 到 5 個 skill，每批一個 commit，twin 由 chinese skill 一起改。
- 指向別的 skill 的 `SKILL.md` 時，名字帶 skill 目錄，例如 `c4/SKILL.md`、`chinese/SKILL.md`。
- **Step saver** 改成 `save_step.py`。
- 同一個檔在不同 skill 的不同名字，正文全部改成檔名，不留舊名。
- 正文用粗體寫檔名，例如 **DFD.md**，跟現在的 term 寫法一樣。
- `scan_skill.py` 的 criterion 4.8 與 step-script 比對、checking-criteria 4.3、`unused_terms` 放在第一批一起改。
- 每批改完，對改過的 skill 跑 `run_skill_checks.py`，沒有 `[FAIL]` 就 commit；全部做完，再對幾個代表的 skill 跑 `/check-skill`。
- 有 twin 的檔，同一批用 chinese skill 一起改、一起 commit。
- 第一批做完停一次，使用者看過寫法，其餘的批次連續做。
- run 261204.4 之後的 8 題：漏改的兩處直接修；criterion 1.3 加例外，名字會和同一個 skill 的另一個檔撞名、或是一個 role 或 component 的名字時保留，imp-dodo-ctl 的 **app config** 算例外；imp-app 在 step 裡改寫成「用程式 `playwright-cli`」；checking-criteria.md 的舊例子改成檔名；`scan_skill.py` 的兩處雜訊在本 task 修；其餘 23 個 entry 在本 task 之前就有，不在本 task 修；修完對 imp-app 與 c4 重跑 check 1 與 4，每項一個 commit，做完結案。
- 收尾的 8 題：reduce-md 的 line list、review page、status file 改成檔名；imp-app 只在 glossary 的工具名字也改；其他 skill 只在 glossary、指向單一檔案的名字，掃遍 common 一起改，gen-skill 與 checking-criteria 的規則跟著擴大；checking-criteria 4.3 的例子換成現存的；archived 的 skill 也改，twin 由 chinese 一起改；`/check-skill` 對 gen-skill、c4 與 imp-app 只跑 check 1 與 4；每一項一個 commit，不停下來問。

## 4. 要做的

- ✅ Step 1 - 評估：收集影響清單、template 的名字、與現有規則和程式的關係，寫出建議。
- ✅ Step 2 - 使用者看過評估，問改法。
- ✅ Step 3 - 改 `SKILL-tmp.md`、gen-skill 與 check-skill 的規則和程式，連同檢查工具，twin 由 chinese skill 一起改，並 commit；做完停一次，使用者看過寫法。
- ✅ Step 4 - 每批 4 到 5 個 skill，改它們的 `# CONFIGURATION`、後文與 twin，每批一個 commit。

- ✅ Step 5 - 問使用者留下的問題：reduce-md 只在 glossary 定義的 Working Dir 資料檔、imp-app 只在 glossary 的工具名字、checking-criteria 4.3 以 c4 舊 term 為例的句子、archived 的 skill。
- ✅ Step 6 - 擴大規則：gen-skill Step 3 與 checking-criteria.md 寫明 glossary 裡指向單一個 script 或資料檔的名字也用檔名；twin 由 chinese skill 一起改；commit。
- ✅ Step 7 - 掃遍 common 的 skill，把 glossary 裡指向單一檔案的名字改成檔名，包括 reduce-md 的資料檔與 imp-app 的工具名字；每個 skill 一個 commit。
- ✅ Step 8 - checking-criteria.md 4.3 的例子換成現存的例子，連同 twin 與 `scan_skill.py` 的註解；commit。
- ✅ Step 9 - archived 的 skill 也改用檔名，twin 由 chinese skill 一起改；commit。
- ✅ Step 10 - 對 gen-skill、c4 與 imp-app 跑 `/check-skill` 的 check 1 與 4。
- ✅ Step 11 - 修 run 261204.4 找到的改名問題：c4 的 README 重記 chinese/SKILL.md；imp-app 的「the Gate」與 **playwright-cli/SKILL.md** 的用法；criterion 1.3 與 gen-skill Step 3 加例外；checking-criteria.md 的舊例子；`scan_skill.py` 的 `literal_uses` 與 `cross_skill_terms` 跳過名字是檔名的 term；每項一個 commit。
- ✅ Step 12 - 對 imp-app 與 c4 重跑 `/check-skill` 的 check 1 與 4，然後結案。

## 5. 驗證

- 每個 skill 的 `# CONFIGURATION` 指向單一檔案的行，名字都是檔名；`run_skill_checks.py` 對每個改過的 skill 沒有 `[FAIL]`。
- check-skill 的規則寫明這種名字怎麼判；`/check-skill gen-skill` 不再為 **DFD notation** 這類寫法靠 agent 判斷。
- 改過的 twin，`check_parity.py` 都是 0 failure。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-04

#### 當天摘要

- 開 task 並評估
  - 使用者在 [[Task 140]] 提出候選 (d)：名字直接寫檔名；問了兩輪 8 題，使用者選了開獨立 task、評估後直接改、先改 template 與 gen-skill 再分批。
  - 評估見「收集的資料」與表 1、表 2；之後問改法的兩輪 8 題，使用者都選了建議，回答記在「使用者的回答」。
- 第一批：template、gen-skill 與 check-skill，f7949b45
  - `SKILL-tmp.md` 的 `{TOOL_1}` 改成 `{TOOL_1_FILE}`，**Step saver** 改成 **save_step.py**；gen-skill Step 3 寫明名字用檔名、別的 skill 的 `SKILL.md` 帶 skill 目錄、多個檔或目錄的行保留名字。
  - checking-criteria.md：1.3 把同一個檔的別名列為 recommendation，4.1 把檔名當成 term 本身，4.8 不比較名字是檔名的行；`scan_skill.py` 的 `cross_skill_terms` 不列名字是檔名的行。
  - twin 由 chinese runs 改，parity 都是 0 failure；`run_skill_checks.py` 沒有 `[FAIL]`；CHANGES.md 加 2026-12-04 的條目。
- 其餘批次：common 的其他 skill
  - 三批由 subagent 平行改，chinese 那批最後單獨改，每批由本 session 檢查、commit：71373ac9、dcacc234、3fe1b125、a4ac18aa，imp-dodo-ctl 是 6e8b16c1。
  - 指向目錄、pattern、多個檔或檔的一部分的名字保留，例如 **Working Dir**、**Run record**、**Compiled Script**；一般文字的 "the chinese skill" 也保留。
  - 兩次 commit 被 hook 擋下：一行 `No change:` 指到目錄；gen-rsdc-skill 的 Step 2 標題太長，改成「Check RSDC-Skill-System-tmp.md」。
  - twin 由 chinese runs 261204.1 到 261204.25 改，parity 都是 0 failure。
- 問收尾的做法
  - 問了兩輪 8 題，回答記在「使用者的回答」；使用者對 imp-app 的工具名字與 archived 的 skill 選了改，不是建議的保留。
- 收尾：Step 6 到 Step 12
  - Step 6 到 Step 9：glossary 裡代表一個 script 或資料檔的 term 也用檔名，reduce-md、gen-rsdc-app、imp-app、imp-dodo-ctl 跟著改，4.3 的例子改寫，archived 的 7 個 skill 也改；8cee1959、971b9ca6、e82089c6、fec9db73、7b214705、2a4a574a、592698ac。
  - Step 10：check-skill run 261204.4 找到 4 個改名造成的 entry，c4 1.11、imp-app 1.1、4.1 與 4.2，以及 4 個 checker 缺陷。
  - Step 11：c4 的 README 重記 chinese/SKILL.md，ef3b132c；imp-app 改「the Gate」與 `playwright-cli`，19cfe9ec；1.3 與 gen-skill Step 3 加例外，0a5ee7ae；漏掉的 ask-note 與 check-wiki-doc，93d80688、6ce4ff92；`scan_skill.py` 的雜訊，b1592ec4。
  - Step 12：check-skill run 261204.5 確認 c4 1.11、imp-app 4.1 與 4.2 不見了，imp-app 1.1 的 **lifecycle record** 由例外的新情況蓋住，1473b8ab；check-md-deps 重記 check-wiki-doc/SKILL.md，a9547595。
  - **skill config**、**app config**、**lifecycle record** 等名字有原因保留，寫進例外；其餘的 entry 在本 task 之前就有，留給之後的 check-skill run。

#### 當天成果

- 狀態：完成——common 與 archived 的 skill 裡，指向單一檔案的 `# CONFIGURATION` 名字與 glossary term 都改用檔名；規則、`scan_skill.py` 與 checking-criteria.md 都跟著改；check-skill run 261204.5 確認改名造成的 entry 都不見了。
- commit：結案是當天最後一個 task 217 的 commit；commit 只在本機。
