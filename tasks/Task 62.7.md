# Task 62.7 - asd-ste 的 Step 7 只重記本 workspace 的依賴方

**Status**：
- 完成——asd-ste 的 Step 7 與 rerecord-ste-custom 的第 1 步只給 `--root .`；下游的依賴方改由 CHANGES.md 的條目與 [[follow-gestalt]] 重記，不再等 Task 11 @ InvestForge。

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
  它在 [SKILL.md](../skill-groups/common/skills/asd-ste/SKILL.md) 的第 570–571 行（2026-11-29）。
- 所以這裡以 STE 版取代一份共用檔時，會直接去 InvestForge 重記指紋，commit 用這裡的編號；例如 [[Task 32.1]]、[[Task 32.2]] 與 [[Task 32.8]]。
- [[rerecord-ste-custom]] 的第 1 步也一樣：其他用這個 skill group、而且有 STE 檔的 workspace，各加一個 `--root`；改這個 chore 這件事記在本 task。
- [[Task 32]] 的「要做的」也寫著，重記時要找其他 workspace（例如 InvestForge）裡的文件。
- 能判斷「讀過改動仍然成立」的，是依賴方的主人；InvestForge 的依賴方，改由 InvestForge 自己的依賴巡檢 chore 重記。
- Task 11 @ InvestForge 建立 InvestForge 的依賴巡檢 chore；它建好、跑過一次之後，本 task 才能做。
  2026-11-29，Task 11 @ InvestForge 仍是尚未開始。
- 2026-11-29 的更新：本 task 開出之後，下游自己重記已經有別的路，可能不必等 Task 11 @ InvestForge。
  - common 改了東西，就在 [CHANGES.md](../skill-groups/common/CHANGES.md) 寫一筆「Forge 要做的」，常有一句「記錄 X 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記」；每個 Forge 以 [[follow-gestalt]] 處理這些條目，InvestForge 也是 Forge。
  - hook 的規則 8 在每個 commit 對 staged 的 Markdown 跑 `depends_on.py check`，報出 CHANGED；它只看各 workspace 自己的檔。

## 2. 結論

- 做到的：
  - [asd-ste](../skill-groups/common/skills/asd-ste/SKILL.md) 的 Step 7 與 twin：`draft.py dependents` 只給 `--root .` 與本 workspace 的 `skillGroups` 根目錄，不再問其他 workspace；加一句說用這個 skill group 的 workspace 自己重記；原檔在 common 時，叫人在 commit 加一筆 CHANGES.md，請每個 Forge 重記。
  - [[rerecord-ste-custom]] 的第 1 步只給 `--root .`。
  - CHANGES.md 寫一筆，告訴 Forge 這個改動。
- 驗證：
  - `draft.py dependents skill-groups/common/rules/md-style.md --root .` 列出 32 份依賴方，全在本 workspace。
  - asd-ste 的 SKILL pair 的 `check_parity.py` 與 `diff_md.py --verify` 都是 0 failure，`check_md_style.py` 給 PASS；`check_chores.py` PASS。
  - `run_skill_checks.py asd-ste` 的唯一 FAIL 是別的 session 正在寫的 reduce-md 的 README，與本 task 無關。
- 沒做到的：
  - 「5. 驗證」的「照新的 Step 7 取代下一份共用檔」要等下一次真的取代；使用者選擇現在以 `draft.py dependents` 驗證。
  - [[Task 32]] 照使用者的選擇不改。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ InvestForge 的依賴巡檢 chore 已建好，而且至少跑過一次；Task 11 @ InvestForge 建它。
  2026-11-29 它仍是尚未開始；使用者改靠 CHANGES.md 與 [[follow-gestalt]]，這一項不再是前提。

### 收集的資料

- asd-ste 的 Step 7 在 `SKILL.md` 第 570–571 行問其他 workspace，再加成 `--root`；README pair 沒有寫到其他 workspace 的 `--root`，所以只改 SKILL pair。
- [[rerecord-ste-custom]] 的第 1 步（chore 檔第 21 行）叫人為其他有 STE 檔的 workspace 各加一個 `--root`。
- [[Task 32]] 已完成，它的 Goal 寫「重記記錄原檔的文件的指紋，包括其他 workspace 的文件」，那是當時的做法。

### 要問使用者的問題

- ✅ 取代之後，Step 7 要不要告訴使用者：其他 workspace 的依賴方，會在它們下一次依賴巡檢時重記。
  這句話不點名任何一個 workspace。
- ✅ 下游的重記靠什麼：照原計畫等 Task 11 @ InvestForge 的依賴巡檢 chore，或改靠 CHANGES.md 的條目與 [[follow-gestalt]]，那樣本 task 現在就能做。

### 使用者的回答

- 2026-11-29 分兩輪問了 6 題：
  - 下游的依賴方靠 CHANGES.md 的條目與 [[follow-gestalt]] 重記，現在就做，不再等 Task 11 @ InvestForge。
  - Step 7 加一句：不加別的 workspace 的資料夾，用這個 skill group 的 workspace 自己重記，不點名任何 workspace。
  - [[Task 32]] 不改，那是當時的做法；拿掉 Step 5。
  - [[rerecord-ste-custom]] 的第 1 步只留 `--root .`。
  - 原檔在 common 時，Step 7 叫人在 commit 加一筆 CHANGES.md，請每個 Forge 重記。
  - 驗證：對一份共用檔跑 `draft.py dependents --root .`，結果寫進結論。

## 4. 要做的

- ⊘ Step 1 - 確認 InvestForge 的依賴巡檢 chore 已建好，而且至少跑過一次；Task 11 @ InvestForge 建它。
  使用者改靠 CHANGES.md 與 [[follow-gestalt]]，這一步取消。
- ✅ Step 2 - 先讀 asd-ste 的 [README.md](../skill-groups/common/skills/asd-ste/README.md) 的 When the Skill Is Changed，照它改。
- ✅ Step 3 - Step 7 只以本 workspace 的資料夾與它的 `skillGroups` 根目錄為 `--root`，不再問其他 workspace；SKILL.md、README.md 與兩份中文版一起改，跑 README 列出的檢查。
- ✅ Step 4 - [[rerecord-ste-custom]] 的第 1 步只留 `--root .`；改 chore 這件事記在本 task。
- ⊘ Step 5 - [[Task 32]] 的「要做的」那一條改成只找本 workspace。
  使用者決定不改已完成的 [[Task 32]]，這一步取消。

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

#### 當天摘要

- 改動
  - [[Task 62.5]] 在 InvestForge 開了 Task 11 @ InvestForge，第 1 步與「驗證」寫上它。

#### 當天成果

- 狀態：尚未開始——要等 InvestForge 的依賴巡檢 chore 建好、跑過一次。
- 第 1 步與「驗證」寫上 Task 11 @ InvestForge。

### 2026-11-29

#### 當天摘要

- 照現況更新
  - 行號改成第 570–571 行；背景加 CHANGES.md 的條目、[[follow-gestalt]] 與 hook 的規則 8；要問的問題加一題。
- 做本 task
  - 分兩輪問了 6 題：改靠 CHANGES.md 與 [[follow-gestalt]]，不再等 Task 11 @ InvestForge；不改 [[Task 32]]。
  - 改 asd-ste 的 Step 7 與 twin、[[rerecord-ste-custom]] 的第 1 步，寫 CHANGES.md 的一筆；`draft.py dependents --root .` 只列本 workspace 的 32 份依賴方。

#### 當天成果

- 狀態：完成——asd-ste 的 Step 7 與 rerecord-ste-custom 的第 1 步只給 `--root .`；下游的依賴方改由 CHANGES.md 的條目與 [[follow-gestalt]] 重記，不再等 Task 11 @ InvestForge。
- twin 用 chinese skill 的 run 261129.112。
