# Task 69 - 盤點 task 檔裡其他 keep-English 譯法，決定 check_tasks.py 要不要掃描
<!-- keep-english: off -->

**Status**：
- 完成——task 檔的 Flagged 譯法換成英文 976 行，不改的加上標記；`check_tasks.py` 對 Flagged 譯法只出 warning，本 workspace 沒有。

**Goal**：
- 盤點 task 檔與摘要表裡其他 keep-English term 的中文譯法，逐個譯法決定改不改，照決定換成英文。
  - 決定規則生效前寫的 task、日誌、標題與摘要表的 Title 各怎麼處理，談譯法本身的地方怎麼排除。
- 決定 `check_tasks.py` 要不要掃描這些譯法，照決定改它的 docstring 與 task-rules 的中英兩份。

**Raised**：
- 2026-10-19，[[Task 68]] 用清單的 Flagged 欄掃過全部 task 檔，發現除了 pairing line，其他 term 也寫成中文；使用者決定另開本 task，`check_tasks.py` 要不要掃描也放在這裡決定。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 68]] - 把 task 檔裡的「配對行」改成 pairing line | 本 task 的來源；它先改了 pairing line 的譯法。 |
| [[Task 63]] - 決定 task、chore 等新詞是否加進 keep-English list | 可能在清單加上 task、chore 等新詞；它先做完的話，本 task 的盤點要包括這些詞。 |
| [[Task 62.1]] - task 與 chore 的規則搬進 common | 把 keep-English 的要求寫進 task-rules。 |

## 1. 背景

- [task-rules.md](../skill-groups/common/rules/task-rules.md) 要求 task 檔像 TW twin 一樣，把 [tw-keep-english.md](../skill-groups/common/references/tw-keep-english.md) 列出的每個 term 留英文。
  這條規則是 2026-10-18 由 [[Task 62.1]] 寫進去的，大部分 task 檔寫在它之前。
- 中文版有兩個工具檢查：chinese skill 的 `check_parity.py --keep`，以及 [[keep-english]] 跑的 `audit_keep_english.py`。
  `audit_keep_english.py` 只看旁邊有 `-tw.md` 的檔，task 檔沒有 TW twin，不在它的範圍；`check_tasks.py` 也不查。

其他關係：

- [[keep-english]]：稽核中文版的 keep-English 譯法；task 檔不在它的範圍。

## 2. 結論

- 2026-11-18 用 `check_parity.py --keep` 的方式重新盤點，task 檔與摘要表有 1579 處 Flagged 譯法，見「盤點（2026-11-18）」。
- 照使用者的決定，一般文字、表格與標題裡的譯法依 term 分批換成英文，共 976 行；日誌與談譯法本身的地方不改。
  每批的做法與不改的行見「收集的資料」的各批；表 1 是各批的行數。
- 一般意思的「步驟」改寫成「做法」，「OAuth 過期」改成「已失效」，[[Task 40]] 的「容器 task」改成「上層 task」，因為它們不是那個 term。
- `check_tasks.py` 多了第 17 項：task 檔的 Flagged 譯法只出 warning，不會 FAIL；談譯法的檔與行用 `<!-- keep-english: off -->` 與 `<!-- keep-english: ok -->` 標記，見「check_tasks.py 的 warning（2026-11-18）」。
- 現在本 workspace 沒有 warning；InvestForge 有 86 個，[CHANGES.md](../skill-groups/common/CHANGES.md) 告訴 Forge 只會看到 warning。

**表 1：各批的行數**

| 批 | 行數 | 檔數 | 標題 | commit |
| --- | --- | --- | --- | --- |
| template | 579 | 96 | 12 | `5b62d7c` |
| script | 88 | 32 | 1 | `3edc86f` |
| step | 84 | 44 | 2 | `c5ddf50` |
| glossary | 46 | 18 | 1 | `fe4baea` |
| term | 32 | 20 | 0 | `71b9e44` |
| placeholder | 46 | 12 | 1 | `9072148` |
| commit | 35 | 25 | 0 | `845101d` |
| stale | 28 | 12 | 1 | `5fb6828` |
| inline code | 13 | 12 | 0 | `c11b333` |
| 最後一批 | 16 | 10 | 0 | `1240c2d` |
| 加檢查時清掉的 | 9 | 7 | 0 | `d355820` |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 盤點

[[Task 68]] 改完之後，用清單 261018 版的 Flagged 欄比對全部 task 檔與摘要表的全文，不算本 task 與 Task 68。
比對時較長的譯法先比，所以「術語表」不算進「術語」；fenced block、inline code 與談譯法本身的地方都算進去了。

- 共 963 處：task 檔 949 處，分布在 73 個檔；摘要表 14 處。
- 最多的是「範本」（template）541、「腳本」（script）105、「術語」（term）66、「提交」（commit）39、「佔位符」（placeholder）37、「步驟」（step）32、「過期」（stale）27、「行內程式碼」（inline code）23、「角色」（role）18、「術語表」（glossary）14。
- 2026-10-18 以後提出的 task 有 100 處，之前的有 849 處；在日誌裡的有 59 處。
- 有些是在談譯法本身，不是寫錯，例如 [[Task 48]] 的「術語」、[[Task 9]] 的「確定性」與「工作流程」。

#### 粗算

[[Task 70]] 結案後，用清單 261116 版的 Flagged 欄比對全部 task 檔與摘要表的全文，不算本 task 與 [[Task 68]]。
算法比 10-19 粗：fenced block、inline code、標題與談譯法本身的地方都算進去，所以只當參考，正式的數字等「4. 要做的」第 1 項重新盤點。

- 共約 1600 處，分布在 160 個檔；10-19 是 963 處、73 個檔加摘要表。
- 數字變多有三個原因：10-19 之後多了一百多個 task 檔；清單從 261018 換到 261116，Flagged 的譯法有 110 個；這次的算法比較粗。
- 表 2 是處數最多的 10 個 term，Flagged 譯法依 term 合計。

**表 2：處數最多的 10 個 term**

| term | 處數 |
| --- | --- |
| template | 819 |
| script | 166 |
| step | 122 |
| glossary | 109 |
| term | 87 |
| placeholder | 54 |
| commit | 44 |
| stale | 42 |
| identifier | 37 |
| inline code | 25 |

#### 盤點

照「4. 要做的」第 1 項，用 chinese skill 的 `scan_md.py` 裡 `check_parity.py --keep` 用的函式重新盤點：只看 prose，排除 fenced block、標題、inline code 與連結目標；清單是 261116 版，不算本 task 與 [[Task 68]]。
task 檔的 `#` 標題與摘要表的 Title 欄另外算。
同一行裡，較長的譯法先比，所以「術語表」不算進「術語」。

- 共 1579 處，分布在 160 個檔；task 檔共 190 個。
- 一行有引號「」包著的譯法，或一行含「譯」字，算成談譯法本身；這個判斷會有誤判，改之前要人看過。
- 一般文字與表格裡的 1130 處，2026-10-18 之前提出的 task 有 668 處，之後的有 462 處。
- 表 3 是各類的處數，表 4 是一般文字、表格與日誌裡處數最多的譯法。

**表 3：各類的處數**

| 類 | 處數 |
| --- | --- |
| 一般文字 | 1008 |
| 表格 | 122 |
| 日誌 | 105 |
| 談譯法本身 | 299 |
| 標題（task 檔與摘要表） | 45 |

**表 4：處數最多的譯法（一般文字、表格與日誌）**

| term | 譯法 | 處數 |
| --- | --- | --- |
| template | 範本 | 681 |
| script | 腳本 | 112 |
| step | 步驟 | 94 |
| template | 模板 | 62 |
| placeholder | 佔位符 | 48 |
| commit | 提交 | 44 |
| term | 術語 | 35 |
| glossary | 字彙表 | 32 |
| stale | 過期 | 31 |
| inline code | 行內程式碼 | 25 |
| glossary | 術語表 | 23 |

#### 已決定

- 改一般文字與表格裡的譯法；日誌記的是當時的寫法，談譯法本身的地方本來就要寫中文，這兩類不改。
- 標題也改，task 檔的 `#` 標題與摘要表的 Title 欄在同一個 commit 一起改。
- 已完成與取消的 task 檔也改：規則適用於每一份 task 檔，換字不改意思。
- 依 term 分批，從 template 開始；同一個譯法一次改完，每批一個 commit。
- 每一批改之前，先把要改的例子與認定為談譯法本身、不改的行列給使用者看。
- `check_tasks.py` 掃描 task 檔裡的 Flagged 譯法，只出 WARN，不讓舊檔 FAIL；談譯法本身的行用同樣的規則排除。
  這是 common 的 script，Forge 也會看到 WARN，所以 [CHANGES.md](../skill-groups/common/CHANGES.md) 要加一筆，說明只是 WARN。

#### template

- 「範本」與「模板」改成 template，旁邊是中文字時加一個半形空白，例如「STE 範本的寫法」改成「STE template 的寫法」。
- 使用者看過例子之後另外決定：
  - 引號裡的也改，例如 [[Task 32]] 的「範本的後續」；被引號指名的節標題一起改，例如 [[Task 18.8]] 的「App 範本」那一節。
  - [[Task 10]] 有 2 行同時談到譯法、也真的用到這個詞，只改其中的詞。
- 結果：96 個 task 檔改了 579 行，摘要表改了 12 個標題；日誌的 69 行與談譯法本身的 12 行沒有改，例如 [[Task 11]] 與 [[Task 132]] 系列記下譯法改了的那幾行。
- `check_tasks.py` 是 PASS；每個改過的檔用 reformat_md.py 比過，沒有多出要重排的行。
- commit 是 `5b62d7c`。

#### script

- 「腳本」與「指令碼」改成 script，引號裡的也改，做法和 template 那一批相同。
- 使用者決定，在數譯法的行不改：[[Task 73]] 整份，以及 [[Task 34]] 第 51、55 行。
- 結果：32 個 task 檔改了 88 行，標題改了 [[Task 62.2]] 一個，摘要表跟著改；談譯法本身的 55 行與日誌的 8 行沒有改。
- `check_tasks.py` 是 PASS；改過的檔用 reformat_md.py 比過，沒有多出要重排的行。
- commit 是 `3edc86f`。

#### step

- 「步驟」有一半是一般意思的做法，例如安裝、發佈的步驟與「### 步驟」小節，不是 skill 的 step。
- 使用者決定：指 skill 的 step 換成 step；一般意思改寫成「做法」，「做法」不通的地方另外改寫，例如「七個有編號的項目」「原本第 2、3 項」。
  [[Task 9]] 第 48 行在列警告，不改；[[Task 73]] 整份照上一批的決定不改。
- 結果：44 個 task 檔改了 84 行，31 行換成 step、53 行改寫成中文；[[Task 104]] 與 [[Task 97.5]] 的標題改成「做法」，摘要表跟著改。
- `check_tasks.py` 是 PASS；改過的檔用 reformat_md.py 比過，沒有多出要重排的行。
- commit 是 `c5ddf50`；[[Task 132.11]] 當時有別的 session 的改動，沒有放進這個 commit，它本來也沒有這個詞。

#### glossary

- 「字彙表」「術語表」與「詞彙表」改成 glossary。
- 不改的：[[Task 133]] 整份，它在討論「字彙表」這個譯法；[[Task 73]] 整份；談譯法本身的 48 行與日誌的 3 行。
- 結果：18 個 task 檔改了 46 行，[[Task 81]] 的標題改成「glossary：Agency、Gestalt 與 Forge」，摘要表跟著改。
- 改過的檔用 reformat_md.py 比過，沒有多出要重排的行；`check_tasks.py` 唯一的 FAIL 是別的 session 還沒 commit 的 [[Task 132.11]]。
- commit 是 `fe4baea`。

#### term

- 「術語」與「技術詞」改成 term；「術語表」是 glossary 的譯法，不算進這一批，留下的都在談譯法本身。
- 不改的：[[Task 43]] 整份，它在講把 technical term 改稱 term，標題也是；[[Task 48]]、[[Task 73]] 與 [[Task 133]] 整份；談譯法本身的 38 行與日誌的 2 行。
- 結果：20 個 task 檔改了 32 行，沒有標題要改。
- 改過的檔用 reformat_md.py 比過，沒有多出要重排的行。
- commit 是 `71b9e44`。

#### placeholder

- 「佔位符」改成 placeholder。
- 不改的：[[Task 11]] 第 29、30 行在列譯法（「佔位符 → placeholder」）；[[Task 73]] 與 [[Task 133]] 整份。
- 結果：12 個 task 檔改了 46 行，[[Task 15]] 的標題改成「把其餘 template 與 skill 的 placeholder 改成大括號寫法」，摘要表跟著改。
- 改過的檔用 reformat_md.py 比過，沒有多出要重排的行。
- commit 是 `9072148`。

#### commit

- 「提交」改成 commit，當動詞用的與當決定項目標籤用的都改，例如「只提交檔頭那一行」改成「只 commit 檔頭那一行」。
- 結果：25 個 task 檔改了 35 行；沒有標題要改，也沒有談譯法本身的行。
- 改過的檔用 reformat_md.py 比過，沒有多出要重排的行。
- commit 是 `845101d`。

#### stale

- 「過期」改成 stale；使用者決定，當動詞用的寫成「變成 stale」，「沒過期」寫成「不是 stale」。
- [[Task 99]] 的「OAuth 過期」是憑證到期，不是 stale，改成「OAuth 已失效」；[[Task 9]] 第 48 行在列警告，不改。
- 結果：12 個 task 檔改了 28 行，[[Task 55]] 的標題改成「建立依賴巡檢的 chore：定期找出檔頭紀錄 stale 的文件」，摘要表跟著改。
- 改過的檔用 reformat_md.py 比過，沒有多出要重排的行。
- commit 是 `5fb6828`。

#### inline code

- 「行內程式碼」改成 inline code。
- 不改的：[[Task 11]] 第 29、30 行在列譯法；日誌的 10 行。
- 結果：12 個 task 檔改了 13 行，沒有標題要改；改過的檔用 reformat_md.py 比過，沒有多出要重排的行。
- commit 是 `c11b333`。

#### 最後一批

- identifier、caller、pairing line、role、twin、metadata、container 與 non-breaking space 合成一批。
- 不改的：[[Task 130]] 與 [[Task 43]] 整份、[[Task 11]] 第 31–33 行、[[Task 34]] 第 29、52 行，都在談譯法；[[Task 41]] 第 130 行的「角色」是字典的字類，不是系統的 role。
- [[Task 40]] 的「容器 task」是放 sub task 的上層 task，不是 C4 的 container，使用者決定寫成「上層 task」。
- 結果：10 個 task 檔改了 16 行；twin 與 metadata 留下的都在談譯法，沒有要改的。
- 改過的檔用 reformat_md.py 比過，沒有多出要重排的行。
- commit 是 `1240c2d`。

#### check_tasks.py 的 warning

- 使用者的決定：
  - 範圍和換字時一樣：標題、一般文字與表格；不看日誌、fenced block、其他標題、inline code、連結目標，以及談譯法本身的行。
  - 專門談譯法的檔在標題下一行加 `<!-- keep-english: off -->`；單一行加 `<!-- keep-english: ok -->`。
  - 印一個 `[WARN]`，每個檔一行，最多列 5 處；verdict 仍是 PASS，後面寫出 warning 的數目。
  - docstring、task-rules 的中英兩份與 CHANGES.md 都寫上說明。
- 第一次跑有 90 個 warning：
  - [[Task 43]]、[[Task 48]]、[[Task 69]]、[[Task 73]]、[[Task 130]] 與 [[Task 133]] 加上 off 標記。
  - 各批刻意不改的行加上 ok 標記：[[Task 9]]、[[Task 11]]、[[Task 34]]、[[Task 41]]、[[Task 100.7]]、[[Task 100.11]] 與 [[Task 136]]。
  - 還有 9 行是前面各批沒有涵蓋的 term 或漏掉的行，照換：MD report、external input、fenced block、caller、template 與 term。
- ok 標記原本加在行尾，但行尾不再是句號，reformat_md.py 會把下一行接上來；所以改放在清單符號或縮排之後。
- 本 workspace 沒有 warning；拿同一支 script 試 InvestForge，有 86 個 warning，verdict 仍是 PASS。
- task-rules.md 的說明原本加在原來那一條裡，那一段變成 7 句，`check_ste.py` FAIL；改成自己一條之後 PASS。
  rendering 與 list marker 加進 Technical words；clean-checkpoints 的 README 重記 task-rules.md。
- commit 是 `d355820`（script 與標記）與 `f73dd9b`（task-rules、中文版、README 與 CHANGES.md）。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 用和 `check_parity.py --keep` 相同的方式重新盤點：只看 prose，排除 fenced block、標題、inline code 與連結目標，談譯法本身的地方另外列出。
- ✅ Step 2 - 逐個譯法決定改不改，以及規則生效前寫的 task、日誌與摘要表的 Title 各怎麼處理。
- ✅ Step 3 - 決定 `check_tasks.py` 要不要掃描：只 WARN 還是 FAIL、談譯法本身的地方怎麼排除；或讓 `audit_keep_english.py` 也稽核 task 檔。
  `check_tasks.py` 在 common 裡，改了它，用 common 的 InvestForge 也會跟著被檢查。
- ✅ Step 4 - 照決定改；改了 `check_tasks.py`，就一併改它的 docstring 與 task-rules 的中英兩份。

## 5. 驗證

- 重新盤點，留下的譯法都是決定不改的。
- `check_tasks.py` PASS。
- 2026-11-18 結案時：`check_tasks.py` 是 PASS，第 17 項沒有 warning，所以留下的譯法都在加了標記、決定不改的地方；task-rules.md 的 `check_ste.py` 是 PASS，與中文版的 `check_parity.py` 是 0 failure。

## 6. 知識

### 適合寫成新 topic

- **標題**：把 task 檔裡的中文譯法換回英文 term
  **內容**：照 keep-English list 的 Flagged 欄，依 term 分批換，每批先列出要改的與不改的行給人看。
  不改的有三種：日誌、談譯法本身的行，以及在數譯法的表格與清單。
  同一個中文詞不一定是那個 term，例如一般意思的「步驟」、憑證的「過期」、放 sub task 的「容器」，這些改寫成別的中文，不換成英文。
  換字時，比對要先比長的譯法，例如「術語表」要先於「術語」，否則會換出「term表」。
  **出處**：本 task 的「template」到「最後一批」各節。

### 適合併進現有 topic

—

### 不算知識

- reformat_md.py 會把不以句號結尾、又夠長的行接到下一行，所以行內的 HTML 註解標記不能放在行尾。
- 有一批的 commit message 一開始寫錯行數，用 `git commit --amend` 改了訊息；commit 前應該先算好數字。

## 7. 日誌

### 2026-10-19

#### 當天摘要

- 建立
  - 建立：[[Task 68]] 掃過全部 task 檔時發現，使用者決定另開，`check_tasks.py` 的掃描也放在這裡。

#### 當天成果

- 狀態：尚未開始——task 檔與摘要表約有 960 處寫了 keep-English list 的 Flagged 譯法，還沒決定哪些要改，也沒有工具檢查 task 檔。

### 2026-10-30

#### 當天摘要

- 改 chore 連結
  - [[Task 86]] 把 chore 改用名稱：本檔的 `[[Chore N]]` 連結改成新名稱。

#### 當天成果

- 狀態：尚未開始——task 檔與摘要表約有 960 處寫了 keep-English list 的 Flagged 譯法，還沒決定哪些要改，也沒有工具檢查 task 檔。

### 2026-11-02

#### 當天摘要

- 改連結
  - 連結的目標路徑從 `../.github/` 改成 `../skill-groups/`，字句沒有改（[[Task 97.7]]）。

#### 當天成果

- 狀態：尚未開始——task 檔與摘要表約有 960 處寫了 keep-English list 的 Flagged 譯法，還沒決定哪些要改，也沒有工具檢查 task 檔。

### 2026-11-18

#### 當天摘要

- 粗算
  - 用清單 261116 版粗算：「3. 過程」加上「粗算（2026-11-18）」與表 2，Status 的處數改成約 1600 處。
- 盤點
  - 開始做：照第 1 項正式盤點，「3. 過程」加上「盤點（2026-11-18）」、表 3、表 4 與「已決定（2026-11-18）」；Status 改成進行中。
- 換字：template、script、step
  - template 這一批改好並 commit（`5b62d7c`）：「3. 過程」加上「template（2026-11-18）」。
  - script 這一批改好並 commit（`3edc86f`）：「3. 過程」加上「script（2026-11-18）」。
  - step 這一批改好並 commit（`c5ddf50`）：「3. 過程」加上「step（2026-11-18）」。
- 換字：glossary、term、placeholder、commit、stale
  - glossary 這一批改好並 commit（`fe4baea`）：「3. 過程」加上「glossary（2026-11-18）」。
  - term 這一批改好並 commit（`71b9e44`）：「3. 過程」加上「term（2026-11-18）」。
  - placeholder 這一批改好並 commit（`9072148`）：「3. 過程」加上「placeholder（2026-11-18）」。
  - commit 這一批改好並 commit（`845101d`）：「3. 過程」加上「commit（2026-11-18）」。
  - stale 這一批改好並 commit（`5fb6828`）：「3. 過程」加上「stale（2026-11-18）」。
- 換字：inline code 與最後一批
  - inline code 這一批改好並 commit（`c11b333`）：「3. 過程」加上「inline code（2026-11-18）」。
  - 最後一批改好並 commit（`1240c2d`）：「3. 過程」加上「最後一批（2026-11-18）」。
- 加 check_tasks.py 的 warning
  - `check_tasks.py` 加上第 17 項 warning，task-rules 與 CHANGES.md 跟著改（`d355820`、`f73dd9b`）：「3. 過程」加上「check_tasks.py 的 warning（2026-11-18）」。
- 結案
  - 結案：Status 改成完成，「2. 結論」加上表 1，「4. 要做的」四項打勾，「5. 驗證」記下結果，「7. 知識」寫了三節。

#### 當天成果

- 狀態：完成——task 檔的 Flagged 譯法換成英文 976 行，不改的加上標記；`check_tasks.py` 對 Flagged 譯法只出 warning，本 workspace 沒有。

### 2026-11-27

#### 當天摘要

- 改格式
  - 拿掉 `3. 規劃` 的 1 個 date stamp，日期已在日誌的 day section 裡，意思沒有改（[[Task 158.4]]）。
  - 表號照表格在檔案中的位置重編，內文引用的表號跟著改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——task 檔的 Flagged 譯法換成英文 976 行，不改的加上標記；`check_tasks.py` 對 Flagged 譯法只出 warning，本 workspace 沒有。
