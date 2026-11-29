# Task 158.12 - 縮短 task-rules.md：程式已擋的規則只留在 rule doc

**Status**：
- 完成——task-rules.md 約 5,621 → 4,713 token、`run-data-rules.md` 約 3,284 → 2,626 token，check-rsdc、gen-rsdc-app 與 imp-app 不再重述 `check_rsdc.py` 的檢查；run data 的形狀搬進 `save_step.md`。

**Goal**：
- task-rules.md 縮到只剩程式判斷不了的規則：`check_tasks.py` 已經擋的規則只留在 `check_tasks.md`，task-rules.md 用一句話指向它。
  - 寫出縮短前後的 token 數，與 [[Task 158.4]] 的表 5 比較。
- 評估 `AGENTS-tmp.md` 能不能不再叫 agent 讀 task-rules.md 的全文，只在改 task 的寫法時讀；這一項與 [[Task 158]] 的 Step 7 一起決定。
- `run-data-rules.md` 與 `skill-writing.md` 裡 `lint_skill.py` 已擋的條文，也縮成一行指向 `lint_skill.md`（[[Task 158.2]]）。
- gen-rsdc-app、imp-app、check-rsdc 與 imp-home 的 SKILL.md 裡 `check_rsdc.py` 已擋的規則，也縮成一行指向 `check_rsdc.md`（[[Task 158.7]]）。
  - check-rsdc 的 `SKILL.md` L276–299 把 `check_rsdc.py` 的檢查另寫了 9 項，等 [[Task 158.14]] 把它們寫進 `check_rsdc.md` 之後，也縮成一行（[[Task 158.14]]）。

**Raised**：
- 2026-11-27，[[Task 158.4]] 把 task-rules.md 的格式規則改成指向 check_tasks.md 之後，只省了約 9% 的 token，使用者決定另開 task 評估再縮。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158.4]] - check_tasks.py 加檢查 | 它把格式規則改成指向 `check_tasks.md`，但每條仍留一句規則，只省了約 9%。 |
| [[Task 158]] - 盤點規則，評估改成 deterministic check 與省 token | 它的 Step 7 要改 `AGENTS-tmp.md` 叫 agent 讀全文的句子。 |
| [[Task 158.2]] - scan_skill.py 加檢查，去掉重述與重複的規則 | 它的 `lint_skill.py` 擋了 `run-data-rules.md` 與 `skill-writing.md` 的幾條規則，本 task 的 Step 3 縮短它們。 |
| [[Task 158.14]] - check_rsdc.py 現有的檢查加上編號，寫進 rule doc 與 test | 它把 `check_rsdc.py` 的檢查寫進 `check_rsdc.md`，本 task 的 Step 4 讓四份 SKILL.md 指向它。 |
| [[Task 162]] - imp-app 拿掉 MD report，歷史合併進 History.md | 它也會改 imp-app 的 SKILL pair；先 commit 的先改。 |

## 1. 背景

- [[Task 158.4]] 讓 `check_tasks.py` 擋下 29 條規則，hook 的規則 10 在每個改到 task 的 commit 執行它。
- 它的 Step 8 照使用者的選擇，每條留一句粗體的規則，再指向 `check_tasks.md`：task-rules.md 從 352 行、約 6,145 個 token，縮到 317 行、約 5,621 個 token。
- [[Task 158.2]] 結案時交來一件事：它的 `lint_skill.py` 擋了 `run-data-rules.md` 與 `skill-writing.md` 的幾條規則，例如一個 Working Dir、不用系統暫存目錄、不用 LLM，但兩份 rule doc 還是全文；縮短的做法與 task-rules.md 相同。
- task-rules.md 大部分是程式判斷不了的規則，例如背景、規劃、日誌與知識的寫法；程式已經擋的規則若整條拿掉，還能再省。

## 2. 結論

- 做了什麼
  - task-rules.md、`run-data-rules.md` 與 `skill-writing.md` 裡程式已擋的格式，改成一行指向 `check_tasks.md`、`save_step.md` 或 `lint_skill.md` 的規則；agent 要做的動作與要判斷的規則留著。
  - run data 的形狀從 `run-data-rules.md` 搬進 `save_step.md` 的「The Shape of the Run Data」：19 個 skill 每次 run 都讀 `run-data-rules.md`，而 `save_step.md` 只在改 step saver 時讀。
  - check-rsdc 的 Step 2 不再列出 `check_rsdc.py` 的 9 項檢查；gen-rsdc-app 與 imp-app 拿掉重述檢查的句子。
  - 縮短的大小見表 4；每份檔有 twin，都以 chinese skill 改。
- 怎麼驗證
  - 每個 step 的 `check_ste.py`、`check_parity.py`、`diff_md.py --verify`、`check_tasks.py` 與 `run_skill_checks.py` 都沒有 FAIL，見「5. 驗證」。
  - 試寫的 subagent 照縮短後的規則做，第一次跑檢查就沒有漏掉動作；它找出的一句已補回。
- 沒做的
  - `AGENTS-tmp.md` 不再叫 agent 讀 task-rules.md 的全文：交給 [[Task 158]] 的 Step 7，照 [[Task 158.13]] 的表。
  - gen-rsdc-app 的 Step 0 改用 `check_rsdc.py --standard` 查 template 的版本與指紋：交給 gen-rsdc-app 自己的 task，表 3 的 #6。
  - check-rsdc 的 Step 3 的表的 How 欄、各 SKILL.md 教怎麼寫的段落：不縮，表 3 的 #3。
  - 試寫時找到 task-rules.md 縮短前就沒說清楚的 5 處：sub task 清單放哪一章、當天就完成時整理哪一天、`new_task.py` 在副本中的選項、怎麼選子表、sub task 完成時 task 要不要改；留給下一次改 task-rules.md 的 task。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ task-rules.md 的每一條，分成「程式已經擋」與「要靠判斷」兩種，以及整條拿掉時省多少 token。
- ✅ `run-data-rules.md` 與 `skill-writing.md` 的每一條，對照 `lint_skill.md` 與 `save_step.md`，以及誰讀這兩份。
- ✅ gen-rsdc-app、imp-app、check-rsdc 與 imp-home 的 SKILL.md 裡重述 `check_rsdc.py` 規則的段落，對照 `check_rsdc.md`。

### 收集的資料

- 三個 subagent 各收集一組，只讀不改；token 約等於英文字數乘 1.533，與 [[Task 158.4]] 的表 5 同比。
- 分類：A 是程式全擋，P 是程式擋一部分，J 是要靠判斷。

**表 1：三組規則的分類**

| 檔 | A | P | J | 全檔 token（約） | A 各節縮成一行之後（約） |
| --- | --- | --- | --- | --- | --- |
| task-rules.md | 20 條，1,561 token | 21 條，1,970 token | 26 條，1,936 token | 5,621 | 4,243；保留 Check 一節是 4,340 |
| `run-data-rules.md` | 1,102 token | 624 token | 1,369 token | 3,284 | 2,365 |
| `skill-writing.md` | 175 token | 313 token | 443 token | 1,001 | 857 |

- task-rules.md
  - 20 條 A 都還寫著細節，沒有一條只剩一行指向。
  - 約一半是 agent 要做的動作：建 task 用 `new_task.py`、維護 summary 的三張表、狀態改了換 icon、重寫過完的一天、用 `commit_own.py`、跑 check。
  - 其他是格式規則，例如 L40–43、L64、L79–81、L95–102、L130、L133、L181、L222、L274、L286、L304。
  - `AGENTS.md` L120 與 `AGENTS-tmp.md` L125 叫 agent follow task-rules.md。
- `run-data-rules.md`
  - A 多半是 `save_step.py` 寫檔時就照著做的：Run Number、run record 的欄位、時間格式、step file 的內容。
  - 其他 A 是 `lint_skill.py` 擋的：rule 2 的 Working Dir、rule 3 的系統暫存目錄、rule 4 的 root、rule 15 的 step saver。
  - 19 個 skill 的 MUST FOLLOW 都叫 agent 讀它，所以每次 run 都讀一次。
- `skill-writing.md`
  - A 只有兩條：rule 10 的程式不用 LLM，rule 11 的單一 agent 的工具名。
  - `AGENTS-tmp.md`、gen-skill 的 SKILL pair 與 19 個 README 提到它。
- 兩份 rule 檔都有 twin；改了之後，記錄它們的 README 要用 `depends_on.py record` 重記，`lint_skill.md` 的 Cause 欄引用它們，也要確認。

**表 2：四份 SKILL.md 裡重述 `check_rsdc.py` 規則的段落**

| Skill | 只列出檢查的段落 | 約可省 token | 教 agent 怎麼寫的段落 |
| --- | --- | --- | --- |
| check-rsdc | L271–300 的 9 項（規則 7–13、18–28、31–42）；Step 3 的表的 How 欄 | 810 | — |
| gen-rsdc-app | L335–336、L338–339 的一半、L347、L136–137 的清單 | 175 | 約 1,000 字，多半是 P |
| imp-app | L923 的一部分、L930 | 38 | 約 380 字 |
| imp-home | — | 0 | 約 100 字 |

- 教 agent 怎麼寫的段落要先照它寫，檢查才會過，所以不能縮成一行。
- 執行 `check_rsdc.py`、處理 FAIL 的段落也要留。
- gen-rsdc-app 的 L219–223 用 `depends_on.py check` 查 template 的版本與指紋，可以改用 `check_rsdc.py --standard` 的規則 4、5；這會改做法，不只是縮短文字。
- 四個 skill 都有 SKILL twin，README 都有「When the Skill Is Changed」。

### 要問使用者的問題

- ✅ 程式已經擋的規則，task-rules.md 要留一句索引，還是整條拿掉；`AGENTS-tmp.md` 怎麼改。
- ✅ `run-data-rules.md` 裡 `save_step.py` 與 `lint_skill.py` 已擋的規則怎麼處理。
- ✅ 四份 SKILL.md 要縮哪一種段落。
- ✅ 怎麼分 step。
- ✅ 程式只擋一部分的規則怎麼處理。
- ✅ gen-rsdc-app 的 L219–223 要不要改用 `check_rsdc.py --standard`。
- ✅ check-rsdc 的 description 要不要縮。
- ✅ 怎麼驗證。

### 使用者的回答

**表 3：使用者的回答**

| # | 問題 | 回答 |
| --- | --- | --- |
| 1 | task-rules.md 的 20 條 A | 格式規則整條拿掉，每節留一行指向 rule doc；動作留一句粗體的「要做什麼」，細節交給 rule doc |
| 2 | `run-data-rules.md` 的 A | 拿掉，每段留一行指向 `save_step.md` 或 `lint_skill.md` 的規則 |
| 3 | 四份 SKILL.md | 只縮「只列出檢查」的段落；教怎麼寫的不動 |
| 4 | 分 step | 每組一個 step、一個 commit，連同 twin、README 的記錄與 CHANGES.md；最後一個 step 驗證 |
| 5 | P 的規則 | 留下要判斷的那一半，已擋的細節改成指向 rule doc 的規則 |
| 6 | gen-rsdc-app L219–223 | 本 task 不做，記在「2. 結論」 |
| 7 | check-rsdc 的 description | 保留 |
| 8 | 驗證 | 跑檢查，再派一個沒看過的 subagent 只讀縮短後的 task-rules.md 與 `check_tasks.md` 試寫一個 task，看會不會漏動作；記下 token 前後 |
| 9 | `run-data-rules.md` 的 run record 欄位，是 `save_step.py` 寫出的形狀唯一的說明 | 搬進 `save_step.md`，`run-data-rules.md` 只留路徑、不要刪、每步呼叫 step saver，並指向它 |
| 10 | Run Number 的格式與 step file 的形狀 | 和 run record 一樣搬進 `save_step.md` |
| 11 | `lint_skill.py` 擋的寫 script 規則 | 每條留一句粗體，細節指向 `lint_skill.md` 的規則 |
| 12 | `skill-writing.md` 的兩條 | 各縮成一句，指向 `lint_skill.md` 的規則 10、11 |
| 13 | 形狀一節放在 `save_step.md` 的哪裡 | 規則 1 之前的引言後面，不編號；規則改放在「The Rules」一節，編號不變 |
| 14 | 記錄這些檔的 README | 逐份讀相依樹的引用，確認仍成立再重記 |

- `AGENTS-tmp.md` 怎麼改，照 Goal 與 [[Task 158]] 的 Step 7 一起決定，本 task 不改。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
  見表 1 到表 3。
- ✅ Step 2 - task-rules.md 與 twin：照表 3 的 #1、#5 縮短；README 的記錄、CHANGES.md 一則。
  見日誌的「Step 2」。
- ✅ Step 3 - `run-data-rules.md`、`skill-writing.md` 與 twin：照表 3 的 #2、#5、#9 到 #14 縮短；確認 `lint_skill.md` 的 Cause 欄，重記 README，CHANGES.md 一則。
  見日誌的「Step 3」。
- ✅ Step 4 - check-rsdc、gen-rsdc-app、imp-app 的 SKILL pair：照表 3 的 #3 縮短只列出檢查的段落；照各 README 的「When the Skill Is Changed」。
  只改措辭、不改做法，所以 CHANGES.md 不加條目；見日誌的「Step 4」。
- ✅ Step 5 - 驗證：照「5. 驗證」與表 3 的 #8，比較縮短前後的 token。
  見「5. 驗證」與表 4。

## 5. 驗證

- 縮短之後，`check_ste.py`、`check_parity.py` 與 `diff_md.py --verify` 都通過，task-rules.md 從頭讀到尾仍讀得通。
  - 結果：通過。
    七份英文檔的 `check_ste.py` 都 PASS；七份 twin 的 `check_parity.py` 與 `diff_md.py --verify` 都 0 failure。
- 一個沒看過這些改動的 subagent 只讀 task-rules.md 與 `check_tasks.md`，在副本中開一個 task 與 sub task、把 sub task 改成完成並更新摘要表，再跑 `check_tasks.py`。
  - 結果：通過。
    沒有漏掉的動作；唯一的 FAIL 是副本裡沒有 repo 的其他檔，連結找不到。
    它找出 Step 2 拿掉的一句，已補回。
- `run_skill_checks.py` 對 19 個 skill，與 `test_save_step.py`。
  - 結果：沒有 FAIL；13 個 case 都過。

## 6. 知識

### 適合寫成新 topic

- 程式照著寫的格式，不一定有別的文件說明
  - 內容：`save_step.py` 照 run record 的欄位寫檔，但 `save_step.md` 指回 `run-data-rules.md` 說明欄位；「程式照著寫」的規則若直接拿掉，就沒有文件說明那個格式。
    拿掉之前先找誰說明它，再把說明搬進那支程式的 rule doc。
  - 來源：本 task 的 Step 3。

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-27

#### 當天摘要

- 提出
  - [[Task 158.4]] 結案時，使用者決定另開這個 task；它是第一個用 `new_task.py` 開的 task。

#### 當天成果

- 狀態：尚未開始——[[Task 158.4]] 結案時開出，還沒開始收集資料。
- Goal、背景、要收集的資料與要問使用者的問題寫好。

### 2026-11-28

#### 當天摘要

- 收到三個 task 交來的縮短
  - [[Task 158.2]] 結案時交來 `run-data-rules.md` 與 `skill-writing.md`：Goal 加一項，背景記一句。
  - [[Task 158.7]] 結案時交來四個 skill 的 SKILL.md 裡 `check_rsdc.py` 已擋的規則：Goal 加一項。
  - [[Task 158.14]] 的 Step 1 交來 check-rsdc 的 `SKILL.md` L276–299 那 9 項：Goal 加一個子項。

#### 當天成果

- 狀態：尚未開始——[[Task 158.4]] 結案時開出，還沒開始收集資料。
- Goal 從一項 task-rules.md 擴大到兩份 rule 檔與四份 SKILL.md。

### 2026-11-29

#### 當天摘要

- Step 1：收集資料與問問題
  - 三個 subagent 把三組規則分成程式全擋、擋一部分與要靠判斷三種，見表 1、表 2。
  - 使用者回答 8 個問題，見表 3。
- Step 2：task-rules.md
  - 格式規則改成一行指向 `check_tasks.md`，動作各留一句。
  - twin 以 chinese 的 run 261129.1 改，write-topic 與 clean-checkpoints 的 README 重記。
- Step 3：`run-data-rules.md`、`skill-writing.md` 與 `save_step.md`
  - `save_step.md` 原本指回 `run-data-rules.md` 說明 run data 的形狀，再問使用者 6 個問題，見表 3 的 #9 到 #14。
  - run data 的形狀搬進 `save_step.md`，31 份 README 與 checking-criteria pair 重記。
  - commit 被 [[Task 158.10]] 新加的 md-style 檢查擋下一次，以 `reformat_md.py --mode clean` 改好。
- Step 4：三份 SKILL.md
  - check-rsdc 的 9 項縮成一段，gen-rsdc-app 與 imp-app 各拿掉重述檢查的句子。
  - imp-app 的 SKILL.md 有 [[Task 162]] 還沒 commit 的改動，只以 `--edits` commit 本 task 的兩處。
- Step 5：驗證
  - 一個沒看過這些改動的 subagent 只讀 task-rules.md 與 `check_tasks.md`，在副本中開一個 task 與 sub task、把 sub task 改成完成、更新摘要表，第一次跑檢查就沒有漏掉動作。
  - 它指出 Step 2 拿掉的一句：尚未完成的 task 的 sub task 仍放在它的正下方；補回 task-rules.md 與 twin，chinese 的 run 261129.12。

#### 當天成果

- 狀態：完成——task-rules.md 約 5,621 → 4,713 token、`run-data-rules.md` 約 3,284 → 2,626 token，check-rsdc、gen-rsdc-app 與 imp-app 不再重述 `check_rsdc.py` 的檢查；run data 的形狀搬進 `save_step.md`。
- commit 是 7c574bd8、f6fbb839、7e0e1485、f5363ee3 與本日最後一個 commit，都只在本地的 m1。
- 縮短的大小在表 4，留下的問題寫在 `2. 結論`。

**表 4：縮短前後的大小**

| 檔 | 行數 | 英文字數 | token（約） |
| --- | --- | --- | --- |
| task-rules.md | 317 → 275 | 3,666 → 3,074 | 5,621 → 4,713 |
| `run-data-rules.md` | 202 → 168 | 2,142 → 1,713 | 3,284 → 2,626 |
| `skill-writing.md` | 52 → 49 | 653 → 605 | 1,001 → 927 |
| check-rsdc 的 `SKILL.md` | 515 → 491 | 6,004 → 5,650 | 約少 542 |
| `save_step.md` | 117 → 157 | 1,121 → 1,598 | 加約 730，只在改 step saver 時讀 |
