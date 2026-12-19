# Task 75 - 讓 check_rsdc.py 與 depends_on.py 分辨範例引用

**Status**：
- 完成——2026-11-15 兩支程式都略過 inline code 裡的 §，gen-rsdc-skill 的 6 處範例放進 inline code；它的 `--skill` 檢查從 FAIL 變成 PASS，指紋只涵蓋 §2.3。

**Goal**：
- 讓 `check_rsdc.py` 的 `--skill` 與 `depends_on.py` 的 `cited` 分辨範例引用與真的引用，gen-rsdc-skill 的範例不再算成對 SkillCompiler-RSDC 的引用。
  - gen-rsdc-skill 的 `--skill` 檢查從 FAIL 變成 PASS，記下的指紋只涵蓋它真的引用的節。
  - 其他連到 RSDC 的 SKILL.md 與 RSDC 本身的檢查結果不變。

**Raised**：
- 2026-10-20，[[Task 18.2]] 對齊 SkillCompiler-RSDC 之後，gen-rsdc-skill 的 `check_rsdc.py --skill` 仍有一項 FAIL；使用者決定記為已知誤判，另開 task 處理。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 18.2]] - SkillCompiler-RSDC | 對齊 SkillCompiler-RSDC 之後發現這項 FAIL，記為已知誤判。 |
| [[Task 18]] - 讓已寫好的 RSDC 跟上對齊後的 template | 它的「驗證」要求引用 RSDC 的每一份 SKILL.md 都 PASS，gen-rsdc-skill 這一項要等本 task。 |
| [[Task 77]] - 拆出 SKILL-Compile.md，並替 compile-skill 寫 README | compile-skill 的 SKILL.md 不再連到 SkillCompiler-RSDC，`--skill` 因此判 FAIL；本 task 記為不適用。 |
| [[Task 24]] - 把其餘 skill 改成 SKILL.md 與 README.md 的新格式 | `--skill` 仍要求 SKILL.md 有「# Dataflow」一節，gen-rsdc-skill 也還把 Dataflow 寫進 target skill 的 SKILL.md；這屬於它第 31–32 行那一項。 |
| [[Task 73]] - 照 keep-English 稽核改中文版的譯法：261116 版 | gen-rsdc-skill 中文版沒有改到的行裡，還有「術語表」「腳本」「術語」。 |

## 1. 背景

gen-rsdc-skill 的 [SKILL.md](../skill-groups/archived/skills/gen-rsdc-skill/SKILL.md) 只有第 260 行真的引用 SkillCompiler-RSDC（§2.3 *Dataflow*）。
第 587 行與第 599 行的 §2.7 *Presentation Contract*、§2.6 *The Verdict* 與 §2.6 *Derivation Rules*，是在教 target skill 怎麼引用它自己的 RSDC，是範例。
兩支程式都把它們當成對 SkillCompiler-RSDC 的引用：

- [check_rsdc.py](../skill-groups/common/scripts/check_rsdc.py) 的 `--skill` 檢查，把 SKILL.md 裡的每一個 § 引用都對照到 `--rsdc` 指定的 RSDC。
- [depends_on.py](../skill-groups/common/scripts/depends_on.py) 的 `cited` 依節名對照，所以 gen-rsdc-skill 記下的指紋也涵蓋 SkillCompiler-RSDC 的 Derivation Rules 與 Presentation Contract；這兩節一改，gen-rsdc-skill 就被判為 CHANGED。

## 2. 結論

- **新的規則**：寫在 inline code 裡的 §，例如 `§2.6 *The Verdict*`，只是示範寫法，不是引用；`check_rsdc.py` 的 `--skill` 與 `depends_on.py` 的 `cited` 都略過它，`plan.md` §2 這種別的檔的引用照舊排除。
- **gen-rsdc-skill**：第 631、636、643 行的 6 處範例放進 inline code，中文版一起改；`--skill` 檢查從 FAIL 變成 PASS，記下的 `[[SkillCompiler-RSDC]]` 指紋只涵蓋 §2.3 *Dataflow*，見表 1。
- **compile-skill 的 FAIL**：不改程式；`--skill` 是給引用自己 RSDC 的 skill 用的，compile-skill 照 [[Task 77]] 的設計不引用、也不連 RSDC，也沒有文件要求對它跑 `--skill`。
- **`--skill` 要求 SKILL.md 有「# Dataflow」**：和範例引用無關，屬於 [[Task 24]] 第 31–32 行那一項。
- **重記與 CHANGES.md**：重記 10 筆記錄，見表 2；CHANGES.md 記了一筆。
- 做法與檢查結果見「收集的資料」的「做法與結果（2026-11-15）」；沒有留下的問題。

**表 1：改前與改後**

| 對象 | 改前 | 改後 |
|---|---|---|
| gen-rsdc-skill 的 `--skill` | FAIL：9 項通過、1 項失敗，算進 7 處引用 | PASS：10 項通過，算進 1 處引用 |
| gen-rsdc-skill 記的指紋涵蓋的節 | Dataflow、Derivation Rules、Presentation Contract | Dataflow |
| imp-home 的 `--skill` | PASS：7 項通過、1 個警告 | 相同 |
| compile-skill README 記的指紋涵蓋的節 | 14 節 | 相同 |
| SkillCompiler-RSDC 與 Home-RSDC 的單獨與中英對照檢查 | PASS | 相同 |

**表 2：改了的檔**

| 檔 | 改了什麼 |
|---|---|
| `check_rsdc.py` | `--skill` 略過 inline code 裡的 §；docstring 寫明這一點 |
| `depends_on.py` | `cited` 略過 inline code 裡的 §；docstring 寫明這一點 |
| gen-rsdc-skill 的 SKILL.md 與中文版 | 6 處範例放進 inline code；重記 `[[SkillCompiler-RSDC]]` |
| asd-ste、check-skill 與 gen-skill 的 README 與中文版 | 重記 `depends_on.py`，共 6 份 |
| check-rsdc 的 README 與中文版 | 重記 `check_rsdc.py` |
| CHANGES.md | 一筆 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 查的結果

- `check_rsdc.py --rsdc SkillCompiler-RSDC.md --skill gen-rsdc-skill/SKILL.md` 判 FAIL，9 項通過、1 項失敗：第 587、599 行的 4 個範例引用，節名和 SkillCompiler-RSDC 那一節的節名不同。
- 第 260 行的 §2.3 *Dataflow* 通過，[[Task 18.2]] 確認仍成立後重記了指紋。
- gen-rsdc-skill 與 check-md-deps 都沒有 README.md。
- compile-skill 的 `--skill` 也判 FAIL，6 項通過、1 項失敗：the skill links to SkillCompiler-RSDC.md。
  原因和範例引用不同：[[Task 77]] 讓 compile-skill 的 SKILL.md 只讀 SKILL-Compile.md、不連到 RSDC，RSDC 的指紋改記在它的 README.md；`--skill` 預設 skill 會連到它的 RSDC，這個前提對 compile-skill 不成立。

#### 現在的行號

gen-rsdc-skill 的 SKILL.md 改過，「背景」寫的第 260、587 與 599 行，現在是第 281、631 與 643 行。
範例不只 4 處：第 631 行與第 636 行還各有一處 §2.3 *Dataflow*，指的是被寫的 skill 自己的 RSDC，只是剛好和 SkillCompiler-RSDC 的 2.3 同名，所以沒有誤報。

#### 做法與結果

使用者回答了兩輪共 8 個問題，後來又回答 1 個，都照建議：

- **做法**：inline code 裡的 § 是示範，兩支程式都略過；`check_rsdc.py` 比對中英版時本來就這樣做。
- **範圍**：6 處範例都放進 inline code，只有第 281 行是真的引用。
- **compile-skill**：記為不適用，不改程式。
- **Dataflow 的警告**：本來要另開 task；查到 [[Task 24]] 第 31–32 行已經寫了這一項，使用者決定不開，歸 [[Task 24]]。
- **驗證**：改前改後對照跑一遍，不加單元測試。
- **CHANGES.md 記一筆**；「背景」的行號照舊，現在的行號記在上一節。

程式只略過「落在 inline code 裡」的 §，不先把 inline code 刪掉再找：`plan.md` §2 要靠前面那個檔名，才認得出是別的檔的引用。
以 5 種寫法試 `depends_on.py` 的 `citations()`：一般的引用照算；inline code 裡的不算；同一行兩種並存時只算真的那一個；`` `plan.md` §2 `` 與 plan.md §4.1 都照舊排除。
只改程式、還沒改 gen-rsdc-skill 時，所有對象的結果都和改前相同；6 處範例放進 inline code 之後，才變成表 1 的結果。
重記前讀過每一份記錄：asd-ste 與 gen-skill 用的是 `record` 指令與檔頭格式，check-skill 寫明這些函式一改準則 1.13 的狀態就會跟著變，check-rsdc 只跑 `--rsdc` 與 `--tw`，gen-rsdc-skill 第 281 行引用的 §2.3 自 [[Task 18.2]] 確認以來沒有改過，都仍成立。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

✅ 2026-11-15 兩支程式略過 inline code 裡的 §，docstring 跟著改；check-md-deps 的 SKILL.md 沒寫比對的細節，不必改。
gen-rsdc-skill 與中文版的 6 處範例放進 inline code，10 筆記錄重記，CHANGES.md 記一筆。

## 5. 驗證

- `check_rsdc.py --rsdc SkillCompiler-RSDC.md --skill gen-rsdc-skill/SKILL.md` PASS，10 項通過、0 個警告。
- gen-rsdc-skill 記下的 `[[SkillCompiler-RSDC]]` 指紋只涵蓋 §2.3 *Dataflow*，中英兩份都是。
- 另一份連到 RSDC 的 SKILL.md，imp-home，`--skill` 的結果和改之前一樣；compile-skill README 的 `cited` 仍涵蓋同樣的 14 節。
- SkillCompiler-RSDC 與 Home-RSDC 的單獨與中英對照檢查，用 HEAD 的程式與改過的程式跑，結果相同。
- gen-rsdc-skill 中英兩份的 `check_parity.py` 0 failure，3 個警告都在沒有改到的行上，屬於 [[Task 73]]；`diff_md.py --verify` PASS。
- 整個 repo 的檔頭重跑 `depends_on.py check`，沒有任何一筆因為這次的改動而變成 CHANGED。

## 6. 知識

—

## 7. 日誌

### 2026-10-20

#### 當天摘要

- 提出
  - 提出：[[Task 18.2]] 之後 gen-rsdc-skill 的 `--skill` 仍有一項 FAIL，原因是範例引用。
- 記下 compile-skill 的 FAIL
  - 「2026-10-20 查的結果」記下 compile-skill 的 `--skill` FAIL：SKILL.md 不再連到 RSDC（[[Task 77]]）。

#### 當天成果

- 狀態：尚未開始——gen-rsdc-skill 的範例引用仍被當成對 SkillCompiler-RSDC 的引用，`--skill` 檢查有一項 FAIL。

### 2026-11-02

#### 當天摘要

- 改連結
  - 連結的目標路徑從 `../.github/` 改成 `../skill-groups/`，字句沒有改（[[Task 97.7]]）。

#### 當天成果

- 狀態：尚未開始——gen-rsdc-skill 的範例引用仍被當成對 SkillCompiler-RSDC 的引用，`--skill` 檢查有一項 FAIL。

### 2026-11-14

#### 當天摘要

- 改連結
  - [[Task 119]] 把 `check_rsdc.py` 搬到 `skill-groups/common/scripts/`，背景一章的連結跟著改到新路徑；本 task 其餘提到 gen-rsdc-skill 的地方是當時的紀錄，不改。

#### 當天成果

- 狀態：尚未開始——gen-rsdc-skill 的範例引用仍被當成對 SkillCompiler-RSDC 的引用，`--skill` 檢查有一項 FAIL。

### 2026-11-15

#### 當天摘要

- 開始
  - 開始做：使用者回答了兩輪共 8 個問題，後來又回答 1 個，決定與結果寫在「過程」的「做法與結果（2026-11-15）」。
- 改程式並結案
  - 兩支程式略過 inline code 裡的 §，gen-rsdc-skill 與中文版的 6 處範例放進 inline code，10 筆記錄重記，CHANGES.md 記一筆；完成。

#### 當天成果

- 狀態：完成——2026-11-15 兩支程式都略過 inline code 裡的 §，gen-rsdc-skill 的 6 處範例放進 inline code；它的 `--skill` 檢查從 FAIL 變成 PASS，指紋只涵蓋 §2.3。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；1 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——2026-11-15 兩支程式都略過 inline code 裡的 §，gen-rsdc-skill 的 6 處範例放進 inline code；它的 `--skill` 檢查從 FAIL 變成 PASS，指紋只涵蓋 §2.3。
