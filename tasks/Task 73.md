# Task 73 - 照 keep-English 稽核改中文版的譯法：261116 版
<!-- keep-english: off -->

**Status**：
- 完成——三批改好 14 份中文版、184 處；261116 版的稽核沒有警告，只剩「英文也寫中文」的 1 行。

**Goal**：
- 照 [[keep-english]] 的稽核，把中文版裡清單不要的譯法改成英文，同一個詞用在別的意思的保留。
  - 照 chinese skill 只改那幾行，每份改過的中文版 `check_parity.py` 沒有新的 failure。
  - 重跑稽核，警告只剩讀過、確定要保留的。

**Raised**：
- 2026-10-20，[[keep-english]] 第一次稽核：keep-English list 換成 261018 版之後，沒被改到的中文版還有清單不要的譯法。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 63]] - 決定 task、chore 等新詞是否加進 keep-English list | task、chore 等新詞要不要加進 keep-English list；清單一改就換版本，[[keep-english]] 要再跑。 |
| [[Task 133]] - keep-English list 的 glossary 加上「字彙表」 | 把「字彙表」加進清單；這 23 行由本 task 改。 |
| [[Task 115]] - 修正沙盒測試找到的 gen-skill 與 SKILL-tmp.md 問題 | asd-ste 與 gen-skill 的 `README-tw.md` 曾有它還沒 commit 的改動，第三批等它完成之後才改。 |
| [[Task 132.1]] - RSDC 的 2.3 改用 System Context 與讀寫表，第 3 章用 Containers、Components 與 dynamic view | 把清單換成 261116 版；第三批照這一版的稽核改。 |

## 1. 背景

- [tw-keep-english.md](../skill-groups/common/references/tw-keep-english.md) 列出中文版要留英文的 term，它的 Flagged 欄是不該出現的譯法。
- chinese skill 只在中文版被改到時才檢查它，所以清單後來加的詞，不會回頭套用到沒改到的中文版。
- 稽核只列出，不判斷：同一個詞用在別的意思時是對的，所以每一行都要有人讀過再決定。

其他關係：

- [[keep-english]]：本 task 的來源。

## 2. 結論

- 2026-11-15 以 261110 版的清單重跑稽核：43 對中英對照，15 份中文版有 159 行警告，見「2026-11-15 重跑稽核」。
- 第一批改好 5 份、87 處，共 81 行；每份的 `check_parity.py --keep` 都是 0 failure，這些警告都消失，見「2026-11-15 第一批」。

**表 1：第一批改的中文版**

| 中文版 | 改的處數 | 譯法 |
| --- | --- | --- |
| imp-home `SKILL-tw.md` | 41 | 步驟 31、腳本 6、決定性 2、詞彙表 1、工作流程 1 |
| chinese `SKILL-tw.md` | 17 | 腳本 16、標準化的 skill 叫用方式 1 |
| check-skill `SKILL-tw.md` | 15 | 腳本 15 |
| check-skill `checking-criteria-tw.md` | 13 | 腳本 11、識別字 1、template 1 |
| check-skill `README-tw.md` | 1 | 腳本 1 |

- 清單換成 261115 版之後重跑稽核：12 份中文版、87 行，見「2026-11-15 清單 261115 版」。
- 第二批改好 10 份、91 處，共 80 行；每份的 `check_parity.py --keep` 都是 0 failure，這些警告都消失，見「2026-11-15 第二批」。

**表 2：第二批改的中文版**

| 中文版 | 改的處數 | 譯法 |
| --- | --- | --- |
| compile-skill `SkillCompiler-RSDC-tw.md` | 17 | 腳本 17 |
| asd-ste `SKILL-tw.md` | 13 | 腳本 12、標準形式的 skill 呼叫 1 |
| check-skill `SKILL-tw.md` | 12 | 字彙表 12 |
| gen-rsdc-app `SKILL-tw.md` | 11 | 腳本 9、詞彙表 1、識別字 1 |
| imp-app `SKILL-tw.md` | 11 | 腳本 9、詞彙表 2 |
| check-skill `checking-criteria-tw.md` | 9 | 字彙表 9 |
| gen-rsdc-skill `SKILL-tw.md` | 9 | 腳本 7、術語表 2 |
| check-md-deps `SKILL-tw.md` | 5 | 腳本 4、字彙表 1 |
| chinese `SKILL-tw.md` | 3 | 字彙表 3 |
| `RSDC-Standard-tw.md` | 1 | 元數據 1 |

- 清單換成 261116 版之後，[[keep-english]] 的稽核只剩第二批跳過的 2 份、5 行，都是 script 的「腳本」；第三批改好，見「2026-11-16 第三批」：

**表 3：清單換成 261116 版之後改的中文版**

| 中文版 | 改的處數 | 譯法 |
| --- | --- | --- |
| asd-ste `README-tw.md` | 4 | 腳本 4 |
| gen-skill `README-tw.md` | 2 | 腳本 2 |

- 三批共改了 14 份中文版、184 處；最後重跑 261116 版的稽核，沒有警告，只剩「英文也寫中文」的 1 行。

- 讀過、確定保留的譯法：沒有。
- 留著的問題：
  - SkillCompiler-RSDC-tw.md 有 4 行和 RSDC-Skill-System-tmp 共用，措辭和 template 的中文版不同；本來就有，不是 keep-English 的警告。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 稽核的結果

- 清單 261018 版：33 對中英對照，19 份中文版有 264 行警告；完整的清單在 `checkpoints/chores/chore-2/2026-10-20-261018.txt`，git 不追蹤。
- 最多的譯法：script 的「腳本」206 行（16 份）、step 的「步驟」24 行（1 份）、identifier 的「識別碼」9 行（6 份）。
- 警告最多的中文版：SkillCompiler-RSDC-tw.md 67 行、imp-home 的 SKILL-tw.md 34 行、compile-skill 的 SKILL-tw.md 23 行、check-skill 的 SKILL-tw.md 22 行、chinese 的 SKILL-tw.md 21 行。
- 「英文也寫中文」1 行：MermaidView-RSDC-tw.md 的「角色」，英文那一行寫的就是這個中文詞，不用改。

#### 已決定

- 一個 task 包全部警告；報告的檔案清單就是要做的，太大時再拆 sub task。
- 這次只開 task，不改中文版。

#### 重跑稽核

- 2026-10-20 那份報告之後，很多中文版改過，路徑也從 `.github/` 搬到 `skill-groups/`，所以用現在的清單重跑：261110 版，43 對中英對照，15 份中文版有 159 行警告。
- 報告寫到 scratchpad，不放進 `checkpoints/chores/keep-english/`，免得動到 [[keep-english]] 的報告紀錄。
- 最多的譯法：script 的「腳本」110 行（14 份）、step 的「步驟」31 行，都在 imp-home。
- 「英文也寫中文」1 行：MermaidView-RSDC-tw.md 的「角色」，不用改。
- 改之前，15 對的 `check_parity.py --keep` 都是 0 failure。
- 這台的 `python3` 沒有 PyYAML，script 改用 workspace 的 `.venv`。

#### 已決定

動手前問了 8 個問題，範圍選了先做最多的，其他都照建議：

- 以今天重跑的 261110 版為準，title 跟著改成 261110 版。
- 先做最多的 3 份：imp-home、chinese 與 check-skill 的 `SKILL-tw.md`；check-skill 的 checking-criteria-tw.md 與 README-tw.md 也一起做，check-skill 一次改完。
- 只改中文版的用詞，所以只跑管得到中文版的檢查：每對的 `check_parity.py --keep`，以及在副本上用 `reformat_md.py` 確認一句一行。
  README 列的 `/check-skill`、`scan_skill.py` 與 gen-skill 的丟棄用 skill，檢查的是英文與 script，這次不跑。
- 一個 skill 一個 commit，前綴 `task 73`。
- 合成詞以換字為主，換了不通才改句子，意思不變；改了句子的記在這裡。
- imp-home 的「步驟」，指 skill 的 step 的都改。
- 讀過之後確定保留的譯法，記在「2. 結論」，寫出檔案、行號與理由。

#### 第一批

- 5 份共 87 處、81 行：譯法改成清單的 term；term 碰到中文字的地方加一個半形空格；行內 code 與連結目標不動。
- 改了句子或照抄別份措辭的 3 行：
  - imp-home `SKILL-tw.md` 第 209 行：照其他 6 份中文版的寫法，改成「必須逐步執行 workflow，並顯示每個 step 的編號。」
  - imp-home 第 524 行：英文是 "The first is scripted and deterministic"，改成「前者由 script 執行，而且是 deterministic 的」。
  - chinese 第 83 行：「**不可**腳本化」改成「**不可**寫成 script」，和後半句「請寫成自然語言指示」相對；其他份的這一句也照這個寫法。
- check_parity 把粗體記號當成透明，所以 check-skill `SKILL-tw.md` 第 264 行與 checking-criteria-tw.md 第 170 行，在英文與粗體記號之間補了空格。
- 改之後：5 對的 `check_parity.py --keep` 都是 0 failure，這次的 keep-English 警告都消失；imp-home 剩下的 4 個警告本來就有，是 glossary term 沒加粗的提醒；5 份都是一句一行。
- 重跑稽核：剩 10 份、72 行。

#### 清單 261115 版

- [[Task 133]] 在 glossary 的 Replaces 與 Flagged 加上「字彙表」，清單換成 261115 版；用「字彙表」指 glossary 的 23 行交給本 task，下一批一起改。
- [[keep-english]] 重跑稽核：12 份中文版、87 行；報告 `checkpoints/chores/keep-english/2026-11-15-261115.txt`。
- 和第一批之後的稽核比，多了「字彙表」的 23 行：check-skill `SKILL-tw.md` 10 行、checking-criteria-tw.md 9 行、chinese `SKILL-tw.md` 3 行、check-md-deps `SKILL-tw.md` 1 行。
- gen-skill `SKILL-tw.md` 從 7 行變成 0 行、`README-tw.md` 從 3 行變成 2 行，是 [[Task 115]] 還沒 commit 的改動；HEAD 仍是 7 行與 3 行，下一批動手前要再跑一次稽核。

#### 已決定（，第二批）

動手前問了 8 個問題，都照建議：

- 這一批做 10 份；asd-ste 與 gen-skill 的 `README-tw.md` 有 [[Task 115]] 還沒 commit 的改動，等它 commit 之後再做。
- 「腳本化」只把這個詞改掉，句子其他部分照各份原本的寫法。
- 一個 skill 一個 commit，`RSDC-Standard-tw.md` 自己一個，前綴 `task 73`。
- title 改成 261115 版。
- SkillCompiler-RSDC-tw.md 也跑 `check_rsdc.py --tw`，比改前改後；本來就有的 shared line 警告不動。
- asd-ste `SKILL-tw.md` 第 4 行的 description 一起改。
- 這一批做完之後，本 task 保持進行中。
- 換字之後以小寫英文開頭的句子，照換。

#### 第二批

- 動手前重跑稽核：和 [[keep-english]] 那份 261115 版的報告相同，12 份、87 行。
- 10 份共 91 處、80 行：譯法改成清單的 term；term 碰到中文字的地方加一個半形空格；行內 code 與連結目標不動。
- 改了句子的 4 行：
  - check-md-deps `SKILL-tw.md` 第 77 行、gen-rsdc-app `SKILL-tw.md` 第 107 行與 imp-app `SKILL-tw.md` 第 260 行：英文都是 "must not be scripted"，「**不可**腳本化」與「**絕不可**腳本化」改成「**不可**寫成 script」與「**絕不可**寫成 script」。
  - imp-app 第 650 行：英文是 "The first is scripted and deterministic"，照 imp-home 第 524 行改成「前者由 script 執行，而且是 deterministic 的」。
- SkillCompiler-RSDC-tw.md 改的 12 行，都不是和 RSDC-Skill-System-tmp 共用的行。
- 改之後：10 對的 `check_parity.py --keep` 都是 0 failure，keep-English 的警告都消失，沒有新的警告；10 份都是一句一行。
- SkillCompiler-RSDC 的 `check_rsdc.py --tw` 改前改後都是 PASS，警告從 2 個變成 1 個；剩下的是 shared line 的措辭，見「2. 結論」的留著的問題。
- 重跑稽核：剩 2 份、5 行。

#### 清單 261116 版

- [[Task 132.1]] 把清單換成 261116 版；[[keep-english]] 稽核了這一版（7e3ba26）：2 份、5 行，都是「腳本」，就是第二批跳過的那 5 行。
- [[Task 115]] 已完成；這 2 份最後在 51007b8（[[Task 135]]）commit，HEAD 與 working tree 的這 5 行相同。
- 這 2 份的 working tree 還有別的 session 沒 commit 的 header quote 重記：asd-ste 第 8–9 行、gen-skill 第 3–11 行，不碰這 5 行。

#### 已決定（，第三批）

動手前問了 8 個問題，都照建議：

- title 改成 261116 版。
- 改完就把本 task 改成完成。
- 3 個 commit：asd-ste、gen-skill 各一個，本 task 與摘要表一個，前綴 `task 73`。
- 現在改；commit 只放 HEAD 加這 5 行，header quote 的重記留給它的 session。
- 檢查跟前兩批一樣：2 對的 `check_parity.py --keep`、在副本上用 `reformat_md.py` 確認一句一行、重跑稽核與 `check_tasks.py`。
- 「哪些 step 執行腳本」改成「哪些 step 執行 script」，和 check-skill `README-tw.md` 第 155 行、`skill-writing-tw.md` 第 41 行相同。
- 最後的稽核報告寫到 scratchpad，不動 [[keep-english]] 的報告紀錄。
- 「6. 知識」照格式填三個小節，只寫進本 task。

#### 第三批

- 2 份共 6 處、5 行：「腳本」改成 script，term 碰到中文字的地方加一個半形空格；都只換字，沒有改句子。
- 改之後：2 對的 `check_parity.py --keep` 都是 0 failure，keep-English 的警告都消失，沒有新的警告；2 份都是一句一行。
- 重跑 261116 版的稽核：0 行警告；「英文也寫中文」1 行，是 MermaidView-RSDC-tw.md 的「角色」，不用改。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 逐份讀報告列出的警告：指那個 term 的譯法改成英文，同一個詞用在別的意思的保留。
- ✅ Step 2 - 照 [chinese](../skill-groups/common/skills/chinese/SKILL.md) skill 改：中文版只改那幾行，再跑 `check_parity.py --keep`。
- ✅ Step 3 - 改完一份就在日誌記一行；全部改完之後，再跑一次稽核的指令，和這份報告比。
- ✅ Step 4 - 第一批：imp-home、chinese 與 check-skill 的 5 份（2026-11-15）。
- ✅ Step 5 - 第二批：其餘 10 份（2026-11-15）。
- ✅ Step 6 - 第三批：asd-ste 與 gen-skill 的 `README-tw.md`（2026-11-16）。

## 5. 驗證

- 重跑稽核，這 15 份中文版的警告只剩讀過、確定要保留的。
- 每份改過的中文版，`check_parity.py` 都沒有新的 failure。

## 6. 知識

### 適合寫成新 topic

- **照 keep-English 稽核改中文版的譯法**：來源是本 task 的三批。
  - 先重跑 `audit_keep_english.py`，報告寫到 scratchpad；每一行都讀過，指那個 term 的才改。
  - 換字用 script 做：行內 code 與連結目標不動，term 碰到中文字的地方加一個半形空格。
  - 英文與中文之間只隔一個粗體記號時也要加空格：開頭的 `**` 加在前面，結尾的 `**` 加在後面，因為 `check_parity.py` 把粗體記號當成透明。
  - 合成詞換了不通才改句子，例如「腳本化」改成「寫成 script」或「由 script 執行」。
  - 每對都在改之前與改之後跑 `check_parity.py --keep`，比較兩次的警告；RSDC 的中文版再跑 `check_rsdc.py --tw`。
  - 別的 session 也在改的檔，commit 只放 HEAD 加自己的行；改到同一區的，等它 commit。

### 適合併進現有 topic

—

### 不算知識

- 各份中文版的行號與處數，只對這三次稽核有用。
- SkillCompiler-RSDC-tw.md 有 4 行 shared line 的措辭和 template 的中文版不同，`check_rsdc.py --tw` 會警告；要由別的 task 處理。

## 7. 日誌

### 2026-10-20

#### 當天摘要

- 建立
  - 建立：[[keep-english]] 第一次稽核之後開的。

#### 當天成果

- 狀態：尚未開始——2026-10-20 Chore 2 的稽核找到 19 份中文版、264 行警告，還沒改。

### 2026-10-30

#### 當天摘要

- 改 chore 連結
  - [[Task 86]] 把 chore 改用名稱：本檔的 `[[Chore N]]` 連結改成新名稱。

#### 當天成果

- 狀態：尚未開始——2026-10-20 [[keep-english]] 的稽核找到 19 份中文版、264 行警告，還沒改。

### 2026-11-02

#### 當天摘要

- 改連結
  - 連結的目標路徑從 `../.github/` 改成 `../skill-groups/`，字句沒有改（[[Task 97.7]]）。

#### 當天成果

- 狀態：尚未開始——2026-10-20 [[keep-english]] 的稽核找到 19 份中文版、264 行警告，還沒改。

### 2026-11-15

#### 當天摘要

- 重跑稽核
  - 用 261110 版的清單重跑稽核：15 份中文版、159 行；title 改成 261110 版。
- 第一批
  - 動手前問了 8 個問題，見「已決定（2026-11-15）」。
  - 第一批改好 imp-home、chinese 與 check-skill 的 5 份，共 87 處；剩 10 份、72 行。
- 換清單
  - 清單換成 261115 版（[[Task 133]]）：「字彙表」的 4 份、23 行算進還沒改的，剩 12 份、87 行。
- 第二批
  - 第二批：動手前問了 8 個問題，見「已決定（2026-11-15，第二批）」；改好 10 份、91 處，title 改成 261115 版；剩 2 份、5 行，等 [[Task 115]] commit。

#### 當天成果

- 狀態：進行中——第一批改好 5 份、87 處，第二批改好 10 份、91 處；261115 版的稽核只剩 2 份、5 行，在 [[Task 115]] 還沒 commit 的檔裡，等它 commit 再改。

### 2026-11-16

#### 當天摘要

- 換清單
  - 清單換成 261116 版（[[Task 132.1]]），稽核只剩第二批跳過的 2 份、5 行。
- 第三批與結案
  - 第三批：動手前問了 8 個問題，見「已決定（2026-11-16，第三批）」；改好 2 份、6 處，title 改成 261116 版，「7. 知識」照格式填好，本 task 完成。

#### 當天成果

- 狀態：完成——三批改好 14 份中文版、184 處；261116 版的稽核沒有警告，只剩「英文也寫中文」的 1 行。

### 2026-11-27

#### 當天摘要

- 改格式
  - 3 張表格補上 `**表 N：<name>**` 名稱行，表格的內容沒有改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——三批改好 14 份中文版、184 處；261116 版的稽核沒有警告，只剩「英文也寫中文」的 1 行。
