# Task 62.7 - asd-ste 的 Step 7 只重記本 workspace 的依賴方

**Status**：
- 尚未開始——要等 InvestForge 的依賴巡檢 chore 建好、跑過一次。

**Goal**：
- asd-ste 的 Step 7 只以本 workspace 的資料夾與它的 `skillGroups` 根目錄為 `--root`，不再問其他 workspace：
  - SKILL.md、README.md 與兩份中文版一起改，README 列出的檢查都通過。
  - [[rerecord-ste-custom]] 的第 1 步只留 `--root .`。

**Raised**：
- 2026-10-18，[[Task 62]] 拆出的第 7 步：上游停在自己的邊界。

**Depends on**：
- [[Task 62.5]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 32]] - 人工審核 STE 草稿，通過後由 asd-ste 取代原檔 | 已完成，32.9–32.11 都取代過了，不會再為它跑 Step 7；之後跑 Step 7 的是新的 STE 取代。 |
| [[Task 55]] - 建立依賴巡檢的 chore：定期找出檔頭紀錄 stale 的文件 | 這裡的依賴巡檢 chore；本 workspace 的依賴方由它與 Step 7 重記。 |
| Task 11 @ InvestForge - 建立依賴巡檢的 chore：定期找出檔頭紀錄過期的文件 | 建立 InvestForge 的依賴巡檢 chore；建好、跑過一次之後，本 task 才能做。<!-- keep-english: ok --> |

## 1. 背景

- asd-ste 的 Step 7 找依賴方時，要問使用者還有哪些 workspace 用這個 skill group，把它們的資料夾加成 `--root`。
  它在 [SKILL.md](../skill-groups/common/skills/asd-ste/SKILL.md) 的第 566–567 行。
- 所以這裡以 STE 版取代一份共用檔時，會直接去 InvestForge 重記指紋，commit 用這裡的編號；例如 [[Task 32.1]]、[[Task 32.2]] 與 [[Task 32.8]]。
- [[rerecord-ste-custom]] 的第 1 步也一樣：其他用這個 skill group、而且有 STE 檔的 workspace，各加一個 `--root`；改這個 chore 這件事記在本 task。
- [[Task 32]] 的「要做的」也寫著，重記時要找其他 workspace（例如 InvestForge）裡的文件。
- 能判斷「讀過改動仍然成立」的，是依賴方的主人；InvestForge 的依賴方，改由 InvestForge 自己的依賴巡檢 chore 重記。
- Task 11 @ InvestForge 建立 InvestForge 的依賴巡檢 chore；它建好、跑過一次之後，本 task 才能做。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ InvestForge 的依賴巡檢 chore 已建好，而且至少跑過一次；Task 11 @ InvestForge 建它。

### 收集的資料

—

### 要問使用者的問題

- ⬜ 取代之後，Step 7 要不要告訴使用者：其他 workspace 的依賴方，會在它們下一次依賴巡檢時重記。
  這句話不點名任何一個 workspace。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 確認 InvestForge 的依賴巡檢 chore 已建好，而且至少跑過一次；Task 11 @ InvestForge 建它。
- ⬜ Step 2 - 先讀 asd-ste 的 [README.md](../skill-groups/common/skills/asd-ste/README.md) 的 When the Skill Is Changed，照它改。
- ⬜ Step 3 - Step 7 只以本 workspace 的資料夾與它的 `skillGroups` 根目錄為 `--root`，不再問其他 workspace；SKILL.md、README.md 與兩份中文版一起改，跑 README 列出的檢查。
- ⬜ Step 4 - [[rerecord-ste-custom]] 的第 1 步只留 `--root .`；改 chore 這件事記在本 task。
- ⬜ Step 5 - [[Task 32]] 的「要做的」那一條改成只找本 workspace。

## 5. 驗證

- asd-ste 的 README 列出的檢查都通過。
- 照新的 Step 7 取代下一份共用檔時，`draft.py dependents` 只給本 workspace 的 `--root`，這裡的 task 日誌沒有寫到 InvestForge。
- `check_chores.py` PASS。

## 6. 知識

—

## 7. 日誌

### 2026-10-18

#### 當天摘要

- 提出
  - 從 [[Task 62]] 拆出。
  - 查到 [[rerecord-ste-custom]] 的第 1 步也會加其他 workspace 的 `--root`，一起列進來。

#### 當天成果

- 狀態：尚未開始——要等 InvestForge 的依賴巡檢 chore 建好、跑過一次。
- 要改的有 asd-ste 的 Step 7 與 [[rerecord-ste-custom]] 的第 1 步。

### 2026-10-19

#### 改動

- [[Task 62.5]] 在 InvestForge 開了 Task 11 @ InvestForge，第 1 步與「驗證」寫上它。
