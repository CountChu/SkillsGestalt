# Task 250 - 修正 run_skill_checks.py 檢查 Forge 的 skill 時的 2 個 checker 缺陷

**Status**：
- 完成——rule 3 給 `depends_on.py check` 加上 `--config`；`check_change_tree.py` 與 `skill_dir()` 略過沒有路徑的 skill group；GeminiChatForge 的 fill-titles 檢查 0 FAIL，兩個測試全 PASS。

**Goal**：
- `run_skill_checks.py` 檢查 Forge 的 skill 時，rule 3 與 rule 6 不再因為 checker 的缺陷而 FAIL。
  - rule 3 給 `depends_on.py check` 加上 `--config`，header quote 可以寫 `{skillGroups.common}`。
  - `config.yaml` 的 `skillGroups` 有空的鍵，例如 `external:`，script 不再停在 `TypeError`。
- rule doc、它們的 `-tw.md` 與測試跟著改。

**Raised**：
- 2026-12-16，GeminiChatForge 的 Task 8 以 run_skill_checks.py 檢查它的 dedi skill fill-titles，rule 3 與 rule 6 各有一個 FAIL，都是 SkillsGestalt 的 checker 缺陷

**Depends on**：
- —

**Related**：
- —

## 1. 背景

- Task 8 @ GeminiChatForge 以 gen-skill 寫了 fill-titles，放在它的 dedi skill group `.claude/skills/`。
- [run_skill_checks.py](../skill-groups/common/scripts/run_skill_checks.py) 找到 3 個 FAIL；lint rule 4 是 skill 本身的問題，已在 GeminiChatForge 修好，另外 2 個是本 workspace 的 checker 缺陷。

**表 1：2 個 checker 缺陷**

| Rule | 現象 | 原因 |
| --- | --- | --- |
| rule 3 | `depends_on.py check` exit 2：`names a value of config.yaml: give --config` | README 的 header quote 照 gen-skill 寫 `{skillGroups.common}/...`，script 沒給 `--config` |
| rule 6 | `check_change_tree.py` 停在 `Resolver.__init__` 的 `TypeError` | GeminiChatForge 的 `config.yaml` 在 `skillGroups` 下有空的 `external:`，值是 None |

### 白話說明

run_skill_checks.py 是自動檢查一個 skill 的程式。
Forge（用 SkillsGestalt 共用 skill 的另一個 repository）的 skill 拿去檢查時，程式本身有兩個小錯，讓沒有問題的 skill 也被判失敗。
本 task 修好這兩個錯，並加上測試。
一句話：讓檢查程式在 Forge 的 skill 上不再誤判失敗。

## 2. 結論

- 2 個缺陷都修好，fill-titles 的檢查 0 FAIL。

**表 2：改動**

| 檔 | 改動 |
| --- | --- |
| [run_skill_checks.py](../skill-groups/common/scripts/run_skill_checks.py) | rule 3 一律給 `--config <root>/config.yaml`；`skill_dir()` 略過沒有路徑的 skill group |
| [check_change_tree.py](../skill-groups/common/scripts/check_change_tree.py) | `Resolver` 略過沒有路徑的 skill group |
| [test_run_skill_checks.py](../skill-groups/common/scripts/test_run_skill_checks.py) | 加 2 個 case，26 of 26 PASS |
| [test_check_change_tree.py](../skill-groups/common/scripts/test_check_change_tree.py) | 加 1 個 case，24 of 24 PASS |
| [run_skill_checks.md](../skill-groups/common/scripts/run_skill_checks.md) 與 twin | rule 1 的 Exceptions、rule 3 的 Rule 與 Cause |
| [check_change_tree.md](../skill-groups/common/scripts/check_change_tree.md) 與 twin | rule 4 的 Exceptions |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 在 GeminiChatForge 重現 2 個 FAIL，找出原因

### 收集的資料

- 見表 1；`hooks.py` 的 rule 8 已經在有 `config.yaml` 時給 `--config`。

### 要問使用者的問題

- ✅ rule 3 怎麼給 `--config`
- ✅ 在哪裡略過沒有路徑的 skill group
- ✅ rule doc 怎麼改
- ✅ 加哪些測試
- ✅ 要不要寫 CHANGES.md
- ✅ 要不要開 task
- ✅ 分幾個 commit

### 使用者的回答

- rule 3 一律給 `--config`。
- 兩支 script 都略過沒有路徑的 skill group，不出訊息。
- 改 Rule 與 Exceptions 行，twin 一起改。
- 每個缺陷各一個測試 case。
- 不寫 CHANGES.md，commit message 寫 `No Forge change`。
- 原本選不開 task；hook 要求 subject 以 `task N: ` 開頭，改選以 new_task.py 開本 task。
- 一個 commit。

## 4. 要做的

- ✅ Step 1 - 改 `run_skill_checks.py` 的 rule 3 與 `skill_dir()`，改 `check_change_tree.py` 的 `Resolver`
- ✅ Step 2 - 加測試 case，改 rule doc 與 twin，一個 commit

## 5. 驗證

- 在 GeminiChatForge 跑 `run_skill_checks.py fill-titles`，沒有 FAIL：verdict PASS，0 failure。
- 加上 `--files .claude/skills/fill-titles/SKILL.md`，rule 6 會跑，沒有 `TypeError`：只有 change tree 的 WARN。
- `test_run_skill_checks.py` 26 of 26 PASS，`test_check_change_tree.py` 24 of 24 PASS；拿掉修正時，3 個新 case 都 FAIL。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 兩個 checker 缺陷的修正只和這兩支 script 有關。

## 7. 日誌

### 2026-12-16

#### 當天摘要

- 開 task 與修正
  - 由 GeminiChatForge 的 session 開出；重現 2 個 FAIL，問了 8 題，改兩支 script、rule doc 與測試。
- 驗證
  - fill-titles 的檢查 0 FAIL，兩個測試全 PASS。

#### 當天成果

- 狀態：完成——rule 3 給 `depends_on.py check` 加上 `--config`；`check_change_tree.py` 與 `skill_dir()` 略過沒有路徑的 skill group；GeminiChatForge 的 fill-titles 檢查 0 FAIL，兩個測試全 PASS。
- commit：結案的 commit，只在本機。
