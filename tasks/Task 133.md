# Task 133 - keep-English list 的 glossary 加上「字彙表」
<!-- keep-english: off -->

**Status**：
- 完成——tw-keep-english.md 換成 261115 版，glossary 的 Replaces 與 Flagged 加上「字彙表」；[[keep-english]] 稽核找到 4 份中文版的 23 行，交給 [[Task 73]]。

**Goal**：
- tw-keep-english.md 的 glossary 那一列，Replaces 與 Flagged 加上「字彙表」，清單與它的中文版換成新版本。
  - 重記 check-rsdc 兩份 README 的指紋，CHANGES.md 加一筆。
- 換版本之後做 [[keep-english]]，只列出；找到的中文版交給 [[Task 73]]。

**Raised**：
- 2026-11-15，[[Task 73]] 第一批時發現 glossary 還有一種譯法「字彙表」不在清單裡，稽核抓不到。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 73]] - 照 keep-English 稽核改中文版的譯法：261116 版 | 發現「字彙表」的 task；這 23 行由它改。 |
| [[Task 63]] - 決定 task、chore 等新詞是否加進 keep-English list | 也要改清單、換版本；這次沒有等它。 |
| [[Task 115]] - 修正沙盒測試找到的 gen-skill 與 SKILL-tmp.md 問題 | check-rsdc 的兩份 README 與 gen-skill 的兩份中文版，有它還沒 commit 的改動。 |

## 1. 背景

- [tw-keep-english.md](../skill-groups/common/references/tw-keep-english.md) 的 glossary 那一列，Replaces 與 Flagged 只有「詞彙表」與「術語表」，說明寫三種譯法。
- 4 份中文版用「字彙表」指 glossary，共 23 行，見表 1；`audit_keep_english.py` 與 `check_parity.py --keep` 只找 Flagged 欄的譯法，所以都不會列出。
- InvestForge 的中文版沒有「字彙表」。
- 清單一改就換版本；換版本之後要做 [[keep-english]]。

**表 1：用「字彙表」指 glossary 的中文版**

| 中文版 | 行數 |
| --- | --- |
| check-skill `SKILL-tw.md` | 10 |
| check-skill `checking-criteria-tw.md` | 9 |
| chinese `SKILL-tw.md` | 3 |
| check-md-deps `SKILL-tw.md` | 1 |

其他關係：

- [[keep-english]]：清單換版本之後要做的 chore。

## 2. 結論

- 清單換成 261115 版，glossary 的 Replaces 與 Flagged 加上「字彙表」；改的檔見表 2，細節見「改清單」。
- [[keep-english]] 稽核 261115 版：12 份中文版、87 行；「字彙表」的 23 行是新的，交給 [[Task 73]]，見「keep-english 稽核」。
- 留著的問題：這 23 行還沒改，由 [[Task 73]] 的下一批改。

**表 2：改的檔**

| 檔 | 改了什麼 |
| --- | --- |
| `tw-keep-english.md` | 第 3 行換成 261115 版；第 98 行 glossary 加上「字彙表」，說明改成四種譯法 |
| `tw-keep-english-tw.md` | 同樣兩行，照 chinese skill 改（run 261115.27） |
| check-rsdc `README.md`、`README-tw.md` | 第 14 行重記 tw-keep-english.md，`4621a181b28e` 換成 `6e74f56ad44f` |
| `skill-groups/common/CHANGES.md` | 2026-11-15 加一筆，寫出 Forge 要做的三件事 |
| `chores/keep-english.md` | Status 行改成 2026-11-15 稽核了 261115 版 |
| `dashboard/chore-summary.md` | keep-english 的上次執行，與 2026-11-15 的執行紀錄 |
| `tasks/Task 73.md` | 還沒改的表照 261115 版的稽核改，加上「字彙表」的 4 份 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 動手前

- 讀過 23 行，都指 glossary，所以 flag「字彙表」不會有假警報。
- 清單與它的中文版最後都在 f0b3189 改，`diff_md.py` 是 UNCHANGED，所以這次的 change set 只有改的兩行。
- check-rsdc 的 `README.md` 與 `README-tw.md` 第 14 行記錄了 tw-keep-english.md 的指紋；這兩份檔也有 [[Task 115]] 還沒 commit 的第 7 行，是 SKILL-tmp.md 的紀錄。
- 本機最大的 task 號是 131，origin/main 是 117，本來要用 132；動手時另一個 session 先 commit 了 [[Task 132]]（ad05bf9），所以改用 133。

#### 已決定

動手前問了 8 個問題，都照建議：

- 「字彙表」加進 Replaces 與 Flagged 兩欄。
- 開一個新的 task。
- 只改清單；23 行交給 [[Task 73]]，它的「2. 結論」把這 4 份算進還沒改的。
- 稽核報告寫進 `checkpoints/chores/keep-english/`；執行紀錄另外和今天 [[Task 73]] 第一批之後的 261110 版稽核比。
- check-rsdc 的兩份 README 現在只重記 tw-keep-english.md 那一行，commit 只放 HEAD 加上這一行。
- `CHANGES.md` 的「Forge 要做的」寫三件事：做 keep-english chore、改「字彙表」、重記指紋。
- 兩個 commit：`task 133` 放其他的檔，`chore keep-english` 只放 `dashboard/chore-summary.md`。
- 這次不動 InvestForge：它做 follow-gestalt 時會讀到 `CHANGES.md` 的這一筆，再自己做 keep-english。

#### 改清單

- tw-keep-english.md 第 3 行換成 261115 版；第 98 行的 Replaces 與 Flagged 加上「字彙表」，說明改成 "Twins use four renderings for it: 詞彙表, 術語表, 字彙表, and the English word glossary."
- `check_ste.py` 改前改後都是 PASS，報告除了路徑都相同。
- 中文版照 chinese skill 改，run 261115.27：`diff_md.py` 是 INCREMENTAL，只有第 3 行與第 98 行；說明照第 147 行 twin 那一列的寫法，寫成「twin 已用了四種譯法：詞彙表、術語表、字彙表，以及英文的 glossary。」
- `check_parity.py --keep` 是 0 failure，`diff_md.py --verify` 確認其他行沒動；新的警告只有第 98 行表格裡的「字彙表」，那是清單自己列出的譯法，保留。
- check-rsdc 的兩份 README 以 `depends_on.py record --target` 只重記第 14 行；README 只說 check-rsdc 讀這份清單判斷哪些 term 留英文，這次的改動不影響它說的內容。

#### keep-english 稽核

- `audit_keep_english.py due` 印出 due：本機上一份報告是 2026-11-06 的 261106 版。
- 261115 版：43 對中英對照，12 份中文版有 87 行警告；報告 `checkpoints/chores/keep-english/2026-11-15-261115.txt`，git 不追蹤。
- 程式和 261106 版比：4 筆新出現，都是「字彙表」；22 筆消失。
- 和今天 [[Task 73]] 第一批之後的 261110 版稽核比：多了「字彙表」的 23 行；gen-skill `SKILL-tw.md` 從 7 行變成 0 行、`README-tw.md` 從 3 行變成 2 行，是 [[Task 115]] 還沒 commit 的改動，HEAD 仍是 7 行與 3 行；其他 10 份相同。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 改清單與它的中文版，換成 261115 版。
- ✅ Step 2 - 重記 check-rsdc 兩份 README 的指紋。
- ✅ Step 3 - `CHANGES.md` 加一筆。
- ✅ Step 4 - 做 [[keep-english]]，只列出。
- ✅ Step 5 - [[Task 73]] 把「字彙表」的 4 份算進還沒改的。

## 5. 驗證

- `audit_keep_english.py due` 印出 not due。
- check-rsdc 兩份 README 的 `depends_on.py check` 是 UNCHANGED。
- 清單的 `check_ste.py` 是 PASS，`check_parity.py --keep` 是 0 failure。
- `check_tasks.py` 與 `check_chores.py` 都 PASS。

## 6. 知識

—

## 7. 日誌

### 2026-11-15

#### 當天摘要

- 提出
  - 建立：[[Task 73]] 第一批之後開的；動手前問了 8 個問題。
- 換清單並結案
  - 清單換成 261115 版；中文版、check-rsdc 的兩份 README、`CHANGES.md` 與 [[Task 73]] 跟著改，做了 [[keep-english]]。

#### 當天成果

- 狀態：完成——tw-keep-english.md 換成 261115 版，glossary 的 Replaces 與 Flagged 加上「字彙表」；[[keep-english]] 稽核找到 4 份中文版的 23 行，交給 [[Task 73]]。
