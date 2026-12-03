# Task 212 - 建立 build-bundle skill：把 workspace 做成 git bundle，publish 與 pull 的 chore 改用它

**Status**：
- 完成——skill build-bundle 把 repo 的每個分支與 tag 做成 bundle，驗證後放到 `gestaltBundle` 或 Dropbox/2-Areas-I，檔名在 `.bundle` 前加上月份，例如 `SkillsGestalt-12.bundle`；publish-gestalt 與 pull-gestalt 的最後一步改執行它。

**Goal**：
- `/build-bundle` 把 workspace 的 git repository 做成一個 bundle，驗證後搬到它的目錄。
  - 目的地依序是 prompt 給的路徑、`config.local.yaml` 的 `gestaltBundle`、Dropbox/2-Areas-I。
  - 檔名在 `.bundle` 前加上 `-{mm}`，`{mm}` 是執行當天的月份，每個月一個 bundle。
- publish-gestalt 與 pull-gestalt 做 bundle 的那一步改成執行這個 skill。

**Raised**：
- 2026-12-03，使用者要一個 skill 把 workspace 自己做成 git bundle，放到 Dropbox/2-Areas-I

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 210]] - SkillsGestalt 搬出 Dropbox：bundle 備份改用 config.local.yaml 的 gestaltBundle | 它把 bundle 備份寫進兩個 chore；本 task 把那一行指令改成 skill，沒設 `gestaltBundle` 時不再跳過。 |

## 1. 背景

- publish-gestalt 第 7 步與 pull-gestalt 第 11 步各自寫一行 `git bundle create … && git bundle verify … && mv …`，路徑是 `config.local.yaml` 的 `gestaltBundle`，沒有這個鍵就不備份。
- repo 已搬出 Dropbox（[[Task 210]]），GitHub 上只有快照，work branch 的歷史與 `archive/*` tag 只靠這個 bundle 備份。
- 使用者要一個 skill `/build-bundle` 隨時做這件事，預設放到 Dropbox/2-Areas-I。

### 白話說明

git bundle 是把整個 repo 的歷史打包成一個檔，可以從它還原。
以前只有發佈與拉取時會做，指令抄在兩個地方；現在做成一個 skill，隨時可以跑，兩個 chore 也呼叫它。
一句話：一個指令就把 repo 備份到 Dropbox。

## 2. 結論

- 新的 skill [build-bundle](../skill-groups/common/skills/build-bundle/SKILL.md) 在 `common`，沒有中文版、MD report 與 step file。
- [build_bundle.py](../skill-groups/common/skills/build-bundle/scripts/build_bundle.py) 先寫 `.tmp`、驗證，再換掉舊的 bundle；失敗時舊的 bundle 留著。
  - 路徑依序是 `--dest`、`config.local.yaml` 的 `gestaltBundle`、`~/Library/CloudStorage/Dropbox/2-Areas-I`、`~/Dropbox/2-Areas-I`；檔名是 workspace 目錄名加 `.bundle`。
  - 每個路徑都在 `.bundle` 前加上 `-{mm}`，例如 `SkillsGestalt-12.bundle`；明年同一個月才會蓋掉，所以最多留 12 個；沒有月份的舊檔 `SkillsGestalt.bundle` 留著不動。
  - [test_build_bundle.py](../skill-groups/common/skills/build-bundle/scripts/test_build_bundle.py) 的 8 個例子都通過。
- publish-gestalt 第 7 步與 pull-gestalt 第 11 步改執行 build-bundle；沒設 `gestaltBundle` 時寫到 Dropbox/2-Areas-I，不再跳過。
- 第一次執行寫出 `SkillsGestalt.bundle`；加上月份後，build-bundle run 261203.3 寫出 `SkillsGestalt-12.bundle`，22.3 MB，41 個 ref，verify okay。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 兩個 chore 現在怎麼做 bundle，`gestaltBundle` 在哪個設定檔。

### 收集的資料

- 兩個 chore 的指令相同，`gestaltBundle` 只在 `config.local.yaml`，`config.yaml` 沒有它。

### 要問使用者的問題

- ✅ skill group、目的地、script 或指令、兩個 chore 要不要改用 skill。
- ✅ 輸出與 Working Dir、中文版、沒設 `gestaltBundle` 時 chore 怎麼做、task 與 commit。
- ✅ Step 2 前：`mm` 指什麼、加在哪些路徑、沒有月份的舊檔、文件怎麼寫、改完要不要執行。

### 使用者的回答

- 都選了建議：放在 `common`；先讀 `gestaltBundle`，沒有時用 Dropbox/2-Areas-I，prompt 也可以給目的地；寫成 script；兩個 chore 改執行 skill。
- 沒有 MD report、step file 與 Working Dir；不要中文版；chore 沒設 `gestaltBundle` 時也用預設目錄；開新 task，一次 commit。
- Step 2 也都選了建議：`mm` 是執行當天的月份；不論路徑從哪裡來都加；舊的 `SkillsGestalt.bundle` 不動；文件寫成 `<name>-{mm}.bundle`；改完執行一次；記在本 task。

## 4. 要做的

- ✅ Step 1 - 用 gen-skill 建立 build-bundle 與它的 script、測試，改兩個 chore，執行一次。
- ✅ Step 2 - bundle 的檔名在 `.bundle` 前加上 `-{mm}`，改 script、測試、SKILL.md、README.md 與兩個 chore，執行一次。

## 5. 驗證

- `test_build_bundle.py` 全部通過，`run_skill_checks.py build-bundle` 是 PASS，`locate.py build-bundle` 只給一行。
- 執行 `/build-bundle` 後，`git bundle verify` 是 okay，bundle 有 work branch 最新的 commit。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-03

#### 當天摘要

- 開 task 並問問題
  - 使用者用 `/gen-skill` 要一個 skill 把 workspace 做成 git bundle；問了兩輪 8 題，都選了建議。
- 建立 skill
  - gen-skill run 261203.1 建立 build-bundle 的 SKILL.md、README.md、script 與測試；測試 8 個都通過，`run_skill_checks.py` 是 PASS。
  - publish-gestalt 與 pull-gestalt 做 bundle 的那一步改執行 build-bundle。
  - build-bundle run 261203.1 寫出 `SkillsGestalt.bundle`，verify okay。
- 檔名加上月份
  - 使用者要檔名像 `SkillsGestalt-12.bundle`；又問了 6 題，都選了建議，重開本 task 做 Step 2。
  - script 在每個路徑的 `.bundle` 前加 `-{mm}`；測試 8 個都通過；build-bundle run 261203.3 寫出 `SkillsGestalt-12.bundle`，verify okay。

#### 當天成果

- 狀態：完成——skill build-bundle 把 repo 的每個分支與 tag 做成 bundle，驗證後放到 `gestaltBundle` 或 Dropbox/2-Areas-I，檔名在 `.bundle` 前加上月份，例如 `SkillsGestalt-12.bundle`；publish-gestalt 與 pull-gestalt 的最後一步改執行它。
- Step 1 是 commit c9a0f8c9，Step 2 是當天最後一個 task 212 的 commit；commit 只在本機。
