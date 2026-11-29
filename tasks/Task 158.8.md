# Task 158.8 - chinese 與 keep-English 的檢查

**Status**：
- 完成——`check_parity.py` 多了 `>-`、半形標點與中文字之間斷行三項檢查，inline code 改單向計數，並有 test script；`check_rsdc.py` 的規則 9 也改單向；commit-msg 有規則 15，規則 12 帶 `--keep`；`check_tasks.py` 與 `check_chores.py` 也查中文 template；gen-rsdc-app 與 imp-app 以 `run step 3` 改 twin 的 WARN；AGENTS-tmp 與 chinese 的規則指向這些檢查。

**Goal**：
- 把 `audit_keep_english.py` 加進 chinese 的 Step 3；`check_parity.py` 加查 BOM、全形標點、中英空格與 frontmatter。
  - 每條規則的 md 縮成一行指向檢查；檢查擋下錯時，錯誤訊息寫出違反哪一條、在哪一行、怎麼改。

**Raised**：
- 2026-11-27，[[Task 158]] 盤點規則並排出優先順序之後，使用者選了這一項。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 176]] - hook 的規則 1 接受 agencies 的 chore，pull-forge 的 template 寫 step | 它改了 `pull-forge-tmp.md` 的兩處「步驟」：SkillsGestalt 沒有檢查掃 template 的 keep-English 譯法，要複製到 Forge 之後，才被 `check_chores.py` 的規則 19 擋下。 |
| [[Task 158.15]] - hook 擋下沒有 chinese run record 的 twin 變更 | 它的 commit-msg 規則 13 擋下沒有 chinese run 的 twin 變更，表 1 第二列的 twin 那一半已做到。 |
| [[Task 158.14]] - check_rsdc.py 現有的檢查加上編號，寫進 rule doc 與 test | 它的 `--tw` 規則 6 到 13 已逐行比對 RSDC pair 的標題、編號與 keep-English，表 1 的 imp-app 列已做到一部分。 |

## 1. 背景

- 這一項的規則與評估來自 [rule-inventory.md](../dashboard/rule-inventory.md) 的表 10；[[Task 158]] 的結論寫了怎麼排序。
- 共 7 條規則，找得到的犯錯共 6 次：

**表 1：要處理的規則**

| 規則在哪裡 | 規則 | 怎麼做 | 犯過幾次 |
| --- | --- | --- | --- |
| `AGENTS-tmp.md` L74–77 | 改 skill 之前先讀它的 `README.md` 和 `skill-writing.md`，同一個 run 做完「When the Skill Is Changed」並跑它的 checks | 只留 AGENTS-tmp.md 一份，拆成三部分（同 [[Task 158.2]]）：「一起改」由 [[Task 158.1]] 的 `check_change_tree.py` 在 [[Task 158.6]] 的 commit-msg hook 檢查；「跑 checks」（depends_on.py check、check_parity.py 等）由 [[Task 158.5]] 的 `run_skill_checks.py` 做；「先讀 README」留在文字裡 | 3 |
| `AGENTS-tmp.md` L106–111 | 改英文檔時，同一個 run 用 chinese skill 改 `-tw.md` twin | git pre-commit hook：staged 的英文檔有 -tw.md 而 twin 沒 staged、或 check_parity.py FAIL 就擋 | 0 |
| `chinese/SKILL.md` L91–100 | kept-English span 不翻；template 的共用行照抄 template twin；glossary term 指定義時保持英文 | audit_keep_english.py 已檢查 kept-English；加進 chinese 的 Step 3 與 pre-commit hook，template 共用行由 SKILL-tmp-tw.md 比對 | 3 |
| `chinese/SKILL.md` L102–109 | frontmatter 只翻 `description`，寫成 `>-` folded scalar 並用 `yaml.safe_load` 驗證；無 frontmatter 時逐行對應，不在兩個中文字之間斷行 | 在 chinese 的 parity check 加一項：用 yaml.safe_load 驗 frontmatter、比對逐行對應 | 0 |
| `chinese/SKILL.md` L113–123 | bold 要能渲染；UTF-8 無 BOM，不經 PowerShell 雙引號 echo；標點跟隨 span 的語言（全形、`——`）；中英之間空一格 | 在 chinese 的 parity check 加一項：BOM、半形標點、中英空格；md 只留一行 | 0 |
| `imp-app/SKILL.md` L192–196 | RSDC 與 wireframe 的 twin 在同一次 run 裡一起改、編號相同；twin 的 heading 與檔名、key、term 都保留英文 | check_rsdc.py 比對 RSDC 與 twin 的編號；pre-commit hook 擋只改一邊；報 FAIL 還是 WARN，跟 [[Task 158.7]] 的那一題一起決定；keep-English 由 audit_keep_english.py 查 | 0 |
| `chinese/README.md` L225 | 在系統暫存目錄手動測一次：沒有 twin 時是 `FULL`，改一行後是 `INCREMENTAL`，Step 3 沒有 `[FAIL]` | 寫 test_chinese.py：在暫存目錄 assert 沒有 twin 時為 FULL、改一行後為 INCREMENTAL、check_parity.py 沒有 FAIL。 | 0 |

- 「怎麼做」是 [[Task 158]] Step 3 的評估，動手前要再確認。
- 表 1 有兩列已有一部分由別的 task 做到：
  - `AGENTS-tmp.md` L106–111：twin 改了卻沒有 chinese run，由 commit-msg 的規則 13 擋下（[[Task 158.15]]）；skill 目錄裡的 twin 由 hook 的規則 12 跑 `check_parity.py`（[[Task 158.5]]）。
    剩下的是 skill 以外的檔：英文改了、twin 沒改。
  - `imp-app/SKILL.md` L192–196：RSDC pair 逐行、標題與編號、keep-English 由 `check_rsdc.py --tw` 的規則 7、8 與 12 查（[[Task 158.14]]）。
    剩下的是兩邊在同一次 run 裡改，以及 wireframe pair。

## 2. 結論

- 做到的：
  - chinese 的 `check_parity.py`：`description` 不是 `>-` 是 FAIL；半形標點緊貼中文字、段落內兩個中文字之間斷行是 WARN；inline code 改單向計數；新的 `test_check_parity.py` 有 13 個 case。
  - `check_rsdc.py --tw` 的規則 9：inline code 也改單向計數。
  - commit-msg 的規則 15：skill 以外的英文檔暫存而 twin 沒暫存是 WARN，`No twin change:` 行豁免；暫存的 twin 跑 `check_parity.py --keep`，FAIL 擋下；`run_skill_checks.py` 的規則 2 帶 `--keep`。
  - `check_tasks.py` 的規則 17 與 `check_chores.py` 的規則 19 也查中文 template。
  - gen-rsdc-app 與 imp-app：twin 的 `[WARN]` 用 `/chinese <英文> run step 3` 就地修正。
  - AGENTS-tmp 的 twins 一節指向 hook 的規則 12、13 與 15；chinese 的 MUST FOLLOW 縮短說明，指向 Step 3 的檢查；CHANGES.md 有五則。
- 沒做的：
  - 第 1 列：「先讀 README」只能留在文字，AGENTS-tmp L74–79 已在 [[Task 158.2]] 指向規則 4 與 12。
  - 第 3 列：`audit_keep_english.py` 不加進 chinese 的 Step 3，Step 3 的 `--keep` 已是同一個搜尋。
  - 新的 WARN 今天只有 `SkillCompiler-RSDC-tw.md` L803 一處斷行，與 7 份 skill twin 原有的 WARN，留給下次改這些檔的 run。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每條規則的原文，以及現有的 script 已經查了什麼。
- ✅ 改了之後會影響哪些 skill、rule doc、twin 與 Forge。
- ✅ `templates/` 的中文 template 現在有幾處 keep-English 會擋下的譯法，在哪些檔（[[Task 176]]）。

### 收集的資料

- 一個 subagent 唯讀收集：`git ls-files '*-tw.md'` 共 69 組 pair，每組跑 `check_parity.py --keep`：0 FAIL；有 WARN 的 8 份，其中 117 行是 `tw-keep-english-tw.md` 自己的譯法表，其餘 13 行是 11 行 glossary term 沒加粗、1 行 `checking-criteria-tw.md` 的「規則檔」、1 行 `imp-home/SKILL-tw.md`。
- 表 1 的行號已經移動：AGENTS-tmp L74–79 與 L111–119，chinese `SKILL.md` L92–102、L104–111、L115–125，imp-app L197–205，chinese README L251。
- 每一列今天的狀態：
  - 第 1 列：一起改由 hook 的規則 4（`check_change_tree.py`，WARN）查，跑 checks 由規則 12 查；「先讀 README」只能留在文字。
  - 第 2 列：skill 以外的 twin 26 份（scripts 9、rules 7、references 6、templates 2、hooks 1、根目錄 1），commit 時沒有檢查；最近 400 個 commit 裡，這些英文檔改了 170 次，twin 沒一起改的 0 次；規則 12 跑 `check_parity.py` 時沒帶 `--keep`（`run_skill_checks.py` L159）。
  - 第 3 列：`check_parity.py --keep` 已做 `audit_keep_english.py` 的同一個搜尋；SKILL.md 有 frontmatter，不比 shared line。
  - 第 4 列：沒查 description 是不是 `>-`；兩個中文字之間斷行今天 1 處（`SkillCompiler-RSDC-tw.md:803`）。
  - 第 5 列：BOM 是 FAIL、bold 與中英空格是 WARN；半形標點緊鄰中文字今天實際 0 處（143 處都在 `tw-keep-english-tw.md` 的逗號清單），單一的 `—` 去掉 label 分隔後約 0 處；與 [[Task 158.10]] 不重疊，只有 hook 規則的編號要協調。
  - 第 6 列：RSDC pair 由 `check_rsdc.py --tw` 的規則 6 到 13 查；wireframe pair 由 `check_parity.py` 查；同一次 run 改兩邊沒有檢查。
  - 第 7 列：chinese 沒有任何 test script。
- 另外三項：
  - `templates/` 的 13 份 `.md` 用 `renderings()` 掃：0 處（[[Task 176]] 已修好 `pull-forge-tmp.md`）。
  - inline-code 改用個數重算 69 組：7 份 twin、11 處不同，全是 twin 比英文多，英文比 twin 多的 0 處；`check_rsdc.py` 用 `Counter` 兩向比。
  - twin 的 `[WARN]` 整份重建：因為 twin 還沒 commit，`diff_md.py` L219 給 FULL；gen-rsdc-app L373–375 與 imp-app L945–947 寫著刪掉 twin 重建。

### 要問使用者的問題

- ✅ 表 1 的每一條要不要做、怎麼做；擋下用 FAIL 還是 WARN。
- ✅ `AGENTS-tmp.md` L106–111 那一列，英文檔改了、`-tw.md` 沒改：
  - 報 FAIL 還是 WARN：與 [[Task 158.7]] 的那一題相同；[[Task 158.1]] 選了 WARN，因為英文只改一個錯字時，twin 可能不用改。
  - 會不會重複報：`SKILL.md` 與 `SKILL-tw.md` 也在 README 的相依樹裡，只改英文時，這個檢查與 `check_change_tree.py` 各報一次；這個檢查要不要跳過樹裡已有的 pair，或說好由誰報。
  - 這個檢查管得比 `check_change_tree.py` 廣：rules、references 與 templates 的 twin 不在 README 的樹裡。
  - 已定（[[Task 158.5]]）：skill 目錄裡的 twin 由 hook 的規則 12 執行 `check_parity.py`，FAIL 擋下 commit；本 task 只管 skill 以外的 twin，例如 `rules/`、`references/` 與 `templates/`。
  - 已定（[[Task 158.15]]）：twin 改了卻沒有 chinese run，由 commit-msg 的規則 13 擋下；本 task 只管英文改了而 twin 沒改。

- ✅ `templates/` 的中文 template（例如 `Task-tmp.md` 與 `templates/forge/` 的 chore template）要不要也查 keep-English 的譯法（[[Task 176]]）：
  - 現在沒有檢查掃它們；它們被複製成 task 或 chore 之後，才由 `check_tasks.py` 或 `check_chores.py` 的規則 19 擋下。
  - 報 FAIL 還是 WARN。
  - 放在哪裡：`audit_keep_english.py`、`check_chores.py`，或 hook 在 commit 改到 template 時執行。

### 使用者的回答

- 分三輪問了 12 題，每一題都選了建議的做法，見表 2。

**表 2：每一項的決定**

| 項目 | 決定 | 在哪個 step |
| --- | --- | --- |
| 第 1 列 | 不加檢查；AGENTS-tmp L74–79 縮成指向 hook 的規則 4 與 12 | Step 7 |
| 第 2 列 | pre-commit 新規則：`X.md` staged、`X-tw.md` 沒 staged 報 WARN，`No change:` 行豁免；skill 以外的 twin staged 時跑 `check_parity.py --keep`，FAIL 擋下；skill 目錄跳過，不重複報 | Step 4 |
| `--keep` | 規則 12 的 `run_skill_checks.py` 呼叫 `check_parity.py` 時帶 `--keep`，仍是 WARN | Step 4 |
| 第 3 列 | 不把 `audit_keep_english.py` 加進 chinese 的 Step 3，由 hook 帶 `--keep` 涵蓋 | — |
| 第 4 列 | `check_parity.py` 加兩項：description 不是 `>-` 報 FAIL（`SKILL-tmp-tw.md` 豁免），段落內兩個中文字之間斷行報 WARN | Step 2 |
| 第 5 列 | `check_parity.py` 加 WARN：半形標點緊鄰中文字；table cell 的逗號清單與 label 分隔 ` — ` 豁免 | Step 2 |
| 第 6 列 | 第 2 列的新規則也套用到 `experiment/` 與 app 的 docs，報 WARN | Step 4 |
| 第 7 列 | chinese 的 `scripts/` 加 test script：FULL 再 INCREMENTAL、parity exit 0，並給第 4、5 列與 inline-code 的對錯例子；README L251 縮成一行 | Step 2 |
| templates | `check_chores.py` 也掃 `templates/forge/chores/*-tmp.md`，`check_tasks.py` 也掃 `Task-tmp.md` 等，用同一個 `renderings()`，FAIL | Step 5 |
| inline-code | `check_parity.py` 改成單向個數：twin 少於英文才 FAIL；`check_rsdc.py` 的同一條規則也改單向 | Step 2、Step 3 |
| twin 的 WARN | gen-rsdc-app 與 imp-app 改用 `/chinese <English> run step 3` 就地改，不刪 twin | Step 6 |

- rule doc 與 rule script 保持一致：每條規則一個編號，script 印出的編號與 rule doc 的標題一一對上；每條規則的對錯例子寫進 rule doc，跑 rule script 驗證（[[Task 158]]）。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
- ✅ Step 2 - chinese 的 `check_parity.py`（第 4、5、7 列與 inline-code）：`>-`、中文字之間斷行、半形標點、單向個數；新的 test script；chinese 的 SKILL pair 與 README pair 照 When the Skill Is Changed 改。
- ✅ Step 3 - `check_rsdc.py` 的 inline-code 規則改單向：`check_rsdc.md` 與 twin、`test_check_rsdc.py`。
- ✅ Step 4 - hook 的新規則與 `--keep`（第 2、6 列）：編號先與 [[Task 158.10]] 說好；`hooks.py`、`hooks.md` 與 twin、`test_hooks.py`；`run_skill_checks.py` 與 rule doc pair、test。
- ✅ Step 5 - template 的 keep-English 掃描：`check_chores.py`、`check_tasks.py` 與它們的 rule doc pair、test。
- ✅ Step 6 - gen-rsdc-app 與 imp-app 的 SKILL pair 與 README pair：twin 的 WARN 改用 `run step 3`。
- ✅ Step 7 - 文字縮短：AGENTS-tmp 的 L74–79 與 L111–119 指向 hook 的規則，`gen_config.py` 重產 AGENTS.md；chinese `SKILL.md` 的對應規則縮成指向 `check_parity.py`；CHANGES.md 加一則。

## 5. 驗證

- ✅ 每條做了的規則：寫錯的例子被擋下，錯誤訊息寫出修法；寫對的例子通過：`test_check_parity.py` 13 個、`test_check_rsdc.py` 63 個、`test_hooks.py` 50 個、`test_run_skill_checks.py` 24 個、`test_check_tasks.py` 46 個、`test_check_chores.py` 24 個都通過。
- ✅ repo 現有的檔都通過新的檢查，或列出要修的檔：69 組 pair 0 FAIL，WARN 列在「結論」；兩條 template 掃描今天 PASS。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-27

#### 當天摘要

- 提出
  - [[Task 158]] 的 Step 5 開出這個 sub task；背景的表 1 列出 7 條規則與 Step 3 的評估。
- 收到 [[Task 158.1]] 的 check_change_tree.py
  - 表 1 的 `AGENTS-tmp.md` L74–77 那一列拆成三部分，各由 [[Task 158.1]]、[[Task 158.5]] 與文字負責。
  - imp-app 那一列的 FAIL 或 WARN 跟 [[Task 158.7]] 一起決定；加一題：英文改了、twin 沒改，報 FAIL 還是 WARN，怎麼不重複報。
- 收到 [[Task 174]] 的一點
  - `check_parity.py` 改成比 inline-code span 的個數、再掃一次現有的 twin，交給本 task。
- 收到 [[Task 161.4]] 的一點
  - twin 的 `[WARN]` 也整份重建代價很高，使用者決定交給本 task 找較小的改法。

#### 當天成果

- 狀態：尚未開始——[[Task 158]] 的 Step 5 開出，還沒開始收集資料。
- 背景的表 1 與「要問使用者的問題」收了 [[Task 158.1]]、[[Task 174]] 與 [[Task 161.4]] 交來的事。

### 2026-11-28

#### 當天摘要

- 收到 [[Task 158.5]] 的一點
  - hook 的規則 12 在 commit 改到 skill 的檔時，對那個 skill 執行 `run_skill_checks.py --index --skip 3,6`，skill 目錄裡的 twin 由它報。
  - 「要問使用者的問題」的第二題記下：本 task 只管 skill 以外的 twin。
- 收到 [[Task 176]] 的一點
  - `pull-forge-tmp.md` 的兩處「步驟」在 SkillsGestalt 沒有檢查先找到，要複製到 Forge 之後才被 `check_chores.py` 的規則 19 擋下。
  - Related 加 [[Task 176]]；「要收集的資料」加一項，掃 `templates/` 的中文 template；「要問使用者的問題」加一題，`templates/` 要不要查、FAIL 或 WARN、放在哪裡。

#### 當天成果

- 狀態：尚未開始——[[Task 158]] 的 Step 5 開出，還沒開始收集資料。
- 收了 [[Task 158.5]] 與 [[Task 176]] 交來的事。

### 2026-11-29

#### 當天摘要

- 收到 [[Task 158.15]] 與 [[Task 158.14]] 的一點
  - 背景記下表 1 第二列與 imp-app 列已做到與剩下的部分；Related 加這兩個 task；第二題加一個「已定」子項。
- Step 1 收集資料與問使用者
  - 一個 subagent 唯讀收集表 1 的 7 列與另外三項，對 69 組 pair 跑 `check_parity.py`。
  - 分三輪問了使用者 12 題，寫成表 2 與 Step 2 到 7。
- Step 2 與 3：parity 的新檢查
  - `check_parity.py` 加 `>-`、半形標點、中文字之間斷行與 inline code 單向計數，新的 test script 13 個 case；`check_rsdc.py` 的規則 9 也改單向。
  - twin 都經 chinese 的 run，INCREMENTAL；CHANGES.md 的舊行照 md-style 的規則 1 拆成一句一行，字沒改。
- Step 4 與 5：hook 與 template
  - commit-msg 的規則 15 與 `No twin change:` 行，規則 12 帶 `--keep`；`test_hooks.py` 兩個因 Step 2 失敗的 case 改好，50 個都通過。
  - `check_tasks.py` 與 `check_chores.py` 也查中文 template，把「步驟」暫時放回 `pull-forge-tmp.md` 時被擋下。
- Step 6 與 7：skill 與文字
  - gen-rsdc-app 與 imp-app 以 `run step 3` 改 twin 的 WARN。
  - AGENTS-tmp 的 twins 一節指向 hook 的規則，chinese 的 MUST FOLLOW 指向 Step 3 的檢查，`gen_config.py` 重產 AGENTS.md。

#### 當天成果

- 狀態：完成——`check_parity.py` 多了 `>-`、半形標點與中文字之間斷行三項檢查，inline code 改單向計數，並有 test script；`check_rsdc.py` 的規則 9 也改單向；commit-msg 有規則 15，規則 12 帶 `--keep`；`check_tasks.py` 與 `check_chores.py` 也查中文 template；gen-rsdc-app 與 imp-app 以 `run step 3` 改 twin 的 WARN；AGENTS-tmp 與 chinese 的規則指向這些檢查。
- commit 只在本機。
