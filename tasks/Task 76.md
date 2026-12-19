# Task 76 - skill-writing.md 加一條規則：skill 執行的程式不呼叫 LLM

**Status**：
- 完成——2026-11-15 skill-writing.md 多了「skill 執行的程式不使用 LLM」，check-skill 加準則 1.18 檢查它；SkillCompiler-RSDC 3.1 那兩句不改。

**Goal**：
- 在 skill-writing.md 加一條規則：skill 執行的程式不呼叫 LLM，twin 一起改。
  - check-skill 加一條準則檢查它。
  - 記錄 skill-writing.md 的檔重記。
- 決定 SkillCompiler-RSDC 3.1 那兩句要不要跟著改。

**Raised**：
- 2026-10-20，[[Task 18.2]] 對齊 SkillCompiler-RSDC 時，使用者問要不要加一條「skill 所使用的 system 不應該使用 LLM」的 rule、該加在哪裡。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 18.2]] - SkillCompiler-RSDC | 使用者在這裡提出，並決定 Compiler 留在 SkillCompiler 的系統內。 |
| [[Task 77]] - 拆出 SKILL-Compile.md，並替 compile-skill 寫 README | compile SOP 只寫 agent 的判斷，程式由 SKILL.md 執行；RSDC 3.1 那兩句要不要跟著改，留給本 task，決定不改。 |
| [[Task 129]] - 修正 check-skill run 261115.7 找到的 3 個 checker 缺陷 | 同一天也改 check-skill 的準則（4.4、6.5）；1.18 加在 check 1，兩邊沒有改到同一段。 |

## 1. 背景

現在沒有任何 rule 明說 skill 執行的程式不可以呼叫 LLM：

- Skill-System template 的固定句（1.4 的 No tokens、2.10 的 No LLM, anywhere，以及第 3 章「不寫 agent 或 LLM 的 step」）是 template，不是 rule。
- gen-rsdc-skill 把 system 定義成 deterministic、不用 LLM 的 Python script，但只約束它處理的 skill。
- [skill-writing.md](../skill-groups/common/rules/skill-writing.md) 第 38 行規定程式能確定地做的 step 交給 script，要讀文字、做判斷、寫摘要的 step 交給 agent，但沒有說 script 不呼叫 LLM。

## 2. 結論

- **skill-writing.md 多了一條規則**：skill 執行的程式不使用 LLM，需要 LLM 的 step 由 agent 依 `SKILL.md` 的指示做；放在「A skill tells one time」那一條之後，STE 檢查 PASS。
- **check-skill 加準則 1.18 Programs that use an LLM**：check 1 讀整份 `SKILL.md` 與每個 step 執行的 script，程式用了 LLM 就是 issue；`scan_skill.py` 不動。
- **SkillCompiler-RSDC 3.1 那兩句不改**：RSDC 的 Compiler 指整個做編譯的 agent，「Compiler 執行程式」與「程式不使用 LLM」不衝突。
- **記錄 skill-writing.md 的 15 份檔都已重記**，CHANGES.md 記了一筆；這個 workspace 裡沒有任何 skill 的程式用到 LLM。
- 做法與檢查結果見「收集的資料」的「做法與結果（2026-11-15）」；沒有留下的問題。

**表 1：改了的檔**

| 檔 | 改了什麼 |
|---|---|
| skill-writing.md 與中文版 | 新規則三句；技術用字加上 LLM 與 token |
| check-skill 的 checking-criteria.md 與中文版 | 準則 1.18；檔頭重記 skill-writing.md |
| check-skill 的 SKILL.md 與中文版 | Step 3 輸入表 check 1 那一列加上 1.18 要讀的檔 |
| check-skill 的 README.md 與中文版 | Files Each Step Uses 兩行、變更樹一行加上 1.18；檔頭重記 skill-writing.md |
| asd-ste、c4、check-rsdc、clean-checkpoints、compile-skill 與 gen-skill 的 README 與中文版 | 檔頭重記 skill-writing.md，共 11 份 |
| CHANGES.md | 一筆 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 已決定

- **放在 skill-writing.md**，接在第 38 行那條規則之後：它決定哪些 step 交給 script；gen-skill 照它寫 skill，check-skill 照它檢查。
- **以程式為準，不以 system 為準**：大意是「skill 執行的程式不呼叫 LLM；需要 LLM 的工作，是 agent 照 SKILL.md 的指示做的 step」。
  照 [[Task 18.2]] 的決定，SkillCompiler 的 Compiler（AI agent）留在系統內；以 system 為準，SkillCompiler 就違反規則，以程式為準則符合，因為它的三支程式都不呼叫 LLM。
- **不放的地方**：RSDC-Standard 也管 app，它的範例 ArtifactFlowAgent 本身有 Agent 層；Skill-System template 不是 rule；SKILL template 的 MUST FOLLOW 會把規則抄進每份 SKILL.md，而 skill-writing.md 規定寫 skill 的規則不放進 SKILL.md。

#### SkillCompiler-RSDC 3.1 的兩句

[[Task 77]] 把 compile-skill 的編譯做法寫成 compile SOP（SKILL-Compile.md）：SOP 只寫 agent 的判斷，不執行、也不提任何程式；Source Scanner、Contract Checker 與 Compiled Script 都由 SKILL.md 執行，再把結果交給 SOP 的 step。
[SkillCompiler-RSDC.md](../skill-groups/archived/skills/compile-skill/references/SkillCompiler-RSDC.md) 沒有跟著改，其中兩句仍寫成 Compiler 執行程式：

- 第 593 行，3.1 的 How they interact：Compiler 從命令列執行 Source Scanner 與 Contract Checker、讀它們印出的內容，並以 caller 的方式執行 Compiled Script。
- 第 604 行，3.2 Compiler 的開頭：Compiler 先做 Compile，再做 Verify。

在 RSDC 裡，Compiler 指整個做編譯的 AI agent，它照 SKILL.md 去執行程式，所以這兩句沒有錯；3.1 的分工，以及第 567 行的「whatever procedure it follows」，都和新的做法一致。
使用者決定 RSDC 先不改，留給本 task 決定這兩句要不要改成「做編譯的 skill 執行程式，再把結果交給 Compiler」，寫出 system 與 agent 互不認識、由 skill 調控。
範圍只有這兩句，[[Task 18.2]] 的「Compiler 留在系統內」不重新討論。

#### RSDC 的行號往後移一行

beaac7d在 SkillCompiler-RSDC 的 2.7 CLI 加了一行，上一節的第 593、604 與 567 行，現在是第 594、605 與 568 行，句子沒有變。

#### 做法與結果

使用者回答了兩輪共 8 個問題，都照建議：

- **位置**：獨立一條，放在第 41 行「A skill tells one time how it obeys the rule above」那一條之後；緊接在第 40 行之後的話，「the rule above」會變成指新規則。
- **措辭**：規則、去處與理由三句，STE 不核可動詞 call，所以用 use：「A program that a skill operates does not use an LLM.」，「If a step needs an LLM, the agent does the step by the instructions of `SKILL.md`.」，「Thus, a program always gives the same output for the same input, and a run of the program uses no tokens.」；技術用字加上 LLM 與 token。
- **check-skill**：加準則 1.18，由 agent 讀 script 判斷，不改 `scan_skill.py`；放在 check 1，因為 check 1 已收 skill-writing.md 的規則，它的輸入因此加上整份 `SKILL.md` 與每個 step 執行的 script。
- **嚴重度**：issue；只在註解、docstring 或印出的文字裡提到 LLM 不算。
- **RSDC**：不改，理由見上面「SkillCompiler-RSDC 3.1 的兩句」。
- **CHANGES.md 記一筆**，因為 Forge 記錄 skill-writing.md 的檔會變成 CHANGED，check 1 也可能多出 issue。
- **一個 commit**。

動手前在暫存副本上試了三種措辭，用 call 的版本都報 call 是未核可的動詞，列出例子的長句超過 STE 的句長上限。
grep 整個 skill-groups 的 script 與 `SKILL.md`，沒有任何 import LLM client、呼叫 LLM API 或啟動 agent 的地方，所以記錄 skill-writing.md 的 15 份檔讀過之後都仍然成立，照原樣重記。
gen-skill 寫 skill 時會讀整份 skill-writing.md，所以不用改；它 Step 3 列出的幾條規則沒有包含新規則，那一行屬於 check-skill 的準則 4.4 要判的事。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

✅ 2026-11-15 寫好規則與中文版，check-skill 加準則 1.18，重記 15 份記錄，CHANGES.md 記一筆；SkillCompiler-RSDC 3.1 那兩句決定不改。

## 5. 驗證

- `check_ste.py --ste` PASS，只有改之前就有的那個警告：action 不是字典核可的技術用字。
- skill-writing.md、check-skill 的 checking-criteria.md、SKILL.md 與 README.md 四對的 `check_parity.py` 都是 0 failure，沒有警告；四份中文版以 INCREMENTAL 更新，`diff_md.py --verify` 都 PASS。
- 記錄 skill-writing.md 的 15 份檔，`depends_on.py check` 都是 UNCHANGED。
- 四對以 `reformat_md.py --mode clean` 重排後都沒有差異。
- check-skill 的 `scan_skill.py` 跑 asd-ste、gen-skill 與 check-skill：README 沒有缺的標題，Step Purposes 與 Files Each Step Uses 都對得上 step；檔頭唯一的 CHANGED 是 SKILL-tmp.md，是別的工作還沒 commit 的修改，與本 task 無關。
- RSDC 沒有改，所以 RSDC 的那兩項檢查不必做。

## 6. 知識

—

## 7. 日誌

### 2026-10-20

#### 當天摘要

- 提出
  - 提出：使用者問要不要加這條 rule、加在哪裡，決定放在 skill-writing.md、以程式為準，另開本 task。

#### 當天成果

- 狀態：尚未開始——位置與措辭的方向已決定，規則還沒寫。

### 2026-10-21

#### 當天摘要

- 從 Task 77 轉來
  - 從 [[Task 77]] 轉來：SkillCompiler-RSDC 3.1 第 593 行與 3.2 第 604 行要不要改成由 skill 執行程式，使用者決定留給本 task；「現況」「要做的」與「驗證」各加一項。

#### 當天成果

- 狀態：尚未開始——規則的位置與措辭方向已決定，還沒寫；SkillCompiler-RSDC 3.1 的兩句要不要改，也留給本 task。

### 2026-11-02

#### 當天摘要

- 改連結
  - 連結的目標路徑從 `../.github/` 改成 `../skill-groups/`，字句沒有改（[[Task 97.7]]）。

#### 當天成果

- 狀態：尚未開始——規則的位置與措辭方向已決定，還沒寫；SkillCompiler-RSDC 3.1 的兩句要不要改，也留給本 task。

### 2026-11-15

#### 當天摘要

- 改行號
  - 「要做的」第 5 項的 RSDC 行號改成第 594、605 行，「見『現況』」改成指到「過程」的那一節；「過程」新增一節，記下行號因 beaac7d 往後移一行。
- 開始
  - 開始做：使用者回答了兩輪共 8 個問題，決定與結果寫在「過程」的「做法與結果（2026-11-15）」。
- 加規則並結案
  - skill-writing.md 與中文版加上規則，check-skill 加準則 1.18，記錄 skill-writing.md 的 15 份檔重記，CHANGES.md 記一筆；完成。

#### 當天成果

- 狀態：完成——2026-11-15 skill-writing.md 多了「skill 執行的程式不使用 LLM」，check-skill 加準則 1.18 檢查它；SkillCompiler-RSDC 3.1 那兩句不改。

### 2026-11-27

#### 當天摘要

- 改格式
  - 拿掉 `3. 規劃` 的 1 個 date stamp，日期已在日誌的 day section 裡，意思沒有改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——2026-11-15 skill-writing.md 多了「skill 執行的程式不使用 LLM」，check-skill 加準則 1.18 檢查它；SkillCompiler-RSDC 3.1 那兩句不改。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；1 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——2026-11-15 skill-writing.md 多了「skill 執行的程式不使用 LLM」，check-skill 加準則 1.18 檢查它；SkillCompiler-RSDC 3.1 那兩句不改。
