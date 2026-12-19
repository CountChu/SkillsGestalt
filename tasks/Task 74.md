# Task 74 - 修正 compile-skill 兩支 script 的三個缺陷

**Status**：
- 完成——三個缺陷都修好了，第 1 個在 2026-11-15，第 2、3 個在 2026-11-16；SkillCompiler-RSDC 的 4.5 Defects 現在只寫「None known.」。

**Goal**：
- 修正 SkillCompiler-RSDC 的 4.5 Defects 列出的三個缺陷：`scan_source.py` 讀取 Skill Source 兩次、`check_compiled.py` 不檢查 stale 執行寫了什麼、無法解析的 stale script 被回報成檢查失敗。
  - 每個缺陷先做出能重現它的執行，再改程式，改之後不再發生。
  - 改好一個就從 4.5 Defects 拿掉，4.4 那一列跟著改，twin 照 chinese skill 更新。
  - 照 compile-skill 的 README 改並做它列出的檢查，`check_rsdc.py --rsdc` 與中英對照都 PASS。

**Raised**：
- 2026-10-20，[[Task 18.2]] 對齊 SkillCompiler-RSDC 時讀程式碼看到三處和文件不一致；使用者決定列進 4.5 Defects，另開 task 改程式。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 18.2]] - SkillCompiler-RSDC | 對齊 SkillCompiler-RSDC 時發現這三處，寫進 4.5 Defects。 |
| [[Task 77]] - 拆出 SKILL-Compile.md，並替 compile-skill 寫 README | compile-skill 從此有 README，RSDC 的指紋記在 README；它涵蓋 4.4，所以改 4.4 那一列時會變成 CHANGED，4.5 則不在其中。 |
| [[Task 75]] - 讓 check_rsdc.py 與 depends_on.py 分辨範例引用 | gen-rsdc-skill 記下的 RSDC 指紋只涵蓋 §2.3，本 task 改 4.4、4.5 不影響它。 |
| [[Task 132.2]] - check-rsdc 檢查讀寫表、System Context 與第 3 章的 view | [[Task 132.1]] 換了 RSDC template，`check_rsdc.py` 在它改好之前對 SkillCompiler-RSDC 以 2 結束；第 2、3 個缺陷因此改用 1faa402 的環境做「驗證」要的 RSDC 檢查。 |

## 1. 背景

[SkillCompiler-RSDC.md](../skill-groups/archived/skills/compile-skill/references/SkillCompiler-RSDC.md) 的 4.5 Defects 列出程式做了第 2 章說不該做的事的地方。
這三處都是讀程式碼時看到的，還沒在執行中觀察到。
本 task 改 [scan_source.py](../skill-groups/archived/skills/compile-skill/scripts/scan_source.py) 與 [check_compiled.py](../skill-groups/archived/skills/compile-skill/scripts/check_compiled.py)，改好之後把缺陷從 4.5 拿掉。

## 2. 結論

- 三個缺陷都改好了，見表 1。
  Source Scanner 現在只讀一次 Skill Source，指紋描述的就是它判斷的那份內容。
  Contract Checker 讓 stale 副本的兩次執行在它們自己的空資料夾跑，跑完也查它們寫了什麼。
  script 無法解析時，Contract Checker 改從它的記號讀指紋，仍然先比指紋，所以 stale 又有語法錯誤的 script 以 `4` 結束，不再是 `1`。
- 也修好 Contract Checker 讀 script 時會當掉的兩種情況：不是 UTF-8 的 script 以 `64` 結束，含 NUL 字元的 script 當成無法解析，見表 2。
- SkillCompiler-RSDC 與中文版的 4.5 Defects 現在只有一行「None known.」與「目前沒有已知缺陷。」。
- 各缺陷的做法與驗證，見「收集的資料」的「第 1 個缺陷（2026-11-15）」、「第 2 個缺陷（2026-11-16）」與「第 3 個缺陷（2026-11-16）」。

**表 1：三個缺陷**

| 缺陷 | 程式 | 狀態 |
|---|---|---|
| Source Scanner 讀取 Skill Source 兩次 | `scan_source.py` | ✅ 2026-11-15 修好，4.5 Defects 拿掉這一項 |
| Contract Checker 不檢查 stale 執行寫了什麼 | `check_compiled.py` | ✅ 2026-11-16 修好，4.5 Defects 拿掉這一項 |
| 無法解析的 stale script 被回報成檢查失敗 | `check_compiled.py` | ✅ 2026-11-16 修好，4.5 Defects 拿掉這一項，清單換成「None known.」 |

**表 2：第 3 個缺陷改了哪些情況的結束碼**

| script 的情況 | 改之前 | 改之後 |
|---|---|---|
| stale，又無法解析 | `1`，`script parses` FAIL | `4`，stale |
| 無法解析，也讀不到指紋 | `1`，`script parses` FAIL | `4`，照 2.5 沒有指紋就是 stale |
| 不是 stale，但無法解析 | `1`，`script parses` FAIL | `1`，先印指紋相符，再印 `script parses` FAIL |
| 含 NUL 字元 | 當掉，印 traceback，`1` | 照上面三列，當成無法解析 |
| 不是 UTF-8 | 當掉，印 traceback，`1` | `64`，cannot read，和 Skill Source 讀不了時一樣 |
| 能解析 | 照常檢查 | 不變，輸出逐字相同 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 讀程式碼看到的

- **Source Scanner 讀取 Skill Source 兩次**：`scan()` 先以 `read_text()` 讀取要判定的文字，再由 `source_fingerprint()` 重新讀取檔案算 fingerprint。
  兩次讀取之間若有變更，fingerprint 就屬於另一份來源，違反 2.5 Source Fingerprint；3.2 的 Source Scanner 第 1 步也寫「讀取一次」。
- **Contract Checker 不檢查 stale 執行寫了什麼**：它先確認執行處仍是空的，之後才在同一處執行 stale 副本兩次，所以那兩次有沒有寫檔沒被檢查到。
  2.3 規定 refusal 什麼都不寫；4.4 Verification Obligations 的「Introspection and refusals write nothing」那一列，已寫明 stale 的兩次不在檢查之內。
- **無法解析的 stale script 被回報成檢查失敗**：它先解析 script，才讀記錄的 fingerprint；script 無法解析時以 `1` 結束。
  照 2.7 CLI，stale 的 script 要以 `4` 結束、其他都不檢查，因為 stale 的 script 要重新編譯，而不是修正。

#### 第 1 個缺陷

使用者回答了兩輪共 8 個問題，都照建議：

- **修法**：`scan()` 讀一次 bytes、以 UTF-8 解碼、去掉 BOM、把換行統一成 LF，判斷與指紋都用這份文字；`source_fingerprint()` 保留，改成共用同一套轉換，對外用法不變。
- **重現程式**：放在暫存區，不進 repo。
- **RSDC**：只拿掉 4.5 的第一項；4.4 沒有對應的那一列，不加列；3.2 Source Scanner 的第 1 步本來就寫「讀取一次」。
- **docstring**：scan_source.py 原本寫 check_compiled.py import `source_fingerprint()`，實際上 import 的是 `scan()`，順手改正。
- **驗證**：用新舊兩版對每一份 SKILL.md 各跑一次，不跑完整的 `/check-skill`。
- **CHANGES.md 不記**：Forge 不用做任何事，檢查的結果也不會改變。
- **本 task 的兩處過時寫法一起改正**，一個 commit。

新增兩個函式：`source_text()` 讀一次檔並做轉換，`text_fingerprint()` 算 SHA-256；`scan()` 用 `source_text()` 讀檔，指紋取自同一份文字。
check_compiled.py 透過 `scan()` 取得指紋，所以它也一起修好。
重現程式在 scanner 第一次讀 SKILL.md 之後立刻改檔：HEAD 版讀了兩次，判斷的是只有 Step 0 的原本內容，指紋卻是改過之後的；改過的版本只讀一次，指紋對得上判斷的內容。
workspace 裡的 31 份 SKILL.md，新舊兩版的輸出與 exit status 完全相同；每一份的 `scan()` 與 `source_fingerprint()` 都算出同一個指紋；check_compiled.py 照常載入。
SkillCompiler-RSDC 拿掉 4.5 的第一項之後，`check_rsdc.py --rsdc` 單獨 PASS，30 項通過；中英對照 PASS，14 項通過、1 個警告；中文版的 `diff_md.py --verify` PASS。

#### 第 2 個缺陷

使用者回答了兩輪共 7 個問題，都照建議：

- **修法**：stale 副本的兩次執行改在另一個新的空資料夾跑，跑完多查一項 `no stale run wrote anything`；原本的 `no run wrote into its working directory` 不動。
- **副本的資料夾也查**：兩次執行之前先記下副本資料夾的狀態，跑完再比一次，用的是比對 skill 資料夾的同一個 `snapshot()`；它只看檔案、不看空資料夾，兩邊一樣，不在這次的範圍。
- **重現程式**：在暫存區手寫一個最小的 skill，不進 repo。
- **RSDC**：3.2 的 Contract Checker 第 4 步補一句這兩次在哪裡跑、跑完查什麼，4.4 那一列不再排除 stale 的兩次，4.5 拿掉這一項。
- **CHANGES.md 記一筆**：Forge 編好的 script 可能因為新的一項而 FAIL。
- **驗證**：另外用新舊兩版檢查 InvestForge 的 report-inv-week/skill.py；不另外編 throwaway skill，也不跑完整的 `/check-skill`，因為 Compiled Script 該做的事沒有變。
- **一個 commit**，記錄照第 1 個缺陷的做法。

重現用的 skill 有一個 Deterministic step 與一個 Cognitive step，正常的版本遵守所有約定。
另外三個壞版本在 stale 時寫東西：把 `stale.log` 寫進執行處、寫在 script 旁邊，以及 Step 1 在查指紋之前先建 `out/`。
三個壞版本拒絕時確實都寫了東西，也都以 `4` 結束、標準輸出是空的；HEAD 版的 check_compiled.py 對四個版本都判 PASS。
改過的版本對正常的版本仍判 PASS，只多一行；三個壞版本都只有新的一項 FAIL，分別寫出 `where it ran: stale.log`、`in its directory: stale.log` 與 `where it ran: out`。
InvestForge 的 report-inv-week/skill.py 用新舊兩版都是 0 failure，新的一項也是 PASS，那邊的檔與 git 狀態都沒有變。
compile SOP 的 Step 2 規定每次呼叫第一件事就是查指紋，和新的檢查一致，不用改；compile-skill README 與中文版記的 `[[SkillCompiler-RSDC]]` 重記成 `39356607a5dd`。
中文版以 INCREMENTAL 更新，`check_parity.py` 0 failure，2 個警告在沒有改到的兩行上，是 RSDC template 中文版的措辭，HEAD 也有；`diff_md.py --verify` PASS。
`check_rsdc.py` 對改過的 RSDC 與 HEAD 的 RSDC 都以 2 結束，因為 [[Task 132.1]] 換了 RSDC template，它要找的「How to read the diagram:」不在新 template 裡。
所以改用 1faa402 的環境檢查：改前改後單獨都是 30 項通過，中英對照都是 13 項通過、1 個警告，只差行數與警告的行號。

#### 第 3 個缺陷

使用者回答了兩輪共 8 個問題，都照建議：

- **修法**：script 能解析，就照舊從語法樹讀指紋；不能解析時，改用 Python 的 tokenize 從記號讀。
  先比指紋：stale 就以 `4` 結束，不是 stale 才記 `script parses` FAIL、以 `1` 結束。
- **讀法**：用 tokenize，只認第 0 欄開頭、指定成一個字串的那一行，字串與註解裡的字不會被誤認；錯誤若在指紋那行之前，例如沒關的三引號，就讀不到。
- **讀不到指紋**：照 2.5 當成 stale，以 `4` 結束；有兩行指紋時取第一行，和 `recorded()` 一樣。
- **相鄰的兩種當掉一起修**：讀不了或不是 UTF-8 的 script 以 `64` 結束，和 Skill Source 讀不了時一樣；含 NUL 字元的 script 當成無法解析。
  2.7 本來就這樣規定，RSDC 不用為此改。
- **RSDC**：只改 4.5，清單照 RSDC template 換成一行「None known.」；3.2 的 Contract Checker 第 2 步與 4.4 那一列本來就寫指紋先查，不改。
- **驗證**：暫存區重現加回歸；不跑完整的 `/check-skill`，也不編 throwaway skill，因為 Compiled Script 該做的事沒有變。
- **CHANGES.md 不記**：Forge 不用做任何事，也不會多出 FAIL。
- **收尾**：三個缺陷都修好，本 task 改成完成，一個 commit。

改之前先在暫存區重現：用第 2 個缺陷的 demo-good 做不是 stale 或 stale、語法正常或語法壞了的四種組合，只有「stale、語法壞了」錯，以 `1` 結束，印 `script parses` FAIL。
4.5 原本寫這個缺陷只在讀程式碼時看到，這次確定執行時也會發生。
另外試出兩種讓 Contract Checker 當掉的 script：有不是 UTF-8 的位元組時是 `UnicodeDecodeError`，有 NUL 字元時是 Python 3.10 的 `ValueError`，兩種都印 traceback、以 `1` 結束。

新增 `recorded_in_tokens()`：從 script 的記號，找出第 0 欄以 `NAME =` 或 `NAME: <annotation> =` 開頭的第一行，讀出它指定的字串；記號讀到第一個錯誤為止。
`main()` 先讀 script 的文字，讀不了就以 `64` 結束；能解析就用 `recorded()`，不能解析就用 `recorded_in_tokens()`；比完指紋，不是 stale 又無法解析，才記 `script parses` FAIL。
module docstring 跟著改：說明無法解析時從記號讀指紋，stale 時連能不能解析都不查，`64` 也包含不是 UTF-8 的檔。
Python 3.15.2 的 tokenize 遇到 NUL 字元就停，指紋上方有 NUL 時讀不到，3.10.21 則讀得到；所以讀記號之前先把 NUL 換成空白，兩版的結果就一樣。

demo-good 的 18 種改法，新版全部和預期一樣。
舊版有 6 種把該以 `4` 結束的判成 `1`，有 5 種直接當掉，其餘 7 種和新版相同。
讀法另外單獨試了 17 種寫法，Python 3.10.21 與 3.15.2 都和預期一樣，包括：衝突標記在指紋上方、沒關的括號在上方、docstring 裡的假指紋、型別註記、只有註記沒有值，以及指紋上方的 NUL。
回歸：demo-good、第 2 個缺陷的三個壞版本與 InvestForge 的 report-inv-week/skill.py，新舊兩版的輸出逐字相同，結束碼也相同。
這 5 支 script 用 `recorded()` 與 `recorded_in_tokens()` 讀出的 `SOURCE_SHA256` 與 `COMPILED_AT` 都相同，記的指紋也和 `scan_source.py` 算的一樣；InvestForge 的檔與 git 狀態都沒有變。

SkillCompiler-RSDC 的 4.5 拿掉這一項，清單換成一行「None known.」，和 Home-RSDC 的寫法一樣。
中文版以 INCREMENTAL 更新成「目前沒有已知缺陷。」，`check_parity.py` 0 failure，2 個警告和第 2 個缺陷時一樣在沒有改到的兩行上；`diff_md.py --verify` PASS。
compile-skill README 記的 `[[SkillCompiler-RSDC]]` 只涵蓋 compile SOP 依據的章節，不含 4.5，`depends_on.py check` 仍是 UNCHANGED，不用重記。
同一個 README 記的 DFD.md 是 CHANGED，那是 [[Task 132.7]] 改了 DFD.md，不是本 task 的事。
`check_rsdc.py` 對 SkillCompiler-RSDC 仍以 2 結束，原因和第 2 個缺陷時一樣；在 1faa402 的環境，改前改後單獨都是 30 項通過，中英對照都是 13 項通過、1 個警告，只差行數。
`reformat_md.py --mode clean` 對改前改後的中英兩份都沒有改動。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 先讀 compile-skill 的 [README.md](../skill-groups/archived/skills/compile-skill/README.md) 與 [skill-writing.md](../skill-groups/common/rules/skill-writing.md)，照 README 的「When the Skill Is Changed」改，並做它列出的檢查。
- ✅ Step 2 - 每個缺陷先做出能重現它的執行，再改程式。
- ✅ Step 3 - 改好一個，就把它從 4.5 Defects 拿掉；4.4 那一列的 Proven by 跟著改，中文版照 [chinese](../skill-groups/common/skills/chinese/SKILL.md) skill 更新。

三個缺陷都照第 2、3 項做完：第 1 個在 2026-11-15，第 2、3 個在 2026-11-16。

## 5. 驗證

- 三個缺陷改之前都能重現，改之後都不再發生。
- `check_rsdc.py --rsdc` 單獨檢查與中英對照都 PASS；compile-skill 的 README 與中文版記下的 `[[SkillCompiler-RSDC]]` 指紋若變了，讀過 SKILL-Compile.md、確認它仍成立之後重記。
- `scan_source.py` 與 `check_compiled.py` 對同一份 Skill Source 的 fingerprint 仍然一致。

## 6. 知識

### 適合寫成新 topic

- **從無法解析的 Python 檔讀出常數**
  - 內容：`ast.parse` 遇到語法錯誤就什麼都不給，`tokenize.generate_tokens` 則會先給出錯誤之前的記號，所以錯誤上方的 `NAME = "..."` 仍讀得到，字串與註解裡的字也不會被誤認。
    Python 3.12 以後的 tokenize 改用 C 寫的 tokenizer，遇到 NUL 字元就停，先把 NUL 換成空白，才讀得到它後面的記號。
    `ast.parse` 遇到 NUL 字元，在 Python 3.10 丟的是 `ValueError`，不是 `SyntaxError`，3.12 起才改成 `SyntaxError`；只接 `SyntaxError` 的程式在 3.10 會當掉。
  - 來源：本 task 的第 3 個缺陷，在 Python 3.10.21 與 3.15.2 實際跑過；3.12 這個版本號依的是 Python 的更新說明，沒有用 3.12 跑過。

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-10-20

#### 當天摘要

- 提出
  - 提出：[[Task 18.2]] 讀程式碼時看到三處和文件不一致，使用者決定另開 task 改程式。

#### 當天成果

- 狀態：尚未開始——SkillCompiler-RSDC 的 4.5 Defects 列出的三個缺陷，程式都還沒改。

### 2026-11-02

#### 當天摘要

- 改連結
  - 連到的 `skills/CLAUDE.md` 已刪除，內容搬進 `AGENTS-tmp.md` 的 Skills 一節；連結改成 inline code，字句沒有改（[[Task 97.2]]）。
  - 連結的目標路徑從 `../.github/` 改成 `../skill-groups/`，字句沒有改（[[Task 97.7]]）。

#### 當天成果

- 狀態：尚未開始——SkillCompiler-RSDC 的 4.5 Defects 列出的三個缺陷，程式都還沒改。

### 2026-11-15

#### 當天摘要

- 修第 1 個缺陷
  - 開始做：使用者回答了兩輪共 8 個問題；重現並修好第 1 個缺陷，SkillCompiler-RSDC 與中文版的 4.5 拿掉這一項。

#### 當天成果

- 狀態：尚未開始——SkillCompiler-RSDC 的 4.5 Defects 列出的三個缺陷，程式都還沒改。

### 2026-11-16

#### 當天摘要

- 記下第 1 個缺陷
  - 記下第 1 個缺陷的做法與結果；「要做的」第 1 項與「驗證」改成 compile-skill 的 README，那份 README 是 [[Task 77]] 之後才有的。
- 修第 2 個缺陷
  - 開始做第 2 個缺陷：使用者回答了兩輪共 7 個問題；重現並修好，SkillCompiler-RSDC 與中文版的 3.2、4.4 跟著改，4.5 拿掉這一項，CHANGES.md 記一筆。
- 修第 3 個缺陷並結案
  - 做第 3 個缺陷：使用者回答了兩輪共 8 個問題；重現並修好，也修好讀 script 時會當掉的兩種情況；SkillCompiler-RSDC 與中文版的 4.5 換成一行「None known.」。
    三個缺陷都修好，本 task 改成完成。

#### 當天成果

- 狀態：完成——三個缺陷都修好了，第 1 個在 2026-11-15，第 2、3 個在 2026-11-16；SkillCompiler-RSDC 的 4.5 Defects 現在只寫「None known.」。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；4 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——三個缺陷都修好了，第 1 個在 2026-11-15，第 2、3 個在 2026-11-16；SkillCompiler-RSDC 的 4.5 Defects 現在只寫「None known.」。
