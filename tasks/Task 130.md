# Task 130 - template twin 的「識別碼」改回 identifier
<!-- keep-english: off -->

**Status**：
- 完成——template twin、本 workspace 的 3 份 RSDC twin、chinese 的 3 處與 asd-ste 的 2 處都已改成 identifier，CHANGES.md 已通知 Forge。

**Goal**：
- gen-rsdc-app 的 template twin 的「識別碼」改回 identifier，讓 `check_rsdc.py` 的 keep-English 警告與 shared line 警告不再衝突。
  - 本 workspace 的 RSDC twin 照抄新的 shared line。
  - asd-ste 與 chinese 的「識別碼」一起改成 identifier。
  - CHANGES.md 加一條，讓 Forge 的 RSDC twin 照抄新句子。

**Raised**：
- 2026-11-15，check-rsdc run 261115.5 的 item 7.1 對 InvFinSight-RSDC-tw.md 第 14 行報出 keep-English list 標記的譯法「識別碼」；套用後才發現那一行是照 template 抄的 shared line，template 的 twin 本身就寫「識別碼」，只能從 template 改起，所以 7.1 還原，另開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 125]] - 給 check-rsdc 一個審核頁，在頁面上選要套用的 item | check-rsdc run 261115.5 在它的實際測試中報出這一行。 |
| [[Task 73]] - 照 keep-English 稽核改中文版的譯法：261116 版 | 統計過 twin 中「識別碼」的出現次數。 |

## 1. 背景

[tw-keep-english.md](../skill-groups/common/references/tw-keep-english.md) 第 107 行規定 identifier 在 twin 中保留英文，並標記「識別碼、識別字、標識符」三種譯法。
gen-rsdc-app 的 app template 的 twin [RSDC-App-tmp-tw.md](../skill-groups/common/skills/gen-rsdc-app/assets/RSDC-App-tmp-tw.md) 第 27 行，第 1 章開頭那句卻寫「不寫 component、函式庫、路由或取自 app 原始碼的識別碼」。
chinese skill 規定 shared line 要照抄 template 的 twin，所以每份由這個 template 寫出的 RSDC twin 都抄進了「識別碼」：`check_rsdc.py` 對它報 keep-English 的 `[WARN]`，但改掉它又會報「shared line 與 template 的 twin 不同」的 `[WARN]`，兩條警告互相衝突。

其他關係：

- Task 24 @ InvestForge：InvFinSight 的 RSDC twin 也抄了這句，template 改好之後要跟著改。

## 2. 結論

**表 1：與使用者定下的範圍（2026-11-15，兩輪提問）**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 修法方向 | template 的 twin 改成 identifier；keep-English list 不動 |
| 2 | skill 自己的譯文 | asd-ste 與 chinese 的「識別碼」一起改 |
| 3 | 其他 repo 的 6 份 RSDC twin | 只寫 CHANGES.md，由各 Forge 照 follow-gestalt 改 |
| 4 | `check_rsdc.py` | 本 task 不改：template 修好後衝突就消失 |
| 5 | 驗證與收尾 | 對 3 份本地 RSDC 跑 `check_rsdc.py --tw`；使用者 commit |

**表 2：改好的檔案**

| 檔案 | 改動 |
| --- | --- |
| [RSDC-App-tmp-tw.md](../skill-groups/common/skills/gen-rsdc-app/assets/RSDC-App-tmp-tw.md) 第 27 行 | 「取自 app 原始碼的識別碼」改為「取自 app 原始碼的 identifier」 |
| ReviewPage-RSDC-tw.md、Home-RSDC-tw.md、MermaidView-RSDC-tw.md 第 14 行 | 照抄新的 shared line |
| [chinese/SKILL-tw.md](../skill-groups/common/skills/chinese/SKILL-tw.md) 第 102、329、389 行 | 「識別碼」改為 identifier |
| [CHANGES.md](../skill-groups/common/CHANGES.md) | 2026-11-15 一條：Forge 的 RSDC twin 照抄新句子 |
| asd-ste 的 SKILL-tw.md 第 166 行、README-tw.md 第 193 行 | 「識別碼」改為 identifier；只 stage 這兩行，[[Task 131]] 未 commit 的改動留在 working tree |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 提出時查到的範圍

**表 3：「識別碼」出現的位置**

| # | 位置 | 性質 |
| --- | --- | --- |
| 1 | [RSDC-App-tmp-tw.md](../skill-groups/common/skills/gen-rsdc-app/assets/RSDC-App-tmp-tw.md) 第 27 行 | 源頭：template 的 twin |
| 2 | [ReviewPage-RSDC-tw.md](../skill-groups/common/skills/asd-ste/references/ReviewPage-RSDC-tw.md) 第 14 行、[Home-RSDC-tw.md](../skill-groups/archived/skills/imp-home/references/Home-RSDC-tw.md) 第 14 行、`MermaidView-RSDC-tw.md` | 本 workspace 的 RSDC twin，同一句 shared line |
| 3 | InvestForge 的 InvFinSight、InvCov、InvDataflow，以及 GeminiChatOrganizer、CompileSkill、EvernoteCli 的 RSDC twin | 其他 workspace 的 RSDC twin，同一句 shared line |
| 4 | asd-ste 的 SKILL-tw.md 第 166 行、chinese 的 SKILL-tw.md 第 102 行等 | skill 自己的譯文，不是 shared line |

- 第 3 列的檔案不屬於本 workspace，只能以 CHANGES.md 通知各 Forge。
- 第 4 列要逐一讀過才知道哪些是「識別碼」、哪些是同一行的其他詞（例如「腳本」）。

#### 實作與驗證

- gen-rsdc-app 沒有 README.md；header quote 記的是英文 template 的指紋，改 twin 不必重新 record 任何檔。
- `check_parity.py`：template 與它的 twin、chinese 的 SKILL.md 與 twin 都是 0 failure；chinese 原本的「識別碼」警告消失，剩下的「腳本」與「標準化的 skill 叫用方式」是原本就有的。
- `check_rsdc.py --tw`：ReviewPage、Home 都是 0 failed，不再報「識別碼」，也不報 shared line 不同；MermaidView 剩下的 keep-English 警告是第 766 行的「角色」（role），與本 task 無關。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 動手前先問使用者範圍：表 3 哪幾列在本 task 改、第 4 列要不要一起改、`check_rsdc.py` 遇到 template 本身違反 keep-English list 時要不要另外處理。
- ✅ Step 2 - 改 template 的 twin 第 27 行；先讀 gen-rsdc-app 的 README.md，照 When the Skill Is Changed 一起改。
- ✅ Step 3 - 本 workspace 的 RSDC twin 改成照抄新的 shared line，再跑 `check_rsdc.py` 確認兩條警告都不再出現。
- ✅ Step 4 - CHANGES.md 加一條：template twin 的 shared line 改了，Forge 的 RSDC twin 要照抄新句子，否則 `check_rsdc.py` 會報 shared line 不同。

- ✅ Step 5 - asd-ste 的 SKILL-tw.md 第 166 行與 README-tw.md 第 193 行改成 identifier：[[Task 131]] 對同兩個檔的改動還沒 commit，所以只 stage 這兩行。

## 5. 驗證

- `check_rsdc.py` 對本 workspace 的 RSDC 與 twin 不再報「識別碼」，也不再報 shared line 不同。
- `check_parity.py` 對 template 與它的 twin 是 0 failure。

## 6. 知識

—

## 7. 日誌

### 2026-11-15

#### 當天摘要

- 提出
  - 提出：查出表 3 的範圍。
- 定下範圍並改 template twin
  - 兩輪提問定下範圍（表 1）；改好 template twin、3 份 RSDC twin、chinese 的 3 處與 CHANGES.md（表 2），驗證都通過；asd-ste 的 2 處待改。
- 改 asd-ste 並結案
  - 改好 asd-ste 的 2 處（表 2 最後一列），`check_parity.py` 對 asd-ste 的 SKILL.md、README.md 與 twin 驗證通過；task 完成。

#### 當天成果

- 狀態：完成——template twin、本 workspace 的 3 份 RSDC twin、chinese 的 3 處與 asd-ste 的 2 處都已改成 identifier，CHANGES.md 已通知 Forge。

### 2026-11-27

#### 當天摘要

- 改格式
  - 表號照表格在檔案中的位置重編，內文引用的表號跟著改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——template twin、本 workspace 的 3 份 RSDC twin、chinese 的 3 處與 asd-ste 的 2 處都已改成 identifier，CHANGES.md 已通知 Forge。

### 2026-11-28

#### 當天摘要

- 連結改成文字
  - [[Task 141]] 刪掉了 MermaidView-RSDC，指向它的連結改成檔名的文字；意思不變。

#### 當天成果

- 狀態：完成——template twin、本 workspace 的 3 份 RSDC twin、chinese 的 3 處與 asd-ste 的 2 處都已改成 identifier，CHANGES.md 已通知 Forge。
- 指向 MermaidView-RSDC 的連結改成檔名的文字（[[Task 141]]）。

### 2026-12-01

#### 當天摘要

- 改連結
  - imp-home 的連結改指 `skill-groups/archived/skills/imp-home/`，字句沒有改（[[Task 177]]）。

#### 當天成果

- 狀態：完成——template twin、本 workspace 的 3 份 RSDC twin、chinese 的 3 處與 asd-ste 的 2 處都已改成 identifier，CHANGES.md 已通知 Forge。
