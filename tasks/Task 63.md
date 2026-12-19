# Task 63 - 決定 task、chore 等新詞是否加進 keep-English list

**Status**：
- 完成——keep-English list 換成 261212 版，加了 10 列；兩份規則中文版不用改；keep-English 稽核找到 4 行新詞的譯法，只列出。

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
| [[Task 68]] - 把 task 檔裡的「配對行」改成 pairing line | 它修正清單上已有的 term；新詞要不要加進清單仍歸本 task。 |
| [[Task 69]] - 盤點 task 檔裡其他 keep-English 譯法，決定 check_tasks.py 要不要掃描 | 它盤點清單上已有的譯法；本 task 加的列會擴大它掃描的範圍。 |
| [[Task 73]] - 照 keep-English 稽核改中文版的譯法：261116 版 | 它照新版清單稽核中文版；本 task 改清單之後，[[keep-english]] 要再稽核一次。 |
| [[Task 133]] - keep-English list 的 glossary 加上「字彙表」 | 它也改清單、換版本，沒有等本 task。 |

## 1. 背景

- chinese skill 的規則：中文版留英文的 term，要在同一次加進 [tw-keep-english.md](../skill-groups/common/references/tw-keep-english.md)。
- [[Task 62.1]] 的 `task-rules-tw.md` 與 `chore-rules-tw.md` 留英文的新詞：task、sub task、chore、wikilink、vault、session，以及 git 的 stage、index、blob、HEAD。
- 清單已有 stage 一列，但它說的是 RSDC 的 Dataflow 裡的 stage，不是 git 的 stage。
- 已有先例：13 份中文版把 vault 留英文、5 份把 session 留英文，清單都沒有它們的列。
- 清單一改就換版本；[[keep-english]] 在清單換版本之後，要對所有中英對照稽核一次。

### 白話說明

本 task 要決定 10 個詞在繁體中文版裡留英文還是翻成中文。
這些詞是 task（一件要追蹤到完成的工作）、sub task（大 task 底下的小 task）、chore（每次條件成立就要再做一次的例行工作）、wikilink（筆記之間的連結）、vault（Obsidian 筆記軟體存放筆記的資料夾）、session（和 AI agent 的一次對話），以及 git（記錄檔案每次修改的版本管理工具）的 stage、index、blob、HEAD。
規則說中文版留英文的詞，要寫進 keep-English list（列出哪些詞在中文版保留英文的清單）；這 10 個詞已經留了英文，清單卻還沒有它們。
清單裡已有的 stage 說的是另一件事，所以 git 的 stage 要另外說清楚。
目前尚未開始，逐詞留英文或翻譯的問題還沒有回答。
下一步請使用者逐詞決定留英文或翻譯，再改清單與兩份規則的中文版。
一句話：先決定這 10 個詞留英文還是翻譯，再讓清單和兩份規則的中文版一致。

## 2. 結論

- 10 個詞都留英文，[tw-keep-english.md](../skill-groups/common/references/tw-keep-english.md) 換成 261212 版，加了 10 列：task、sub task、chore、session、vault、wikilink、git stage、git index、git blob 與 git HEAD。
  - git 的 4 個詞在 Term 欄加上 git，和 RSDC 的 stage 分開；twin 的內文仍照英文檔寫。
  - Flagged 只有 chore 的「雜務」、session 的「工作階段」與「會話」、vault 的「保險庫」與「筆記庫」、wikilink 的「維基連結」；「任務」「例行工作」「對話」「暫存」「索引」太常出現，只放 Replaces。
- `task-rules-tw.md` 與 `chore-rules-tw.md` 的 `check_parity.py --keep` 都是 0 WARN，不用改。
- keep-English 稽核（2026-12-13）找到新詞的譯法 4 行：`save_step-tw.md` 2 行與封存的 imp-home 1 行的「工作階段」，`SKILL-Compile-tw.md` 1 行的「雜務」。
  - 使用者要改：`save_step-tw.md` 的 2 行改成 session（chinese run 261213.4）；`SKILL-Compile-tw.md` 那行的「雜務」譯的是 upkeep，不是 chore，改成「例行事務」（chinese run 261213.5）；封存的 imp-home 不改，因為封存的 skill 不執行。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

- 2026-12-12 數了 78 份 twin（不含 `external/` 與 `skill-groups/archived/`）裡這 10 個詞的用法，見表 1。
  - 英文的次數先拿掉 code span、wikilink 與連結的路徑，再用 regex 數；中文欄只看那份 twin 有沒有出現列出的譯法。
  - 數字是粗略的：stage 的 300 次大多是 RSDC 的 stage，「暫存」也算到「暫存檔」，「對話」也不一定指 session。
- 沒有任何 twin 翻譯 vault、wikilink、blob 與 HEAD；task、chore 與 session 留英文與翻譯都有。

**表 1：10 個詞在 twin 裡的用法**

| 詞 | 英文的次數 | 有英文的 twin | 列出的譯法 | 有譯法的 twin |
| --- | --- | --- | --- | --- |
| task | 395 | 18 | 「任務」 | 7 |
| sub task | 35 | 5 | 「子任務」、「子 task」 | 0 |
| chore | 175 | 15 | 「雜務」、「例行工作」 | 1 |
| wikilink | 17 | 5 | 「維基連結」 | 0 |
| vault | 62 | 19 | 「保險庫」、「筆記庫」 | 0 |
| session | 66 | 24 | 「工作階段」、「會話」、「對話」 | 15 |
| stage | 300 | 17 | 「暫存」 | 27 |
| index | 41 | 9 | 「索引」 | 4 |
| blob | 7 | 1 | — | 0 |
| HEAD | 21 | 5 | — | 0 |

### 要問使用者的問題

- ✅ 每個詞留英文還是翻譯。
- ✅ 這次改清單，怎麼和其他正在改清單的 task 錯開，例如 [[Task 32]]：2026-12-12 時沒有其他未完成的 task 在改清單，[[Task 32]] 也已完成；開始做之前再查一次。
  - 2026-12-12 開始做之前再查：仍然沒有。

### 使用者的回答

- 2026-12-12，10 個詞都留英文：
  - task、sub task、chore 各加一列；「任務」與「子任務」也是一般用語，只放 Replaces，Flagged 寫 —；chore 的 Flagged 是「雜務」與「例行工作」。
  - session、vault、wikilink 各加一列；session 的 Flagged 是「工作階段」與「會話」，「對話」太常見，只放 Replaces；vault 的理由要寫明它是 Obsidian 的 vault。
  - git 的 4 個詞，Term 欄寫成 git stage、git index、git blob、git HEAD，和 RSDC 的 stage 分開；twin 的內文仍照英文檔寫；Flagged 都寫 —。
- 2026-12-13，chore 的 Flagged 只留「雜務」：「例行工作」也用來白話說明 chore，放進 Flagged 會讓 rule 17 擋下 [[Task 81]]、[[Task 178]] 與本 task 的白話說明，所以只放 Replaces。
- 其他 twin 裡的中文譯法，交給清單換版本之後的 [[keep-english]] chore。
- 兩份規則中文版先跑 `check_parity.py --keep`，有 WARN 才用 chinese skill 改。
- commit 兩個：清單、它的中文版與 CHANGES.md 一個；規則中文版的確認與結案一個。

## 4. 要做的

- ✅ Step 1 - keep-English list 加 10 列：task、sub task、chore、session、vault、wikilink、git stage、git index、git blob、git HEAD，照「使用者的回答」寫 Replaces 與 Flagged，版本換成 261212。
- ✅ Step 2 - 新的列照 STE 寫，`check_ste.py --ste` PASS；清單的中文版照 chinese skill 跟著改；CHANGES.md 加一筆，請 Forge 做 keep-English 稽核；commit。
- ✅ Step 3 - `task-rules-tw.md` 與 `chore-rules-tw.md` 跑 `check_parity.py --keep`，有 WARN 才用 chinese skill 改；結案並 commit。
- ✅ Step 4 - 清單換了版本，做 [[keep-english]] chore。

## 5. 驗證

- 兩份規則中文版的 `check_parity.py --keep` 都是 0 failure。
- 清單與它的中文版 `check_parity.py` 0 failure，清單的 `check_ste.py --ste` PASS。

## 6. 知識

—

## 7. 日誌

### 2026-10-18

#### 當天摘要

- 提出
  - [[Task 62.1]] 寫 task-rules 與 chore-rules 的中文版時，把 10 個詞留英文，keep-English list 沒有它們的列。
  - 使用者決定這次不改清單，另開本 task。

#### 當天成果

- 狀態：尚未開始——[[Task 62.1]] 的兩份規則中文版把 10 個詞留英文，keep-English list 還沒有它們的列。

### 2026-12-12

#### 當天摘要

- 更新
  - 數了 10 個詞在 78 份 twin 的用法，寫成表 1。
  - 錯開其他改清單的 task 那個問題標成已解決：[[Task 32]]、[[Task 68]]、[[Task 69]]、[[Task 73]] 與 [[Task 133]] 都已完成。
  - Related 加上 [[Task 68]]、[[Task 69]]、[[Task 73]] 與 [[Task 133]]；Status 與白話說明跟著改。
- 問做法
  - 使用者逐詞決定 10 個詞都留英文，git 的 4 個詞在 Term 欄加上 git，記在「使用者的回答」。
  - 「要做的」照回答改成 4 個 step。

#### 當天成果

- 狀態：進行中——使用者已逐詞決定，正在改 keep-English list。

### 2026-12-13

#### 當天摘要

- 改清單
  - [tw-keep-english.md](../skill-groups/common/references/tw-keep-english.md) 加了 10 列，版本從 261127 換成 261212；`check_ste.py --ste` PASS，新的列沒有多出 WARN；為了 STE，HEAD 的理由不用 reference，session 不用 conversation，vault 不用 folder，blob 與 index 加進 Technical words。
  - 中文版由 chinese run 261212.26 更新 12 行，`check_parity.py` 0 failure，`diff_md.py --verify` PASS；WARN 都在清單的表格裡。
  - 新的 Flagged 讓 `check_tasks.py` 的 rule 17 擋下 [[Task 81]]、[[Task 178]]、[[Task 53]] 與本 task：使用者決定 chore 的 Flagged 只留「雜務」；本 task 表 1 的譯法加上「」；[[Task 53]] 記 chore 名稱由來的那一行加上 `<!-- keep-english: ok -->`。
  - [CHANGES.md](../skill-groups/common/CHANGES.md) 加一筆，請 Forge 做 keep-English 稽核；commit `2af669b0`。
- 確認與稽核
  - 兩份規則中文版的 `check_parity.py --keep` 都是 0 WARN、0 failure，不用改。
  - 做 [[keep-english]] chore：82 對中英對照，4 份中文版有 7 行警告，新詞的譯法 4 行；只列出；commit `1a7c9b8f`。
  - 使用者要改其中 3 行：`save_step-tw.md` 的「工作階段」改成 session，`SKILL-Compile-tw.md` 譯 upkeep 的「雜務」改成「例行事務」；重跑稽核，新詞的譯法只剩封存的 imp-home 1 行。

#### 當天成果

- 狀態：完成——keep-English list 換成 261212 版，加了 10 列；兩份規則中文版不用改；keep-English 稽核找到 4 行新詞的譯法，只列出。
- 清單與中文版 `check_parity.py` 0 failure，清單的 `check_ste.py --ste` PASS，兩份規則中文版的 `check_parity.py --keep` 0 failure。
