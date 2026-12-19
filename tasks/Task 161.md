# Task 161 - 評估把 RSDC 的兩份 template 與填好的 RSDC 改成 STE

**Status**：
- 完成——做法 A 的 6 個 sub task 都完成，兩份 template、3 份 RSDC 與 RSDC-Standard.md 都是 STE；MermaidView-RSDC 改成 STE 與 `STE_FAILS` 改成 `True` 在 [[Task 141]] 做。

**Goal**：
- 寫出評估，由使用者決定要不要改成 STE：
  - 好處與風險。
  - 工作量：每份檔的 `check_ste.py` FAIL 項目，以及要重記的檔。
  - 對 gen-rsdc-app 與 gen-rsdc-skill 產出的影響：template 改成 STE 之後，填出來的 RSDC 會不會跟著變成 STE。
  - RSDC-Standard.md 要不要規定填好的 RSDC 用 STE，check-rsdc 要不要檢查。
- 決定要改的話，另開 sub task；InvestForge 的 RSDC 寫進 CHANGES.md，由它自己決定。
- 使用者選了做法 A，以 5 個 sub task 完成它：
  - 兩份 template、4 份 RSDC 與它們的中文版都是 STE。
  - RSDC-Standard.md 規定填好的 RSDC 用 STE 寫，check-rsdc 檢查它。
  - gen-rsdc-app 與 gen-rsdc-skill 寫出 STE 的 RSDC。

**Raised**：
- 2026-11-20，使用者問 RSDC-App-tmp 與 RSDC-Skill-System-tmp 是不是 STE；查到兩份都不是，`check_ste.py --ste` 都是 FAIL，使用者決定開 task 評估。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 32]] - 人工審核 STE 草稿，通過後由 asd-ste 取代原檔 | 以 asd-ste 產生草稿、人工審核、取代原檔的做法；README-tmp 與 SKILL-tmp 就是這樣改成 STE。 |
| [[Task 132]] - RSDC 用 C4 圖與讀寫表取代 DFD，c4 改成只讀 app | 定了 RSDC 現在的格式與 RSDC-Standard.md 的版本 261116。 |
| [[Task 141]] - 決定 mermaid-view mod 的去留與 source 的位置 | MermaidView-RSDC 還是舊格式，要先轉成新格式。 |

## 1. 背景

- [RSDC-Standard.md](../skill-groups/common/references/RSDC-Standard.md) 是 STE 檔，header quote 有 `[[ASD-STE100_ISSUE9.pdf]]` 與 STE 的說明行。
- 兩份 template 不是 STE，header quote 沒有 STE 的標記；2026-11-20 以 `check_ste.py --ste` 檢查都是 FAIL，見表 1。
  - [RSDC-App-tmp.md](../skill-groups/common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md)，gen-rsdc-app 照它寫 app 的 RSDC。
  - [RSDC-Skill-System-tmp.md](../skill-groups/archived/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md)，gen-rsdc-skill 照它寫 skill system 的 RSDC。
  - 兩份都有逐行對照的中文版（`-tw.md`）。
- SkillsGestalt 填好的 RSDC 有 4 份，都有中文版：
  - [SkillCompiler-RSDC.md](../skill-groups/archived/skills/compile-skill/references/SkillCompiler-RSDC.md)
  - [Home-RSDC.md](../skill-groups/archived/skills/imp-home/references/Home-RSDC.md)
  - [ReviewPage-RSDC.md](../skill-groups/common/skills/asd-ste/references/ReviewPage-RSDC.md)
  - `MermaidView-RSDC.md`
- InvestForge 也有至少 9 份 RSDC；本 task 不評估它們，只在 CHANGES.md 告訴它。
- 在 header quote 記錄兩份 template 的檔，有上面 4 份 RSDC 與它們的中文版，以及 gen-rsdc-app、gen-rsdc-skill、check-rsdc、chinese 的 SKILL.md 與 README。

**表 1：兩份 template 的 STE 檢查結果**

| 檔 | 行數 | FAIL 的項目 |
| --- | --- | --- |
| RSDC-App-tmp.md | 483 | 缺 STE 的 header quote；34 句超過字數上限；2 行不只一句；約 20 多處分號 |
| RSDC-Skill-System-tmp.md | 485 | 缺 STE 的 header quote；37 句超過字數上限；4 行不只一句；1 段超過 6 句；約 20 多處分號 |

## 2. 結論

- 全面改成 STE 的工作量大，好處有限；建議選做法 D，見表 2。
- RSDC-Standard.md 已經是 STE，因為它是規則，和 task-rules.md、skill-writing.md 同一類；STE 是為指示與規則設計的。
  填好的 RSDC 寫的是設計的說明與理由，例如接受的代價、放棄的做法，用 STE 有限的字寫容易失去原意。
  template 混著這兩類：以 `>` 開頭的說明是給填寫者的指示，和 RSDC-Standard.md 同一類；共用句子照抄進 RSDC，是說明。
- 兩份 template 與 4 份 RSDC 的 STE 檢查都是 FAIL：每份 22 到 106 行有分號、34 到 156 句超過字數上限、235 到 586 種字不在字典，見表 3。
- 不在字典的字，有 115 種出現在全部 6 份，其中很多是 STE 不允許的字形或用字，例如 been、being、so、what、why、rather、says、defines，見表 4；所以收進 ste-custom 只解決一部分，其餘要改寫句子。
- template 改成 STE 只會讓新 RSDC 的共用句子變成 STE：以 `>` 開頭的說明填完就刪，其餘文字由 gen-rsdc-app 與 gen-rsdc-skill 自己寫，見表 5。
- RSDC-Standard.md 要不要規定填好的 RSDC 用 STE，兩種的成本見表 2。

**表 2：三種做法的比較**

| 做法 | 要改的 | 好處 | 成本與風險 |
| --- | --- | --- | --- |
| A. 全部改成 STE，並在 RSDC-Standard.md 加一條：填好的 RSDC 用 STE 寫 | 兩份 template 與中文版、4 份 RSDC 與中文版；RSDC-Standard.md 加一條規則（它本身已是 STE）；check-rsdc 呼叫 `check_ste.py`；gen-rsdc-app 與 gen-rsdc-skill 寫 STE；InvestForge 的 9 份以上也要改 | 和 RSDC-Standard.md 一致；句子短，AI 與翻譯都比較不會誤讀；有了這條規則，新寫或修改的 RSDC 也用 STE，check-rsdc 有依據檢查，Forge 也從 CHANGES.md 得知 | 約 4,100 行要改寫；ste-custom 一改，67 份 STE 檔要重記；設計的理由（接受的代價、放棄的做法）用 STE 的字寫，容易失去原意；Forge 要跟著改；不加這條規則的話，之後新寫或修改的 RSDC 會慢慢退回一般英文 |
| B. 只改兩份 template，標準不規定 | 兩份 template 與中文版；記錄它們的約 36 份檔要重記 | 工作量小 | 填好的 RSDC 只有共用句子是 STE，同一份文件混著兩種寫法；template 一改，現有 RSDC 的中文版在 `check_rsdc.py` 會報 WARN，直到照著改完 |
| C. 不改成 STE，只套用三條機械性的規則 | 兩份 template：一行一句、不用分號、句子不超過 25 字；可以寫進 RSDC-Standard.md，由 check-rsdc 檢查 | 不必處理字典；可以用程式檢查；句子變短 | 填好的 RSDC 不改時，仍會被檢查報出；要改的話，4 份 RSDC 共約 500 句超長、300 行有分號 |
| D. 以 `>` 開頭的說明改成 STE；共用句子只套用 C 的三條規則 | 兩份 template 與中文版的說明約 130 行、共用句子約 290 行；說明填完就刪，不影響現有 RSDC | 給填寫者的指示和 RSDC-Standard.md 一樣是 STE；共用句子變短，但不必處理字典；不影響現有 RSDC 與 `check_rsdc.py` | 說明行有 42 句超長、20 行有分號、282 種字不在字典，見表 6；`check_ste.py` 現在整份檔一起檢查，要只查說明行，得改工具或接受共用句子一起被報出，做時在 sub task 決定；共用句子一改，`check_rsdc.py` 仍會對現有 RSDC 的中文版報 WARN |

- 建議：選 D，填好的 RSDC 碰到再改。
  它讓規則類的文字和 RSDC-Standard.md 一樣用 STE，說明類的文字不必受 STE 的字典限制；A 的好處撐不起它的成本，B 會讓同一份 RSDC 混著兩種寫法，C 沒有讓給填寫者的指示和標準一致。
- 等使用者決定；要改的話，另開 sub task。
- 使用者選了做法 A，拆成 5 個 sub task，見「要做的」；建議的 D 沒有採用。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 4 份填好的 RSDC 的 `check_ste.py --ste` 結果。
- ✅ 兩份 template 裡哪些文字會照抄進填好的 RSDC，哪些只是給填寫的人看的說明；也就是 template 改成 STE 後，產出的 RSDC 哪些部分會跟著變。
- ✅ RSDC 的專有名詞：2.1 Terminology 的粗體詞、stage 與 component 的名稱，在 `check_ste.py` 中會報出多少「不在字典」的字。
- ✅ 記錄兩份 template 與 4 份 RSDC 的檔：改了之後，要重記哪些。
- ✅ check-rsdc 與 check_rsdc.py 讀 RSDC 的方式：句子或用字改了，會不會讓它的檢查 FAIL。
- ✅ 兩份 template 與 4 份 RSDC 共同出現的不在字典的字。

### 收集的資料

- 6 份檔都以 `check_ste.py --ste` 檢查，結果都是 FAIL，見表 3。
  「有分號的行」不算 fenced block 與表格裡的行。

**表 3：STE 檢查的結果**

| 檔 | 行數 | 超過字數上限的句子 | 有分號的行 | 不核准的字（次） | 不在字典的字（種） |
| --- | --- | --- | --- | --- | --- |
| RSDC-App-tmp.md | 483 | 34 | 27 | 228 | 279 |
| RSDC-Skill-System-tmp.md | 485 | 37 | 22 | 209 | 235 |
| SkillCompiler-RSDC.md | 767 | 144 | 58 | 632 | 499 |
| Home-RSDC.md | 706 | 94 | 47 | 729 | 479 |
| ReviewPage-RSDC.md | 747 | 103 | 90 | 706 | 388 |
| MermaidView-RSDC.md | 921 | 156 | 106 | 985 | 586 |

- 不在字典的字，在 6 份裡出現的份數見表 4。
  出現在全部 6 份的 115 種，有一般用字（app、user、page、server、table、path、script），也有 STE 不允許的字形或用字（been、being、so、what、why、rather、says、defines、calls）。
  前者可以收進 ste-custom；後者要改寫句子。

**表 4：不在字典的字出現在幾份檔**

| 出現的份數 | 字的種數 |
| --- | --- |
| 1 | 654 |
| 2 | 187 |
| 3 | 87 |
| 4 | 73 |
| 5 | 39 |
| 6 | 115 |

- template 的文字分成四種，見表 5。
  以 `>` 開頭的說明，填完 RSDC 就刪掉；共用句子照抄進每份 RSDC；其餘由 gen-rsdc-app 或 gen-rsdc-skill 依 app 或 system 寫出。

**表 5：template 的行**

| 檔 | 以 `>` 開頭的說明 | 共用句子 | 表格的行 | 標題 | 只有 placeholder 的行 |
| --- | --- | --- | --- | --- | --- |
| RSDC-App-tmp.md | 74 | 138 | 29 | 39 | 32 |
| RSDC-Skill-System-tmp.md | 81 | 133 | 29 | 38 | 40 |

- `check_rsdc.py` 比對 RSDC 中文版的共用句子與 template 中文版：不同時報 WARN。
  所以 template 的共用句子一改，每份現有的 RSDC 都會報 WARN，直到照著改完。
  它不讀英文的句子結構，所以句子改寫本身不會讓它 FAIL。
- 記錄或引用兩份 template 的檔約 36 份：4 份 RSDC 與中文版，gen-rsdc-app、gen-rsdc-skill、check-rsdc、chinese、imp-app、asd-ste、check-md-deps 的 SKILL.md、README 與中文版，以及 `check_rsdc.py`。
- ste-custom 一改，記錄它的 67 份 STE 檔都要重記，由 chore [[rerecord-ste-custom]] 做。
- 把 template 以 `>` 開頭的說明行與共用句子各自抽出，分開以 `check_ste.py --ste` 檢查，見表 6。
  說明行不算 header quote 的連結、Version 與空的 `>` 行；共用句子不算表格、標題、fenced block 與只有 placeholder 的行。

**表 6：說明行與共用句子分開檢查**

| 檔 | 種類 | 行數 | 超過字數上限的句子 | 有分號的行 | 不核准的字（次） | 不在字典的字（種） |
| --- | --- | --- | --- | --- | --- | --- |
| RSDC-App-tmp.md | 說明行 | 63 | 20 | 12 | 114 | 147 |
| RSDC-App-tmp.md | 共用句子 | 144 | 17 | 15 | 133 | 195 |
| RSDC-Skill-System-tmp.md | 說明行 | 66 | 22 | 8 | 111 | 135 |
| RSDC-Skill-System-tmp.md | 共用句子 | 148 | 19 | 14 | 116 | 164 |

### 要問使用者的問題

- ✅ RSDC 的專有名詞在 STE 裡怎麼處理：例如每份 RSDC 列進自己的 Technical words，或讓 `check_ste.py` 自動認得 Terminology 的粗體詞。
- ✅ 兩份 template 與 4 份 RSDC 一起改，或先改 template。
- ✅ RSDC-Standard.md 要不要規定填好的 RSDC 用 STE，check-rsdc 要不要檢查。
- ✅ 結論要不要包含建議。
- ✅ 收進 ste-custom 的成本怎麼估。
- ✅ RSDC-Standard.md 已是 STE：結論怎麼用這一點。
- ✅ 選哪一種做法，以及怎麼拆成 sub task。

### 使用者的回答

- 範圍：兩份 template 與它們的中文版，加上 SkillsGestalt 的 4 份填好的 RSDC；InvestForge 的 RSDC 不評估，寫進 CHANGES.md 讓它自己決定。
- 評估要回答：好處與風險、工作量、對 gen-rsdc-app 與 gen-rsdc-skill 產出的影響。
- RSDC 的專有名詞怎麼處理：列為要問的問題，評估時比較做法。
- RSDC-Standard.md 要不要規定填好的 RSDC 用 STE：列入評估。
- 終點：寫出評估，由使用者決定；要改的話，另開 sub task。
- 專有名詞：評估以這個做法為主：常用字收進 ste-custom，其餘由 `check_ste.py` 認得 2.1 Terminology 的粗體詞。
- 順序：評估「先改兩份 template，現有 4 份 RSDC 之後碰到再改」。
- RSDC-Standard.md：規定與不規定兩種都評估，寫出各自的成本。
- 結論包含建議與理由，由使用者決定。
- ste-custom 的成本：算出 6 份檔共同出現的不在字典的字。
- 使用者提醒 RSDC-Standard.md 已是 STE；決定：表 2 加做法 D，建議改成 D；結論加一項，說規則類文字適合 STE、說明類不適合，而 template 混著兩類；說明行與共用句子分開跑 `check_ste.py`；`check_ste.py` 只查說明行的問題，記在 D 一列，做時在 sub task 決定。
- 做法：選 A。
  拆成 5 個 sub task，順序是 161.1，再 161.2 與 161.3，再 161.4，最後 161.5；用 asd-ste 產生草稿、使用者審核、取代原檔；中文版在同一個 sub task 以 chinese skill 改；Task 161 留在進行中，直到 sub task 都完成。

## 4. 要做的

- ✅ Step 1 - 收集「要收集的資料」，結果寫進「收集的資料」。
- ✅ Step 2 - 問完「要問使用者的問題」。
- ✅ Step 3 - 寫評估進「結論」：好處與風險、工作量、對產出的影響、RSDC-Standard.md 與 check-rsdc 要不要跟著改；由使用者決定，要改的話開 sub task。

- ✅ Step 4 - 照下面 sub task 的順序做完做法 A：161.1 之後是 161.2 與 161.3，再來是 161.4，最後是 161.5。

sub task：

- [[Task 161.1]] ✅ check_ste.py 認得 RSDC 的 Terminology
- [[Task 161.2]] ✅ RSDC-Standard 加上「RSDC 用 STE 寫」，check-rsdc 檢查它
- [[Task 161.3]] ✅ RSDC-App-tmp 與 RSDC-Skill-System-tmp 改成 STE
- [[Task 161.4]] ✅ gen-rsdc-app 與 gen-rsdc-skill 寫出 STE 的 RSDC
- [[Task 161.5]] ✅ SkillsGestalt 的 4 份 RSDC 改成 STE
- [[Task 161.6]] ✅ 整理各 STE 檔的 Technical words 與 ste-custom

所有 sub task 的共同決定：

- 改成 STE 的方法：用 asd-ste skill 產生草稿，使用者在審核頁審核，再取代原檔。
- 中文版：每個 sub task 改完英文，同一次以 chinese skill 改中文版。

## 5. 驗證

- 「結論」回答「Goal」列的四件事，每件都有依據，例如 `check_ste.py` 的結果或檔的清單。
- 使用者的決定寫在「結論」；要改的話，已開出 sub task。
- 2026-11-28 的結果，表 7：做法 A 的目標都達成，只有 MermaidView-RSDC 移到 [[Task 141]]。

**表 7：做法 A 的結果**

| 目標 | 結果 | 依據 |
| --- | --- | --- |
| 兩份 template 是 STE | 達成 | RSDC-App-tmp.md 與 RSDC-Skill-System-tmp.md 的 `check_ste.py --ste` 都是 PASS（[[Task 161.3]]） |
| 填好的 RSDC 與中文版是 STE | 3 份達成，1 份移出 | ReviewPage、Home 與 SkillCompiler 的 `check_ste.py --ste` 都是 PASS，`check_parity.py` 都是 0 failure（[[Task 161.5]]）；MermaidView-RSDC 在 [[Task 141]] |
| RSDC-Standard.md 規定 RSDC 用 STE 寫，check-rsdc 檢查它 | 達成 | RSDC-Standard.md 有「Write the RSDC in STE」，它的 `check_ste.py --ste` 是 PASS；`check_rsdc.py` 跑 STE 檢查，`STE_FAILS` 是 `False`，在 [[Task 141]] 改成 `True`（[[Task 161.2]]） |
| gen-rsdc-app 與 gen-rsdc-skill 寫出 STE 的 RSDC | 達成 | 兩次試跑寫出的 RSDC 都通過 `check_ste.py --ste`；CHANGES.md 記下這項變更，由 InvestForge 自己決定它的 RSDC（[[Task 161.4]]） |

## 6. 知識

—

## 7. 日誌

### 2026-11-20

#### 當天摘要

- 提出
  - 使用者問 RSDC-App-tmp 與 RSDC-Skill-System-tmp 是不是 STE；兩份都不是，`check_ste.py --ste` 都是 FAIL，見表 1。
  - 開 task 前分兩輪問了使用者 6 個問題。
- Step 1：收集資料
  - 以 `check_ste.py --ste` 檢查 6 份檔，算出不在字典的字出現的份數與 template 各種行的數目，見表 3 到表 5。
  - 查了 `check_rsdc.py` 的共用句子比對，以及記錄 template 的檔。
- Step 2：問使用者
  - 分兩輪問了 5 個問題。
- Step 3：寫評估
  - 「結論」比較 A、B、C 三種做法，建議 C。
- 加入做法 D
  - 使用者提醒 RSDC-Standard.md 已是 STE；說明行與共用句子分開檢查，見表 6。
  - 表 2 加做法 D，建議改成 D。
- 改寫做法 A
  - A 要加的是「填好的 RSDC 用 STE 寫」的規則，不是改寫已是 STE 的標準；表 2 的 A 照這一點改寫。

#### 當天成果

- 狀態：進行中——資料已收集、評估已寫進「結論」，等使用者決定改或不改。
- 評估寫進「結論」，表 2 比較 A、B、C、D 四種做法，建議 D；資料見表 3、表 4、表 5 與表 6。
- commit：`2d39d3ea` 開 task、`59893b97` Step 1 到 3、`a5a35835` 加入做法 D、`f51531bb` 改寫做法 A；這些 commit 都只在本機的 repository。

### 2026-11-21

#### 當天摘要

- 選做法 A，開 sub task
  - 使用者選了做法 A；問了 6 個問題後，拆成 [[Task 161.1]] 到 [[Task 161.5]]，決定見「使用者的回答」的「做法」一項。

#### 當天成果

- 狀態：進行中——評估完成，使用者選了做法 A；5 個 sub task 都還沒開始。
- 開了 [[Task 161.1]] 到 [[Task 161.5]]。
- commit：`863b4bd2` 選做法 A、開 sub task。

### 2026-11-27

#### 當天摘要

- 收到 [[Task 173]] 分派的一點
  - gen-rsdc-app 的 STE 檢查在填好的 RSDC 有很多 `[FAIL]`，只算一個 `[WARN]`；這是 RSDC 還不是 STE，[[Task 173]] 把它交給本 task。
- 改格式
  - 表號照表格在檔案中的位置重編，內文引用的表號跟著改（[[Task 158.4]]）。
- [[Task 161.4]] 完成
  - gen-rsdc-app、gen-rsdc-skill 與 imp-app 的 doc 照 STE rules 寫英文 RSDC；剩下 [[Task 161.5]]。

#### 當天成果

- 狀態：進行中——評估完成，使用者選了做法 A；5 個 sub task 都還沒開始。
- [[Task 161.4]] 完成；commit：`e75a0ad7`、`15d776a1`、`9f031102`，這些 commit 都只在本機的 repository。

### 2026-11-28

#### 當天摘要

- [[Task 161.5]] 完成
  - ReviewPage-RSDC、Home-RSDC 與 SkillCompiler-RSDC 與中文版都改成 STE；sub task 清單裡 [[Task 161.4]] 與 [[Task 161.5]] 改成 ✅。
- 本 task 完成
  - Step 4 完成；`5. 驗證` 的表 7 對照做法 A 的目標，只有 MermaidView-RSDC 移到 [[Task 141]]。
- 連結改成文字
  - [[Task 141]] 刪掉了 MermaidView-RSDC，「背景」指向它的連結改成檔名的文字；意思不變。

#### 當天成果

- 狀態：完成——做法 A 的 6 個 sub task 都完成，兩份 template、3 份 RSDC 與 RSDC-Standard.md 都是 STE；MermaidView-RSDC 改成 STE 與 `STE_FAILS` 改成 `True` 在 [[Task 141]] 做。
- 結果見 `5. 驗證` 的表 7。
- commit：`0e9fb6c7` 記下 [[Task 161.5]] 完成，以及本次的本 task 完成；這些 commit 都只在本機的 repository。

### 2026-12-01

#### 當天摘要

- 改連結
  - imp-home 的連結改指 `skill-groups/archived/skills/imp-home/`，字句沒有改（[[Task 177]]）。

#### 當天成果

- 狀態：完成——做法 A 的 6 個 sub task 都完成，兩份 template、3 份 RSDC 與 RSDC-Standard.md 都是 STE；MermaidView-RSDC 改成 STE 與 `STE_FAILS` 改成 `True` 在 [[Task 141]] 做。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；2 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——做法 A 的 6 個 sub task 都完成，兩份 template、3 份 RSDC 與 RSDC-Standard.md 都是 STE；MermaidView-RSDC 改成 STE 與 `STE_FAILS` 改成 `True` 在 [[Task 141]] 做。
