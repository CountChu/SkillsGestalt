# Task 147 - 修正 check_tasks.py 在 vault 外掃描整個硬碟時的 PermissionError

**Status**：
- 完成——`check_tasks.py` 與 `check_chores.py` 一定要給 `--vault`，不再自己找 vault，也就不會掃整個硬碟

**Goal**：
- `check_tasks.py` 與 `check_chores.py` 不再掃描整個硬碟：
  - `--vault` 一定要給，沒給或不是資料夾時以 exit 2 結束。
  - 產生 AGENTS.md 的 template、rule doc 與 Forge 的設定都照著給 `--vault`。

**Raised**：
- 2026-11-19，把 task-summary.md 分成三節時，在 scratchpad 放一份摘要檔測試 `check_tasks.py`，沒給 `--vault`，結果印出 traceback 中止；使用者決定開 task。

**Depends on**：
- —

**Related**：

- —

## 1. 背景

- 重現：摘要檔放在 scratchpad，`--tasks-dir tasks` 指向 repo，不給 `--vault`。
  `check_tasks.py` 在第 10 項檢查（references）印出 traceback：`PermissionError: [Errno 13] Permission denied: '/usr/sbin/weakpass_edit'`。
- 原因有兩層，都在 [check_tasks.py](../skill-groups/common/scripts/check_tasks.py)：
  - `vault_root()`：沒有 `--vault`，摘要檔的上層也沒有 `.obsidian` 時，取摘要檔資料夾與 tasks 資料夾的共同上層；兩者在不同的地方時，共同上層是 `/`。
  - `known_names()`：先跑 `git -C <vault> ls-files`；`/` 不是 git repository，git 以 128 結束，於是改用 `root.rglob('*')` 掃 vault 下的每個檔，等於掃整個硬碟。
    `is_file()` 碰到沒有權限的檔，丟出 `PermissionError`，沒有人接住。
- 實際的 workspace 不會遇到：摘要檔與 tasks 都在 repo 裡，共同上層是 repo，`git ls-files` 會成功。

## 2. 結論

- `check_tasks.py` 與 `check_chores.py` 的 `--vault` 改成必填，拿掉自己找 vault 的程式（往上找 `.obsidian`，找不到就取共同上層）；沒給 `--vault`，或給的不是資料夾，都以 exit 2 結束，且在任何檢查之前。
- [AGENTS-tmp.md](../skill-groups/common/templates/AGENTS-tmp.md) 的兩條指令加上 `--vault {vaultDir!q}`；[gen_agents_md.py](../skill-groups/common/scripts/gen_agents_md.py) 從 `config.yaml` 的 `vaultDir` 填入，沒設時是 `.`；`AGENTS.md` 重新產生。
- [config-forge-tmp.yaml](../skill-groups/common/templates/config-forge-tmp.yaml) 多一行註解的 `vaultDir`；[task-rules.md](../skill-groups/common/rules/task-rules.md) 與 [chore-rules.md](../skill-groups/common/rules/chore-rules.md) 的指令加上 `--vault .`，並說明為什麼要給，中文版跟著改。
- CHANGES.md 加了一筆，告訴 Forge 重新產生 `AGENTS.md`、需要時設 `vaultDir`，自己寫的指令也要加 `--vault`。
- 原本 Goal 的「讀不到的檔不中止」與「重現的測試」不做：必填之後不會再掃整個硬碟，使用者決定以指令驗證，不寫測試檔。
- task 與 chore 檔、commit 訊息裡沒有 `--vault` 的舊指令不改，那是當時的紀錄。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ `vault_root()` 與 `known_names()` 還被哪些檢查用到，改了會影響哪些結果。
- ✅ 其他 script（例如 `check_chores.py`）是否有一樣的寫法。

### 收集的資料

- `vault_root()` 與 `known_names()` 只有第 10 項檢查用到：判斷 wikilink 指的檔在不在。
- `check_chores.py` 有一模一樣的兩個函式，也有一樣的問題。
- `skill-groups/common/scripts/` 沒有測試的目錄；repo 裡只有 reformat-md 有 `test_reformat.py`。
- 會掃到整個硬碟的，是 AI 在 repo 外測試時把摘要檔複製到暫存資料夾；照 AGENTS.md 的指令在根目錄執行的人不會碰到。
- SkillsGestalt 與 InvestForge 的根目錄都有 `.obsidian`，所以兩邊的 `--vault` 都是 `.`。
- 執行這兩支 script 的指令寫在 AGENTS-tmp.md、task-rules.md、chore-rules.md 與它們的中文版；chore 檔寫的是「執行 AGENTS.md 給的指令」，不必改。

### 要問使用者的問題

- ✅ 共同上層太高時怎麼做：例如改用摘要檔的資料夾、要求給 `--vault` 並以 exit 2 結束，或只在共同上層是 git repository 時才用它。
- ✅ 掃描碰到無法讀的檔時怎麼做：略過那個檔，或以 exit 2 結束並說出原因。
- ✅ 測試放在哪裡、用什麼方式跑。
- ✅ AGENTS-tmp.md 的指令裡，`--vault` 填什麼。
- ✅ `check_chores.py` 要不要一起改。
- ✅ 自己找 vault 的程式要不要拿掉。
- ✅ CHANGES.md 要告訴 Forge 什麼。
- ✅ 舊的指令要不要改。

### 使用者的回答

- 使用者先問：測試時不要把摘要檔放在暫存資料夾，問題不就解了；寫進 memory 也不一定記得。
  結論是改程式最可靠。
- `--vault` 改成必填，不只在猜不出來時才要求。
- AGENTS-tmp.md 填 `--vault {vaultDir!q}`，`vaultDir` 是新的 config 值，預設 `.`。
- `check_chores.py` 一起改；自己找 vault 的程式拿掉。
- 不寫測試檔，用指令驗證後記在本 task。
- CHANGES.md 告訴 Forge：跑 `gen_config.py` 重新產生 `AGENTS.md`，task 在別的 vault 時設 `vaultDir`，自己寫的指令加 `--vault`。
- task 與 chore 檔、commit 訊息裡的舊指令不改。

## 4. 要做的

- ✅ Step 1 - `check_tasks.py` 與 `check_chores.py`：`--vault` 改成必填，拿掉 `vault_root()`，在任何檢查之前確認它是資料夾；改開頭的說明與 `--help`。
- ✅ Step 2 - `gen_agents_md.py` 加上 `{vaultDir}` 與 `{vaultDir!q}`，預設 `.`；AGENTS-tmp.md 的兩條指令加上 `--vault {vaultDir!q}`；config-forge-tmp.yaml 加一行註解的 `vaultDir`；跑 `gen_config.py`。
- ✅ Step 3 - task-rules.md 與 chore-rules.md 的指令加上 `--vault .`，寫出為什麼要給；中文版跟著改；跑 `check_ste.py`、`check_parity.py` 與 `diff_md.py --verify`。
- ✅ Step 4 - 重記記錄 task-rules.md 與 chore-rules.md 的 README；在 CHANGES.md 加一筆。

## 5. 驗證

- 沒給 `--vault`：兩支 script 都以 exit 2 結束。
  結果：exit 2，argparse 說 `--vault` 是必填。
- `--vault` 不是資料夾：在任何檢查之前以 exit 2 結束。
  結果：印出「--vault /nonexist: not a folder」，exit 2。
- 重現的情況：摘要檔在 scratchpad、`--tasks-dir tasks`。
  結果：沒給 `--vault` 時 exit 2，不再掃整個硬碟；給 `--vault .` 時 PASS。
- 本 workspace 照新的 AGENTS.md 指令跑：
  結果：`check_tasks.py` 22 項 PASS，`check_chores.py` 18 項 PASS，`gen_config.py --check` PASS。
- 改過的 STE 檔：`check_ste.py` 的 WARN 與 FAIL 和 HEAD 一樣；中文版的 `check_parity.py` 與 `diff_md.py --verify` 都是 0 failure。

## 6. 知識

—

## 7. 日誌

### 2026-11-19

#### 當天摘要

- 提出
  - 測試 task-summary.md 的三節時發現 traceback；查到 `vault_root()` 取到 `/`，`known_names()` 因此掃整個硬碟。
  - 開 task 前問了使用者 5 個問題。
- 規劃
  - 收集了兩支 script 的寫法與執行它們的指令所在。
  - 使用者問了只要不把摘要檔放在暫存資料夾、或寫進 memory 行不行，結論是改程式最可靠，並決定 `--vault` 一律必填。
  - 再問了 6 個問題，回答在「使用者的回答」；Goal 改成必填的版本。
- Step 1 到 Step 4
  - 兩支 script 的 `--vault` 改成必填；AGENTS-tmp.md、`gen_agents_md.py`、config-forge-tmp.yaml、task-rules.md 與 chore-rules.md 跟著改，`AGENTS.md` 重新產生。
  - 驗證寫在「驗證」；README 重記，CHANGES.md 加一筆。

#### 當天成果

- 狀態：完成——`check_tasks.py` 與 `check_chores.py` 一定要給 `--vault`，不再自己找 vault，也就不會掃整個硬碟
- 沒給 `--vault` 或不是資料夾時，兩支 script 都以 exit 2 結束，不再掃整個硬碟；本 workspace 照新的指令跑都是 PASS。
- 新的 config 值 `vaultDir` 預設 `.`；Forge 要做的寫在 CHANGES.md。
- commit 是結案的這一個，只在本地。

### 2026-11-27

#### 當天摘要

- 改用語
  - 照 keep-English list，1 處譯成中文的 rule doc 改成英文，意思沒有改（[[Task 158.11]]）。

#### 當天成果

- 狀態：完成——`check_tasks.py` 與 `check_chores.py` 一定要給 `--vault`，不再自己找 vault，也就不會掃整個硬碟
