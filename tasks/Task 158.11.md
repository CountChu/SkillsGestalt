# Task 158.11 - 把譯成中文的 rule doc 改成英文

**Status**：
- 完成——2026-11-27 skill、中文版與 24 份 task 檔都改成 rule doc；check-skill 準則的三處留給「要問使用者的問題」的第 2 題。

**Goal**：
- glossary 定義 rule doc 之後，把指 rule doc 的舊說法改成 rule doc：
  - 英文的 "rule file"，與中文版裡譯成中文的 rule doc。
  - task 檔裡譯成中文的 rule doc，日誌也改。

**Raised**：
- 2026-11-27，[[Task 158]] 在 glossary 定義 rule doc 與 rule script，keep-english chore 列出還在用舊說法的檔之後，使用者要開這個 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 68]] - 把 task 檔裡的「配對行」改成 pairing line | 同樣是改 task 檔裡譯成中文的 term；每份改到的 task 檔加一天的日誌，照它的寫法。 |

## 1. 背景

- keep-english chore 照清單 261127 版稽核：4 份中文版共 6 行把 rule doc 譯成中文。
- `check_tasks.py` 在 task 檔找到 83 行，所以 warning 從 2 個變成 84 個。
- 英文也有 "rule file"：asd-ste 與 chinese 的 `SKILL.md` 各 1 處，check-skill 的 `checking-criteria.md` 3 處。
- check-skill 準則的 "rule file" 指內容告訴 step 怎麼做的檔，例如準則、DFD.md、compile SOP，比 glossary 的 rule doc 廣。
- `ste-custom.md` 的 rule 那一列也寫 "rules file"，但 76 份檔在 header quote 記錄它的 fingerprint；改它，這些檔都會變成 stale。

## 2. 結論

- 改好的：

**表 1：改了的地方**

| 檔 | 改了什麼 | 處數 |
| --- | --- | --- |
| asd-ste 與 chinese 的 `SKILL.md` | source file 的定義："a rule file" → "a rule doc" | 2 |
| 上面兩份的 `SKILL-tw.md` | 譯成中文的 rule doc 改成英文 | 2 |
| `ste-custom-tw.md` | rule 那一列譯成中文的 rule doc | 1 |
| 24 份 task 檔 | 譯成中文的 rule doc 改成英文，日誌也改；每份加一天的日誌 | 110 |
| `dashboard/task-summary.md` | [[Task 82]] 的標題 | 1 |

- 沒有改的：
  - check-skill 的 `checking-criteria.md` 與中文版各 3 處：要不要把 rule doc 的定義放寬到準則、DFD.md、SOP 這類檔，記成「要問使用者的問題」的第 2 題，另外決定。
  - `ste-custom.md` 的英文：改了會讓 76 份檔的 header quote 變成 stale；只改中文版。
  - `chore-summary.md` 與 `CHANGES.md`：是歷史紀錄，而且說的就是那個中文說法本身。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 哪些檔把 rule doc 譯成中文或寫成 "rule file"，各有幾處。
- ✅ 英文的 "rule file" 是不是都指 rule doc。
- ✅ 改的檔是不是有別的檔記錄它的 fingerprint。

### 收集的資料

- 見「1. 背景」。
- asd-ste 與 chinese 的 README 沒有「When the Skill Is Changed」；兩份 `SKILL.md` 不是 STE 檔，沒有別的檔記錄它們的 fingerprint。

### 要問使用者的問題

- ✅ 1.
  英文的 "rule file" 要一起改成 rule doc 嗎？
- ⬜ 2. glossary 的 rule doc 要不要包含準則、DFD.md、compile SOP 這類告訴 step 怎麼做、但沒有編號規則的檔？
  - 包含：放寬 glossary 的定義，check-skill 準則的 3 處改成 rule doc。
  - 不包含：準則的 3 處另取一個詞。
- ✅ 3. task 檔要改哪些？
- ✅ 4. dashboard 與 `CHANGES.md` 要改嗎？
- ✅ 5.
  用哪個編號？
- ✅ 6.
  開好就做嗎？
- ✅ 7.
  第 2 題這次要改 glossary 嗎？

### 使用者的回答

- 1：英文也改。
- 2：先不改準則的 3 處；記成一題，另外決定（第 7 題）。
- 3：全部改，包括已完成 task 的日誌。
- 4：改 `task-summary.md` 的 Task 82 標題；`chore-summary.md` 與 `CHANGES.md` 不改。
- 5：當 [[Task 158]] 的 sub task。
- 6：開好就做完。
- 7：記成 task 的問題，這次不改 glossary。

## 4. 要做的

- ✅ Step 1 - 改 asd-ste 與 chinese 的 `SKILL.md` 與中文版，以及 `ste-custom-tw.md`。
- ✅ Step 2 - 改 task 檔，每份加一天的日誌；改 `task-summary.md` 的 Task 82 標題。
- ✅ Step 3 - 跑檢查並 commit。

## 5. 驗證

- `check_parity.py`：asd-ste、chinese 的 `SKILL.md` 與 `ste-custom.md` 的中英文版，0 failure。
- `check_tasks.py`：PASS；Flagged 的 warning 不再有 rule doc。
- 在 `tasks/` 找譯成中文的 rule doc：0 處。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 改用語的過程，記在日誌。

## 7. 日誌

### 2026-11-27

#### 當天摘要

- 提出
  - [[Task 158]] 定義 rule doc 之後，使用者要開 task 把舊說法改成 rule doc。
  - 問了 7 題；第 2 題記成問題，其他照建議。
- 改用語
  - asd-ste 與 chinese 的 `SKILL.md`、兩份中文版與 `ste-custom-tw.md` 各改 1 處。
  - 24 份 task 檔共 110 處；每份加一天的「當天摘要」與「當天成果」，照 [[Task 68]] 的寫法；[[Task 62]] 的日誌是新的在前，照它的格式加在最上面。
  - [[Task 56]] 原本最後一天的 topic 整理成「當天摘要」與「當天成果」。
  - 日誌那一行原本寫了中文的說法，會再出現 warning，改成「譯成中文的 rule doc 改成英文」。

#### 當天成果

- 狀態：完成——2026-11-27 skill、中文版與 24 份 task 檔都改成 rule doc；check-skill 準則的三處留給「要問使用者的問題」的第 2 題。
- 改了的地方見表 1；commit 只在本機。
