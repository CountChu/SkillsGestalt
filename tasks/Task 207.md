# Task 207 - 修正 check-skill run 261202.3 與 Task 206 找到的 6 個 checker 缺陷

**Status**：
- 完成——表 1 的 6 個缺陷都修好；試跑另找到的 3 個 checker 缺陷交給 [[Task 223]]。

**Goal**：
- 表 1 的每一個缺陷都決定改不改，要改的就改。
  - 改 check-skill 時照它 README 的 When the Skill Is Changed，改完以 clean-checkpoints 的舊版試跑，確認找得到這兩類問題。

**Raised**：
- 2026-12-02，[[Task 202]] Step 3 與 Step 4 的 check-skill run 261202.3 與 261202.4 找到，使用者決定另開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 202]] - 修正 clean-checkpoints 在 check-skill run 261201.3 的既有 finding | 它 Step 3 的 check-skill run 261202.3 找到表 1，finding 4.1 與 6.1 由它的 Step 4 修。 |
| [[Task 140]] - 修正 check-skill run 261118.4 找到的 3 個 checker 缺陷 | 也是 check-skill 的 checker 缺陷。 |
| [[Task 206]] - 修正 gen-rsdc-app 在 check-skill run 261202.1 的 finding | 它表 2 的 checker defect 是本 task 表 1 的第 4 項。 |
| [[Task 214]] - 修正 check-skill 的 checker 缺陷、save_step.py 的 run 檢查，與 imp-app、c4 實跑找到的問題 | 也是 check-skill 的 checker 缺陷，改過 `scan_skill.py`。 |
| [[Task 216]] - 修正 check-skill run 261203.4 到 261203.6 找到的 3 個 checker 誤判與 2 個 criterion 空白 | 它讓 `script_step_references` 略過另一份文件的 Step N，與表 1 第 5 項相近。 |
| [[Task 217]] - CONFIGURATION 的名字改用檔名：評估後修改 | 它改了 CONFIGURATION 的名字與 criterion 4.8，與表 1 第 1、6 項有關。 |
| [[Task 222]] - 修正 imp-dodo-ctl 在 check-skill run 261205.1 與 261205.2 的 RSDC finding | 表 1 第 6 項的試跑找到它的 finding。 |
| [[Task 223]] - 修正 Task 207 試跑找到的 3 個 checker 缺陷 | 表 1 第 5、6 項的試跑找到它的 3 個缺陷。 |

## 1. 背景

- check-skill run 261202.3 檢查 clean-checkpoints，有兩個 finding 是 AI 自己讀才找到，沒有 `scan_skill.py` 的 fact 支持。
- run 261201.3 檢查同一個 Dataflow 時判通過，漏了 6.1。
- run record 與 review page 在 `database/` 與 `checkpoints/`，git 不收，只在這台電腦。

**表 1：checker 缺陷**

| # | 位置 | 缺陷 | 漏掉或只靠人讀的 finding |
| --- | --- | --- | --- |
| 1 ✅ | `scan_skill.py` | 不記 `# CONFIGURATION` 定義的 term 在內文被寫成原始路徑的地方 | 4.1：clean-checkpoints 定義了 Checkpoints，4 行仍寫 `checkpoints\` |
| 2 ✅ | check 6 的 fact | 沒有 fact 找出指令用到 Run Number、但從 `step_0.yaml` 只有虛線或沒有箭頭的 step | 6.1：Step 1 到 Step 3 用 Run Number，圖上只有虛線或沒有箭頭 |
| 3 ✅ | check 5 的準則 | 沒有準則檢查指令參數的引號在各 shell 能否照原樣傳過去；asd-ste `SKILL.md` L423、L448、L565 與 clean-checkpoints `SKILL.md` L175–L176 的 `--json` 例子也用單引號包 JSON | run 261202.4 的 5.1：clean-checkpoints `SKILL.md` L175 的 `--json confirmed='[...]'` 在 Windows PowerShell 5.1 會丟掉內層雙引號 |
| 4 ✅ | `scan_skill.py` | 把 frontmatter 的用法也算成詞的用法，所以 body 沒用到的詞不在 `unused_terms` | [[Task 206]] 表 2：gen-rsdc-app 的 **python kernel** 只在 glossary 與 frontmatter 出現，`unused_terms` 是空的 |
| 5 ✅ | `scan_skill.py` 的 `forward_references` 與 lint rule 9 | 把「Step 5 of the **c4 skill**」這種另一個 skill 的 step 當成本 skill 後面的 step；本 skill 沒有那個 step 也照列 | [[Task 206]] 的 check-skill run 261202.5：gen-rsdc-app `SKILL.md` L254、L257 的兩個 rule 9 WARN 是誤報 |
| 6 ✅ | check 4 的 criterion 4.8 | facts 相同時，run 261202.7 漏判 **RSDC**，run 261202.8 才判出；準則的例子都只有兩個 skill，沒有提醒一個名稱在三個以上 skill 都有定義的情形 | [[Task 206]] 的 check-skill run 261202.8：gen-rsdc-app 的 **RSDC** 與 check-rsdc、gen-rsdc-skill 的定義種類不同 |

- 開 task 之後的變化（2026-12-04 核對，6 項都還在）：
  - 第 1 項：clean-checkpoints 的那 4 行已由 [[Task 202]] 改用 **Checkpoints**；[[Task 217]] 讓 CONFIGURATION 裡只指一個檔的名字改用檔名，這種名字的字面用法就是它本身，所以要找的只剩目錄或路徑這類 term。
  - 第 3 項：`save_step.md` 已經沒有單引號包 JSON 的例子，表 1 改列現在的 5 行。
  - 第 4 項：`scan_skill.py` 算一個詞有沒有用到時只略過 glossary，frontmatter 的行仍算。
  - 第 5 項：[[Task 216]] 讓 `script_step_references` 略過雙引號裡另一份文件的 Step N；`forward_references` 與 lint rule 9 仍只認得緊接在粗體名稱或 code span 之後的 Step N，「Step 5 of the **c4 skill**」仍會誤報。
  - 第 6 項：[[Task 217]] 改寫了 criterion 4.8，加上略過檔名的規則與例子，仍沒有提醒一個名字在三個以上 skill 都有定義的情形。

### 白話說明

check-skill 是檢查 skill 的 skill；它先用 script 收集事實（fact），再由 AI 依準則判斷。
表 1 的 6 個缺陷分成三類：script 少收集兩類事實（寫死的路徑、Dataflow 少畫的箭頭），只能靠 AI 剛好讀到；準則少了兩條（Windows 的引號、三個以上 skill 同名）；script 算錯或誤報兩種（只在 frontmatter 出現的詞、另一個 skill 的 Step N）。
這個 task 逐項決定改不改，要改的就改 script 或準則，再用 clean-checkpoints 的舊版試跑。
一句話：讓 check-skill 找得到以前只靠人讀才發現的問題，並少兩種誤報。

## 2. 結論

- 表 1 的 6 個缺陷都照使用者的決定修好，一項一個 step。

**表 2：6 個缺陷的修法**

| # | 修法 | commit | 試跑 |
| --- | --- | --- | --- |
| 1 | `scan_skill.py` 的 `terms_defined_in_configuration` 多了 `literals` 與 `literal_uses`；criterion 4.1 跟著改 | 72efa06c | 1e367c94^ 的 clean-checkpoints 記到 L66、L67 |
| 2 | `scan_skill.py` 的 `dataflow` 多了 `run_number_reads_not_drawn`；criterion 6.3 跟著改 | 8dd56234 | 1e367c94^ 的 clean-checkpoints 列出 Step 1 與 Step 3 |
| 3 | `save_step.py` 接受 `key=@<file>`；`scan_skill.py` 多了 `commands.quoted_arguments`，criterion 5.9 判成 issue；asd-ste、clean-checkpoints、imp-app 與三份 README 改用檔案 | 451209ea、377abf9f、75506667、82353420 | 1e367c94 的 clean-checkpoints 列出 L175 |
| 4 | `scan_skill.py` 算 term 的用法只看 body；criterion 4.5 跟著改 | 844fd5d5 | 961903f1 的 gen-rsdc-app 列出 **python kernel** |
| 5 | `scan_skill.py` 與 lint rule 9 以 `other_document_reason` 略過另一份文件的 Step N；gen-rsdc-app 與 gen-rsdc-skill 改用 `"Step 5"` | a2da5678、185cb8f4 | gen-rsdc-app L257 不再報 |
| 6 | criterion 4.8 先比種類，再逐對判斷 | 3d71233e | run 261205.1 與 261205.2 都報出 imp-dodo-ctl 的 **RSDC** |

- 每一項改了 check-skill 的地方都有 twin 與 `CHANGES.md` 的一筆。
- 試跑另找到的事：
  - imp-dodo-ctl 的 **RSDC** 與其他 skill 的定義種類不同，交給 [[Task 222]]。
  - 3 個 checker 缺陷交給 [[Task 223]]：粗體名稱後指本 skill 的 Step N、`undefined_names` 的 **Confirm Node**、被較長 term 包住的 **app config**。
  - AI 判斷不穩定：同樣只跑 check 4，run 261205.1 多報 **skill config**，entry 數 23 對 11；沒有開 task，只記在這裡。
- run 261205.1 與 261205.2 只是試跑，停在 Step 5，dashboard 沒有更新；`checkpoints/` 不在 git，兩個目錄留著不動。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每一項在 `scan_skill.py` 與 check 6 的哪裡改，以及其他 skill 會多報多少。
  - ✅ 第 1 項。
  - ✅ 第 2 項。
  - ✅ 第 3 項。
  - ✅ 第 4 項。
  - ✅ 第 5 項。
  - ✅ 第 6 項。

### 收集的資料

- 第 1 項
  - `scan_skill.py` 的 `terminology()` 只對 glossary 的 term 記 `literal_uses`；`terms_defined_in_configuration` 的每一項只記 `used`。
  - glossary 的 `literals` 用 `FILE_LITERAL`，只認有副檔名的檔名，所以 `checkpoints\` 這種目錄就算在 glossary 也不會變成字面值。
  - 原型掃描所有 skill 的 CONFIGURATION：把定義開頭反引號裡的東西都算，有 177 處，多半是 `rg`、`ps`、`.md` 這類指令或副檔名；只算路徑與檔名有 31 處；再加上前後的邊界，`clean-checkpoints\` 這種更長的名稱不算，剩 23 處。
  - 表 3 是修好後在 13 個 skill 記到的 29 處，交給 AI 依 criterion 4.1 判斷。

**表 3：第 1 項修好後，各 skill 記到的 `literal_uses`**

| Skill | 處數 | 例子 |
| --- | --- | --- |
| asd-ste | 2 | L237 **project rules** 與 **project-approved words** 共用的 `ste-custom.md` 路徑 |
| check-rsdc | 2 | L197 `X-RSDC.md` |
| chinese | 1 | L178 `scan_md.py` 的路徑 |
| clean-checkpoints | 1 | L96 fence內的 `checkpoints\` |
| compile-skill | 3 | L170 `skill.py` |
| gen-rsdc-app | 3 | L366 **handoff file** 後面又寫一次它的路徑 |
| gen-rsdc-skill | 4 | L154 MD report 的路徑 |
| gen-skill | 2 | L298 `SKILL-tw.md` |
| imp-app | 1 | L362 `{llmWikiDir}\write-note\` |
| imp-dodo-ctl | 3 | L146 MD report 的路徑 |
| reformat-md | 1 | L112 `reformat_md.py` 的路徑 |
| write-note | 4 | L182 `{llmWikiDir}\` |
| write-topic | 2 | L38 Topic file 的路徑 |

- 第 2 項
  - criterion 6.3 早已寫明：Step 0 給的值（例如 Run Number）被後面的 step 用到就是讀取；缺的是 fact，`dataflow()` 從不比對哪個 step 用了 Run Number。
  - 原型以「Step 0 用實線寫出的資料節點」為來源，看 Step 1 之後的每個 step 有沒有實線從那裡進來，並把用法分成兩種：明確使用（指令寫了 `{yymmdd}.{N}`、`--run` 或 Run Number，save_step 的行除外）與只有存檔。
  - 對 1e367c94^ 的 clean-checkpoints：明確使用的是 Step 1 與 Step 3，只有存檔的是 Step 2，合起來就是 run 261202.3 的 6.1。
  - 對現在所有的 skill：明確使用的有 gen-rsdc-skill Step 5 與 Step 9；Step 5 的 L410 是 c4 那次 run 的 `c4Run`，是誤判。
  - 只有存檔的有 13 處（gen-rsdc-skill 9、check-md-deps 2、check-wiki-doc 2），都只是更新 run record，而 README-tmp.md 的圖本來就不畫 run record。
  - imp-dodo-ctl 的 README 沒有 Dataflow。
- 第 3 項
  - 原型掃描 common 的 skill、common 的 script 文件與 chores：在含 `.py` 或 `--x` 的 code span 與 fence 中，找單引號包住、裡面有雙引號的參數；archived、external 與 twin 不算。
  - 找到 4 個檔 9 處，都是給 `save_step.py` 的 `--json` 或 `--append`：asd-ste `SKILL.md` L357、L423（2 處）、L448，clean-checkpoints L175，imp-app L462，`save_step.md` L29、L189、L190。
  - 表 1 原本列的 asd-ste L565 與 clean-checkpoints L176 只有 `'[]'`，不受影響；L357 與 imp-app L462 表 1 沒列。
  - JSON 的字串一定要用雙引號，所以光改例子沒有用；run 261202.4 建議的 `\"` 在 bash 與 zsh 會留下反斜線，也不能用。
  - 從命令列參數直接讀 JSON 的 script 只有 `save_step.py`；`commit_own.py --edits` 與 `check_ste.py` 都從檔案讀。
  - criterion 5 已有 8 項，沒有一項看參數的引號。
- 第 4 項
  - `terminology()` 算 glossary term 的 `used` 與 `variants` 時只略過 glossary，frontmatter 與 `# Prompt Examples` 的行照算；CONFIGURATION term 的 `used` 也一樣。
  - [[Task 206]] 之後 gen-rsdc-app 的 body 已有 3 處用到 **python kernel**，現在不能重現；961903f1 的版本只有 L5 的 frontmatter 用到它。
  - 同一支 script 的 `undefined_names` 已經不搜 frontmatter 與 Prompt Examples。
  - 原型：略過這兩個區塊後，`unused_terms` 多了 reduce-md 的 **candidate source**、write-note-new-files 的 **New Notes section**（只在使用者 prompt）與 archived gen-imp-app 的 **RSDC**；compile-skill 的 **Compiled Script** 少了 description 裡的一個 variant，body 仍有用到。
- 第 5 項
  - `forward_references` 與 lint rule 9 共用 `OTHER_DOCUMENT_STEP`：只認 Step N 前面緊接粗體名稱或 code span；不看後面，也不比對本 skill 有沒有那個編號。
  - 所有 skill（含 archived）被當成提到後面 step 的有 59 處：compile-skill L129 正確地當成別份文件；其餘 58 處只有 gen-rsdc-app L257「Step 5 of **c4/SKILL.md**」是誤判，gen-rsdc-app 只有 Step 0 到 Step 4。
  - 名稱在後的寫法還有 gen-rsdc-skill L450「Step 5 of the c4 skill」與 L156；asd-ste L131「Step 6 of a run」是本 skill 的 step，所以只看 of 不行。
  - 反向的問題（不在表 1）：「the **Run Number** Step 0 got」這種粗體詞加 Step N 指本 skill，卻被當成別份文件；check-skill L240、L297、L421 與 compile-skill L198 都是往回提，目前沒有漏報。
  - 使用者另提兩個修法：略過雙引號裡的 Step N（[[Task 216]] 的作法），要搭配一條寫法規則才有用；本 skill 的 step 用反引號，要改約 446 處，漏標時會悄悄漏報，且與 `` `名稱` Step N `` 衝突，不採用。
- 第 6 項
  - run 261202.7 與 261202.8 的 **RSDC** facts 完全相同：gen-rsdc-app 當時 L44 是「the four parts of a design pair document」，check-rsdc 與 gen-rsdc-skill 都是一份文件。
  - run 261202.7 把它當成同一個東西換句話說，checker_defects 寫「paraphrases of one thing (RSDC standard etc.) not reported」；run 261202.8 才判成部分對整體。
  - 可能的原因有兩個：準則的例子都只有兩個 skill；「換句話說但一致」那一句沒有要求先比種類。
  - 所有 skill 有 41 個名稱跨 skill 重複，10 個在三個以上的 skill：`run step N`（11，字句都相同）、finding（5）、**RSDC**（4），TW twin、line reference、verdict、app dir、component、C4 Dir、view files 各 3。
  - imp-dodo-ctl（[[Task 218]] 新增）L43 把 **RSDC** 定義成「the four numbered parts of the design document」，是同樣的問題。

### 要問使用者的問題

- ✅ 表 1 每一項改不改、怎麼改。
  - ✅ 第 1 項。
  - ✅ 第 2 項。
  - ✅ 第 3 項。
  - ✅ 第 4 項。
  - ✅ 第 5 項。
  - ✅ 第 6 項。
- ✅ 要怎麼分 step 與 commit。
  - 每一項都已問。

### 使用者的回答

- 第 1 項（兩輪 8 個問題都選建議的選項）
  - 範圍：只算定義開頭是路徑（含 `\` 或 `/`）或檔名的 CONFIGURATION term；指令與副檔名不算。
  - 事實：沿用 `literal_uses`，記在 `terms_defined_in_configuration` 的每一項，標記與 glossary 相同。
  - 邊界：前後不能接名稱或路徑的字元；略過 frontmatter；fence內照樣記，標 `fenced`。
  - criterion 4.1 與它的 twin 補一句。
  - 驗證：`test_scan_skill.py` 加案例，再對 1e367c94^ 的 clean-checkpoints 試跑。
  - 其他 skill 記到的只寫進本 task，不重跑 check-skill、不改那些 skill。
  - Status 改成進行中，記在 2026-12-05 的日誌。
  - 分兩次 commit：一次 check-skill，一次本 task 與摘要。
- 第 2 項（兩輪 8 個問題都選建議的選項）
  - 只收明確使用；只有存檔的不收。
  - 只認 `{yymmdd}.{N}` 與 `--run`；單獨的 Run Number 字樣不算，所以 `c4Run` 不列。
  - fact 叫 `run_number_reads_not_drawn`，放在 `dataflow` 下；criterion 6.3 加一句叫 AI 讀它。
  - Step 0 的輸出是 Step 0 用實線寫出的資料節點。
  - 驗證：`test_scan_skill.py` 加案例，再對 1e367c94^ 的 clean-checkpoints 試跑。
  - gen-rsdc-skill Step 9 只記在本 task，不改它。
  - SKILL.md、criterion 6.3 與兩份 twin 各補一句，`CHANGES.md` 加一筆。
  - 分兩次 commit，記成 Step 2；第 3 到 6 項移到 Step 3；commit 訊息為每個 change-tree WARN 寫 `No change:` 行。
- 第 3 項（兩輪 8 個問題都選建議的選項）
  - 可攜寫法：`save_step.py` 的 `--json` 與 `--append` 接受 `key=@<file>`，從檔案讀 JSON。
  - 檔案放在該次執行的 Working Dir，名稱是 `step_<N>-<key>.json`，留下作紀錄。
  - 原本的 `key=JSON` 照樣可用；沒有文字的值（`true`、`3`、`[]`）仍可直接寫。
  - 準則：check 5 加一項，判成 issue；使用者選的是「5.8」，但 check 5 已有第 8 項，所以編成 5.9。
  - 加 fact：`scan_skill.py` 記錄這種參數。
  - 改 4 個檔的例子：asd-ste、clean-checkpoints、imp-app 與 `save_step.md`，有 twin 的一起改。
  - 分三個 commit：`save_step.py`；check-skill；三個 skill 的例子；最後本 task 記 Step 3。
  - 驗證：兩組測試加案例，再用 run 261202.4 檢查的 clean-checkpoints 試跑。
- 第 4 項（兩輪 8 個問題都選建議的選項）
  - 略過 frontmatter 與 `# Prompt Examples`，跟 `undefined_names` 一致。
  - 這些行不記進 `used` 與 `variants`，跟 glossary 一樣略過；CONFIGURATION term 的 `used` 也略過。
  - criterion 4.5 與它的 twin 補一句，`CHANGES.md` 加一筆。
  - 驗證：`test_scan_skill.py` 加案例，再用 961903f1 的 gen-rsdc-app 試跑。
  - 多報的別的 skill 只記在本 task，不改它們。
  - 兩個 commit，記成 Step 4；第 5、6 項移到 Step 5。
- 第 5 項（兩輪 8 個問題都選建議的選項）
  - 修法：別份文件的 step 寫成 `"Step 5"`，`forward_references` 與 rule 9 略過引號之間的 Step N；再加保險：本 skill 沒有那個編號就不報。
  - skill-writing.md 的引號規則從 script 擴大到 step；rule 9 的訊息與 `lint_skill.md` 說明加引號。
  - 改 gen-rsdc-app L257 與 gen-rsdc-skill L450；compile-skill 的 `**SKILL-Compile.md** Step N` 不改。
  - 反向的問題不修，只記在本 task。
  - 略過的放進 `other_document_steps`，標 `reason`。
  - 驗證：兩組測試加案例，再對現在的 gen-rsdc-app 試跑。
  - criterion 1.7 與 twin 補一句。
  - 三個 commit，記成 Step 5；第 6 項移到 Step 6。
- 第 6 項（兩輪 8 個問題都選建議的選項）
  - criterion 4.8 補兩件：每一對各自判斷；先比種類（部分對整體、檔案對目錄、一個對一組）再比字句。
  - 例子用 **RSDC** 的四個部分對一份文件，不寫死已修好的 skill 名稱。
  - 不改 `scan_skill.py`；`CHANGES.md` 加一筆。
  - 驗證：對 imp-dodo-ctl 只跑 check 4 兩次，兩次都報出 **RSDC** 才算通過。
  - imp-dodo-ctl 的 **RSDC** 先當試跑對象，試跑後用 `new_task.py` 另開 task，本 task 不修它。
  - 兩個 commit，記成 Step 6；結案另外問。

## 4. 要做的

- ✅ Step 1 - 表 1 第 1 項：`scan_skill.py` 記 CONFIGURATION term 的原始路徑用法。
  - `terms_defined_in_configuration` 的每一項多了 `literals` 與 `literal_uses`；CONFIGURATION 自己的行也略過，因為它就是定義所在處。
  - `test_scan_skill.py` 多 7 個案例，42 個都 PASS；這 7 個在舊的 `scan_skill.py` 都 FAIL。
  - 對 1e367c94^ 的 clean-checkpoints 試跑，記到 L66 與 L67，就是 [[Task 202]] 修掉的那幾行。
  - check-skill `SKILL.md` Step 2 第 7 項與 criterion 4.1 跟著改，twin 由 chinese run 261205.1 與 261205.2 改，0 個 parity failure；`CHANGES.md` 加一筆。
  - commit 72efa06c。
- ✅ Step 2 - 表 1 第 2 項：`scan_skill.py` 列出用了 Run Number、圖上卻沒有從 Step 0 畫實線過來的 step。
  - `dataflow` 多了 `run_number_reads_not_drawn`，每項有 step、`SKILL.md` 的那幾行、Step 0 寫出的資料，以及有沒有虛線連著。
  - `test_scan_skill.py` 多 5 個案例，47 個都 PASS；這 5 個在舊的 `scan_skill.py` 都 FAIL。
  - 對 1e367c94^ 的 clean-checkpoints 列出 Step 1（有虛線）與 Step 3；Step 2 只有存檔，依使用者的選擇不列。
  - 現在所有的 skill 只列出 gen-rsdc-skill Step 9（L552）。
  - check-skill `SKILL.md` Step 2 第 9 項與 criterion 6.3 跟著改，twin 由 chinese run 261205.3 與 261205.4 改，0 個 parity failure；`CHANGES.md` 加一筆。
  - commit 8dd56234。
- ✅ Step 3 - 表 1 第 3 項：指令參數的引號在 Windows PowerShell 5.1 會壞。
  - `save_step.py` 的 `--json` 與 `--append` 接受 `key=@<file>`；`save_step.md` 寫出原因、檔名與 rule 8、rule 9 的新例子，twin 由 chinese run 261205.5 改。
  - `test_save_step.py` 多 3 個案例，28 個都 PASS；這 3 個在舊的 `save_step.py` 都 FAIL。
  - commit 451209ea。
  - `scan_skill.py` 多了 `commands.quoted_arguments`；check-skill `SKILL.md` Step 2 加第 10 項，check 5 那一列提到它；criterion 5.9 Argument quoting 判成 issue。
  - `test_scan_skill.py` 多 5 個案例，52 個都 PASS；這 5 個在舊的 `scan_skill.py` 都 FAIL。
  - 對 1e367c94 的 clean-checkpoints（run 261202.4 檢查的版本）列出 L175，不列 L176 的 `'[]'`；1e367c94^ 還沒有這個例子。
  - twin 由 chinese run 261205.6 與 261205.7 改；commit 377abf9f。
  - asd-ste 的 4 處、clean-checkpoints 的 1 處與 imp-app 的 1 處改成先寫 `step_<N>-<key>.json`，再以 `@` 給路徑；改完後 fact 對這三個 skill 一處都不列。
  - twin 由 chinese run 261205.8 與 261205.9 改；commit 75506667。
  - external 的 playwright-cli 有 3 處在 fence 中，不是我們寫的 skill，沒有改。
  - 改完後 imp-app 多一個 lint rule 13 WARN：README 的 Files Each Step Uses 沒有列 `step_1-rounds.json`；asd-ste 與 clean-checkpoints 的新檔沒有被 lint 找出；三份 README 都還沒改。
  - 三份 README 的 Files Each Step Uses 補上這些新檔：每個檔一行 writes，save_step.py 下一行 reads；twin 由 chinese run 261205.10 與 261205.11 改；commit 82353420，imp-app 的 lint rule 13 WARN 消失。
- ✅ Step 4 - 表 1 第 4 項：只在 frontmatter 或 Prompt Examples 出現的 term 列進 `unused_terms`。
  - `scan_skill.py` 算 glossary term 的 `used`、`variants` 與 CONFIGURATION term 的 `used` 時，只看 body；docstring 寫明。
  - `test_scan_skill.py` 多一組 o，6 個案例，58 個都 PASS；舊的 `scan_skill.py` FAIL 其中 5 個。
  - 對 961903f1 的 gen-rsdc-app 試跑，`unused_terms` 列出 **python kernel** 與原有的 **app source**。
  - criterion 4.5 補一句，twin 由 chinese run 261205.12 改；`CHANGES.md` 加一筆；commit 844fd5d5。
  - 現在的 skill 多報 3 個 term，寫在「收集的資料」第 4 項，沒有改那些 skill。
- ✅ Step 5 - 表 1 第 5 項：另一個 skill 或文件的 Step N 不當成 forward reference。
  - `scan_skill.py` 多了 `other_document_reason`，lint rule 9 也用它：`named_before`、`quoted` 或 `no_such_step`；`other_document_steps` 的每一筆附上 `reason`。
  - rule 9 的訊息加一句，說另一個 skill 或文件的 step 放在引號之間。
  - skill-writing.md、`lint_skill.md` 與 criterion 1.7 各補說明；criterion 1.7 寫明 `no_such_step` 若沒寫出別的文件，就是寫錯的 step 編號。
  - twin 由 chinese run 261205.13 到 261205.15 改；`CHANGES.md` 加一筆；commit a2da5678。
  - `test_scan_skill.py` 多一組 p，4 個案例，62 個都 PASS；舊的 FAIL 3 個。
  - `test_lint_skill.py` 多 2 個案例並改訊息，46 個都 PASS；舊的 FAIL 3 個。
  - 對現在的 gen-rsdc-app 試跑：L257 因 `no_such_step` 不再報；L245、L250 是本 skill 的 Step 3，照報。
  - gen-rsdc-app L257 與 gen-rsdc-skill L450 改成 `"Step 5"`，twin 由 chinese run 261205.16 與 261205.17 改；L257 的 reason 變成 `quoted`；commit 185cb8f4。
- ✅ Step 6 - 表 1 第 6 項：criterion 4.8 先比種類，並逐對判斷。
  - criterion 4.8 補兩句，twin 由 chinese run 261205.18 改；`CHANGES.md` 加一筆；commit 3d71233e。
  - 由兩個 subagent 依序對 imp-dodo-ctl 只跑 check 4，不做 Step 5：run 261205.1 與 261205.2 都以 4.8 報 **RSDC**，三對都判成部分對整體。
  - run 261205.1 另以 4.8 報 **skill config**，run 261205.2 判它不是 finding；check 4 的 entry 數 23 對 11，兩次的判斷仍有差異。
  - 兩次 run 的 run record 停在 Step 5，dashboard 沒有更新。
  - 另開 [[Task 222]] 修 imp-dodo-ctl 的 **RSDC**。

## 5. 驗證

- ✅ 以 Task 202 Step 4 之前的 clean-checkpoints（1e367c94^）試跑，fact 列出 4.1 的 L66、L67 與 6.1 的 Step 1、Step 3；結果寫在 Step 1 與 Step 2。
- ✅ 2026-12-06 結案前重跑：`test_scan_skill.py` 62 個、`test_lint_skill.py` 46 個、`test_save_step.py` 28 個都 PASS；`check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

- 比較兩個同名的定義時，先比它們指的東西的種類（部分對整體、檔案對目錄、一個對一組），再比字句；一個名稱有多個定義時，每一對各自判斷。
- 引用另一個 skill 或文件的 step 時，把它放在引號之間，例如 `"Step 5"`，script 才不會當成本 skill 的 step。
- AI 判斷不穩定：同一份 facts 跑兩次，finding 與 entry 數都可能不同；判斷一條準則改得好不好，至少跑兩次。

### 適合併進現有 topic

—

### 不算知識

- 各項改了 `scan_skill.py`、lint rule 9 與 `save_step.py` 的哪些欄位：已寫在 checking-criteria.md、`lint_skill.md`、`save_step.md` 與 `CHANGES.md`。

## 7. 日誌

### 2026-12-02

#### 當天摘要

- 開 task
  - [[Task 202]] Step 3 的 check-skill run 261202.3 找到表 1 的缺陷，使用者決定另開本 task。
- 加第 3 到 6 項
  - [[Task 202]] Step 4 的 check-skill run 261202.4 找到 PowerShell 5.1 的引號問題，加成第 3 項。
  - [[Task 206]] 表 2 的 checker defect、run 261202.5 的 rule 9 誤報與 run 261202.8 的 criterion 4.8 漏判，加成第 4、5、6 項。

#### 當天成果

- 狀態：尚未開始——表 1 列了 6 個問題，還沒有收集資料。

### 2026-12-04

#### 當天摘要

- 更新過時的內容
  - 核對表 1 的 6 項都還在；[[Task 202]]、[[Task 214]]、[[Task 216]] 與 [[Task 217]] 改過的地方寫在「1. 背景」表 1 下方。
  - 使用者在兩輪 7 個問題都選了建議的選項：標題改成 6 個缺陷，第 3 項換成現在的 5 行，Related 加三個 task，白話說明重寫成 6 項。

#### 當天成果

- 狀態：尚未開始——表 1 的 6 個缺陷在 2026-12-04 核對過都還在，還沒有收集資料。
- commit 3203e30f。

### 2026-12-05

#### 當天摘要

- 修表 1 第 1 項
  - `scan_skill.py` 記 CONFIGURATION term 的原始路徑用法，commit 72efa06c。
  - 那個 commit 的訊息漏寫 9 個 `No change:` 行，也把 13 個 skill 說成 15 個。
- 修表 1 第 2 項
  - `scan_skill.py` 列出用了 Run Number、圖上卻沒有從 Step 0 畫實線過來的 step，commit 8dd56234。
  - 本 task 的紀錄被 md-style rule 1 擋下，分行後補 commit fe26ad6c。
- 修表 1 第 3 項
  - `save_step.py` 接受 `key=@<file>`，criterion 5.9 判單引號包 JSON 為 issue，三個 skill 與三份 README 改用檔案。
  - commit 451209ea、377abf9f、75506667 與 82353420；75506667 的 `No change: imp-app/README.md` 不對，82353420 更正。
- 修表 1 第 4 項
  - `scan_skill.py` 算 term 的用法只看 body，commit 844fd5d5；訊息漏寫 `No change: check-skill/scripts/lint_skill.py`。
- 修表 1 第 5 項
  - 採用使用者提的「略過引號裡的 Step N」，加上「沒有這個編號」的保險，commit a2da5678 與 185cb8f4。
  - chinese run 的存檔第一輪 Run Number 是空的，補存 261205.15。
- 修表 1 第 6 項
  - criterion 4.8 先比種類、逐對判斷，commit 3d71233e；兩次試跑都報出 **RSDC**，另開 [[Task 222]]。
  - 第一次白話解釋說錯了 run 261202.8 抓到的差異：其實是「四個部分」對「一份文件」，已在對話中更正。

#### 當天成果

- 狀態：進行中——Step 1 到 Step 6 完成，表 1 的 6 項都已修；還沒有結案。
- 表 1 的 6 項都修好，commit 見「2. 結論」表 2；本 task 的紀錄在 commit a912b73d、fe26ad6c、f122652e、8bd29e39、e651890d、c9238c4a 與 e0c64e0e。

### 2026-12-06

#### 當天摘要

- 結案
  - 使用者在兩輪 8 個問題都選了建議的選項：現在結案，試跑找到的 3 個 checker 缺陷另開 [[Task 223]]，AI 判斷不穩定只記在結論。
  - 重跑三個 test 都 PASS，寫在「5. 驗證」；「2. 結論」與「6. 知識」補上。

#### 當天成果

- 狀態：完成——表 1 的 6 個缺陷都修好；試跑另找到的 3 個 checker 缺陷交給 [[Task 223]]。
- [[Task 223]] 開在 commit 22cda3f7。
