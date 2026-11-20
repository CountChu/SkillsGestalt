# Task 80 - 根目錄的 CLAUDE.md 改寫成英文

**Status**：
- 完成——2026-10-30 [CLAUDE.md](../CLAUDE.md) 全部改成英文，以 ASD-STE100 寫，`check_ste.py` PASS。

**Goal**：
- 根目錄的 [CLAUDE.md](../CLAUDE.md) 全部改成英文，以 ASD-STE100 寫。
  - Branches、Tasks、Chores 三節照原本的中文逐句翻譯，內容不變。
  - `check_ste.py` 是 PASS，依賴紀錄是 UNCHANGED。

**Raised**：
- 2026-10-30，使用者比較 InvestForge 與 SkillsGestalt 的 CLAUDE.md 之後，要把 SkillsGestalt 的寫成英文。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 79]] - 本機分支改名：master 改為 m1，public 改為 main | 加了 Branches 一節。 |

## 1. 背景

[CLAUDE.md](../CLAUDE.md) 的開頭與規則連結是英文，但 Branches、Tasks、Chores 三節是中文。
InvestForge 的 CLAUDE.md 全部是英文；[task-rules.md](../skill-groups/common/rules/task-rules.md) 這些共用規則也是英文。

## 2. 結論

- [CLAUDE.md](../CLAUDE.md) 全部改成英文，以 ASD-STE100 寫，開頭加上 header quote，宣告 ASD-STE100 Issue 9 與 ste-custom，並列出 technical words。
- Branches、Tasks、Chores 三節照原本的中文逐句翻譯，內容不變；不建中文版 `CLAUDE-tw.md`，因為它是給 agent 讀的。
- 驗證：`check_ste.py` 是 PASS，`depends_on.py check` 是 UNCHANGED，`reformat_md.py --mode clean` 不改動。
- 之後的修正：
  - Tasks 一節拆開的新段落開頭從「This file」改成「The `config.yaml`」。
  - 照 InvestForge 的 CLAUDE.md，加上一節「繁體中文 twins」，含 keep-English list 與 [[keep-english]]。
  - Branches 一節移到最後，內容不變。
- 來源：Status、「收集的資料」、「使用者的回答」、「驗證」與日誌；commit 是以 `task 80:` 開頭的 4 個，從 `3ae449e` 到 `9073897`（只在本地的 tag `archive/m1-261031-1`）。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

- CLAUDE.md 全部是英文，開頭有 header quote，宣告 ASD-STE100 Issue 9 與 ste-custom，並列出 technical words。
- Branches、Tasks、Chores 三節照原本的中文逐句翻譯，內容不變；指令照舊用實際路徑 `.github/common`。

### 要問使用者的問題

—

### 使用者的回答

- 照原本的中文逐句翻譯，不照 InvestForge 的句子。
- 不建中文版 `CLAUDE-tw.md`：它是給 agent 讀的，InvestForge 也沒有。
- 以 ASD-STE100 寫，過 `check_ste.py`；中文的 term 都換成英文，檔名與路徑照舊。
- Branches 一節的 tag 說明與 [[publish-gestalt]] 的連結一起翻成英文。

## 4. 要做的

—

## 5. 驗證

- `check_ste.py --ste CLAUDE.md` 是 PASS。
- `depends_on.py check CLAUDE.md` 是 UNCHANGED。
- `reformat_md.py --mode clean` 不改動。

## 6. 知識

—

## 7. 日誌

### 2026-10-30

#### 當天摘要

- 提出與結案
  - 建立 task 並完成：CLAUDE.md 改寫成 STE 英文，加上 header quote。
- 修正
  - 修正：為了讓段落不超過 6 句而拆開的 Tasks 一節，新段落開頭的「This file」讀起來像指 CLAUDE.md，改成「The `config.yaml`」；Branches 一節拆開的第二段開頭是「The commits」，沒有這個問題。
  - 照 InvestForge 的 CLAUDE.md，開頭那條 twin 的規則搬成一節「繁體中文 twins」，放在 Branches 與 Tasks 之間，並加上 keep-English list 與它換版本後要做的 [[keep-english]]；開頭只留 md-style 那條。
  - Branches 一節移到最後，內容不變；順序成為 繁體中文 twins、Tasks、Chores、Branches。
- 改連結
  - [[Task 86]] 把 chore 改用名稱：本檔的 `[[Chore N]]` 連結改成新名稱。

#### 當天成果

- 狀態：完成——2026-10-30 [CLAUDE.md](../CLAUDE.md) 全部改成英文，以 ASD-STE100 寫，`check_ste.py` PASS。

### 2026-10-31

#### 當天摘要

- 改連結
  - [[Task 91]] 把 chore `publish-github` 改名為 `publish-gestalt`：本檔的連結跟著改，意思不變。

#### 當天成果

- 狀態：完成——2026-10-30 [CLAUDE.md](../CLAUDE.md) 全部改成英文，以 ASD-STE100 寫，`check_ste.py` PASS。

### 2026-11-02

#### 當天摘要

- 改連結
  - 連結的目標路徑從 `../.github/` 改成 `../skill-groups/`，字句沒有改（[[Task 97.7]]）。

#### 當天成果

- 狀態：完成——2026-10-30 [CLAUDE.md](../CLAUDE.md) 全部改成英文，以 ASD-STE100 寫，`check_ste.py` PASS。
