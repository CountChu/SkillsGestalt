# Task 63 - 決定 task、chore 等新詞是否加進 keep-English list

**Status**：
- 尚未開始——[[Task 62.1]] 的兩份規則中文版把 10 個詞留英文，keep-English list 還沒有它們的列。

**Goal**：
- 決定 task、sub task、chore、wikilink、vault、session，以及 git 的 stage、index、blob、HEAD 各自留英文或翻譯：
  - 留英文的詞在 keep-English list 加一列，清單與它的中文版跟著改。
  - `task-rules-tw.md` 與 `chore-rules-tw.md` 照決定改。

**Raised**：
- 2026-10-18，[[Task 62.1]] 寫 task-rules 與 chore-rules 的中文版時，照原本 `tasks/CLAUDE.md` 的中文寫法把這些詞留英文；使用者決定這次不改清單，另開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 62.1]] - task 與 chore 的規則搬進 common | 本 task 的來源。 |

## 1. 背景

- chinese skill 的規則：中文版留英文的 term，要在同一次加進 [tw-keep-english.md](../skill-groups/common/references/tw-keep-english.md)。
- [[Task 62.1]] 的 `task-rules-tw.md` 與 `chore-rules-tw.md` 留英文的新詞：task、sub task、chore、wikilink、vault、session，以及 git 的 stage、index、blob、HEAD。
- 清單已有 stage 一列，但它說的是 RSDC 的 Dataflow 裡的 stage，不是 git 的 stage。
- 已有先例：13 份中文版把 vault 留英文、5 份把 session 留英文，清單都沒有它們的列。
- 清單一改就換版本；[[keep-english]] 在清單換版本之後，要對所有中英對照稽核一次。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

—

### 要問使用者的問題

- ⬜ 每個詞留英文還是翻譯。
- ⬜ 這次改清單，怎麼和其他正在改清單的 task 錯開，例如 [[Task 32]]。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 照清單的 rule 逐詞判斷：留英文的加一列，寫出它取代的譯法與要 flag 的譯法；要翻譯的定一種譯法。
- ⬜ Step 2 - 決定 git 的 stage 與 RSDC 的 stage 怎麼在同一列分開說明。
- ⬜ Step 3 - 清單是 STE 檔：新的列照 STE 寫，清單的中文版照 chinese skill 跟著改。
- ⬜ Step 4 - 決定之後，`task-rules-tw.md` 與 `chore-rules-tw.md` 照決定改。

## 5. 驗證

- 兩份規則中文版的 `check_parity.py --keep` 都是 0 failure。
- 清單與它的中文版 `check_parity.py` 0 failure，清單的 `check_ste.py --ste` PASS。

## 6. 知識

—

## 7. 日誌

### 2026-10-18

#### 提出

- [[Task 62.1]] 寫中文版時發現，使用者決定另開。
