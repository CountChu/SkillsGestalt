# Task 176 - hook 的規則 1 接受 agencies 的 chore，pull-forge 的 template 寫 step

**Status**：
- 完成——hook 的規則 1 接受 `agencies` 裡恰好一個 agency 有、不是私有、摘要表有文字列的 chore；hooks.md 與 twin 寫明這個例外，`test_hooks.py` 多了 4 個 case；`pull-forge-tmp.md` 的兩處「步驟」改成 step；CHANGES.md 記一則。

**Goal**：
- Forge 做 SkillsGestalt 的 chore（例如 [follow-gestalt](../chores/follow-gestalt.md)、[keep-english](../chores/keep-english.md)）之後，能以 chore 規定的 `chore <name>: ` commit：
  - hook 的規則 1 也接受 `config.yaml` 的 `agencies` 中某個 agency 的 `chores/<name>.md`，不只本 repo 的。
  - [hooks.md](../skill-groups/common/hooks/hooks.md) 與 twin 的規則 1 寫明這個例外；`test_hooks.py` 有對錯兩個 case。
- 從 template 建出的 Forge chore 通過 `check_chores.py` 的規則 19：
  - [pull-forge-tmp.md](../skill-groups/common/templates/forge/chores/pull-forge-tmp.md) 的兩處「步驟」改成 step。
  - 另兩份 template 與 `templates/forge/` 的其他檔沒有規則 19 會擋下的譯法。
- [CHANGES.md](../skill-groups/common/CHANGES.md) 記一則：已經從 template 複製了 pull-forge 的 Forge，照改這兩行。

**Raised**：
- 2026-11-28，InvestFeed 做 follow-gestalt 時，hook 的規則 1 擋下 `chore follow-gestalt: ` 的 commit，因為 follow-gestalt 是 SkillsGestalt 的 chore，Forge 的 `chores/` 沒有它；同一次，`check_chores.py` 的規則 19 擋下從 `pull-forge-tmp.md` 複製來的兩處「步驟」。
  使用者要在 SkillsGestalt 開一個 task 一起修。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158.6]] - git hook：commit 的開頭、只 commit 自己的 hunk 與 pre-commit 檢查 | 它寫了 hook 的規則 1；本 task 給規則 1 加上 `agencies` 的例外。 |
| [[Task 166]] - 每個 Forge 都有 install-forge、publish-forge、pull-forge 三個 chore | 它寫了 `pull-forge-tmp.md`；本 task 改掉其中規則 19 會擋下的兩行。 |
| [[Task 158]] - 盤點規則，評估改成 deterministic check 與省 token | 規則 19 與 hook 都是它的 deterministic check；本 task 修兩者之間的衝突。 |

## 1. 背景

- [follow-gestalt](../chores/follow-gestalt.md) 的第 5 步要 Forge 只 commit 本 agency 自己的檔，前綴 `chore follow-gestalt: `；Forge 經 `agencies` 做這個 chore，它的 `chores/` 沒有 `follow-gestalt.md`。
- [hooks.py](../skill-groups/common/hooks/hooks.py) 的 `rule1` 在 subject 是 `chore <name>: ` 時，要 `chores/<name>.md` 在本 repo 的 index 裡，否則 FAIL：`chores/follow-gestalt.md is not in the index`。
  - hook 是 Task 158.6 加的；在那之前，InvestFeed 在 2026-11-27 以 `chore follow-gestalt: ` commit 過一次。
  - 2026-11-28 InvestFeed 這次被擋下，使用者決定改用 `chore pull-forge: ` 的名義 commit，因為 pull-forge.md 在那次 commit 裡。
- [check_chores.py](../skill-groups/common/scripts/check_chores.py) 的規則 19 對 chore 檔中 keep-English 的 Flagged 譯法報 FAIL；`pull-forge-tmp.md` 第 27 與 42 行的「步驟」被它擋下，所以每個以 `setup_forge.py --remote` 建的 Forge，第一次跑 `check_chores.py` 就是 FAIL。
  - `install-forge-tmp.md` 與 `publish-forge-tmp.md` 的 `### 步驟` 標題沒有被擋下。

## 2. 結論

- Forge 做 SkillsGestalt 的 chore 之後，可以用 `chore <name>: ` commit：`hooks.py` 的 `rule1` 在 `chores/<name>.md` 不在 index 時，改由 `agency_chore` 檢查三個條件：
  - `config.yaml` 的 `agencies` 恰好有一個 agency 有 `chores/<name>.md`。
  - 那個檔沒有 `**Private**：` 行。
  - index 裡的 chore 摘要表有一列以文字寫出 `<name>`，和 `check_chores.py` 的規則 4 一致。
- task 的檢查沒變；`chore no-such-chore: ` 仍被擋下，訊息改成也說出沒有 agency 有它。
- `pull-forge-tmp.md` 第 27 與 42 行改成 step；`templates/forge/` 其他檔沒有規則 19 會擋的譯法，因為規則 19 跳過標題，`### 步驟` 不算。
- InvestFeed 已改過這兩行；InvestForge 的工作區也已改、還沒 commit；其他 Forge 照 CHANGES.md 改。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ hook 的規則 1 怎麼找到 `agencies`：hook 讀得到 `config.yaml` 嗎，它的 `agencies` 指到的 repo 的 `chores/<name>.md` 是否存在就夠，或還要在 Forge 的 chore 摘要表裡。
- ✅ 規則 19 為什麼放過 `### 步驟` 標題；`templates/forge/` 的其他檔有沒有它會擋下的譯法。
- ✅ 已經有 pull-forge 的 Forge 有哪些（InvestFeed 已改過這兩行）。

### 收集的資料

- `hooks.py` 已有 `load_config`，讀 Forge 根目錄的 `config.yaml`；Forge 的 `config.yaml` 有 `agencies: SkillsGestalt: {gestaltRoot}`。
- `check_chores.py` 的規則 4 已檢查：摘要表的文字列，要恰好一個 agency 有 `chores/<name>.md`；規則 18 擋下別的 agency 的私有 chore。
- 規則 19 用 `check_tasks.py` 的 `renderings()`，它經 `prose_lines` 跳過標題，所以 `### 步驟` 不算；掃 `templates/forge/` 所有 `.md`，只有 `pull-forge-tmp.md` 的 L27 與 L42。
- 這台電腦上有 pull-forge 的 Forge：InvestFeed（已改成 step）與 InvestForge（還是「步驟」）。

### 要問使用者的問題

- ✅ 規則 1 的例外：只要 `agencies` 某個 agency 有 `chores/<name>.md` 就放行，或還要那個 chore 在 Forge 的 chore 摘要表裡？
- ✅ hook 從哪裡讀 `agencies`？
- ✅ 別的 agency 的私有 chore 怎麼辦？
- ✅ `pull-forge-tmp.md` 的「步驟」怎麼改？
- ✅ InvestForge 的 `chores/pull-forge.md` 怎麼處理？
- ✅ CHANGES.md 怎麼記？

### 使用者的回答

- 規則 1 的例外：摘要表要有文字列，而且 `agencies` 恰好一個 agency 有檔，和 `check_chores.py` 的規則 4 一致。
- 讀根目錄的 `config.yaml`，用現有的 `load_config`。
- 私有 chore 也擋下，和規則 18 一致。
- 「步驟」改成 step，和 InvestFeed 一樣。
- InvestForge 只靠 CHANGES.md，本 task 不動別的 repo。
- CHANGES.md 一則記兩件事。

## 4. 要做的

- ✅ Step 1 - 收集「要收集的資料」，問完「要問使用者的問題」之後，再寫成清楚的 step。
- ✅ Step 2 - `hooks.py`：`rule1` 多收 `config`，chore 不在 index 時呼叫新的 `agency_chore`；`summary_names` 從 index 讀 chore 摘要表的文字列。
- ✅ Step 3 - `test_hooks.py` 加 4 個 case：別的 agency 的 chore 有列放行；沒有 agency、沒有列、私有各擋下。
- ✅ Step 4 - hooks.md 與 twin 的規則 1 寫明例外、對錯的例子與三個新訊息。
- ✅ Step 5 - `pull-forge-tmp.md` 第 27 與 42 行的「步驟」改成 step。
- ✅ Step 6 - CHANGES.md 的 2026-11-28 加一則。

## 5. 驗證

- ✅ 在 InvestFeed 跑 `hooks.py commit-msg`：`chore follow-gestalt: `、`chore keep-english: `、`chore pull-forge: ` 放行，`chore no-such-chore: ` 擋下。
- ✅ 以 `setup_forge.py --remote` 在 scratchpad 建一個 Forge，`check_chores.py` 是 PASS，規則 19 通過；它的摘要表還沒有 follow-gestalt 的列，所以規則 1 照設計擋下 `chore follow-gestalt: `。
- ✅ hooks.md 與 twin 的 `check_parity.py` 是 0 failure，`test_hooks.py` 39 個 case 都通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-28

#### 當天摘要

- 建立 task
  - 由 InvestFeed 的 session 以 `new_task.py` 建立：讀了 `hooks.py` 的 `rule1`、hooks.md 的規則 1、follow-gestalt 的第 5 步，與 `pull-forge-tmp.md` 被規則 19 擋下的兩行。
- 收集資料與問使用者
  - 讀了 `load_config`、`check_chores.py` 的規則 4、18、19 與 `renderings()`；掃了 `templates/forge/` 與 InvestFeed、InvestForge 的 pull-forge。
  - 分兩輪問了使用者 6 個問題，決定見「使用者的回答」。
- 改 hook 與 template
  - `hooks.py` 加 `agency_chore` 與 `summary_names`；`test_hooks.py` 加 4 個 case；hooks.md 與 twin 的規則 1 寫明例外。
  - `pull-forge-tmp.md` 兩處改成 step；CHANGES.md 加一則。
  - 「5. 驗證」三條都通過。

#### 當天成果

- 狀態：完成——hook 的規則 1 接受 `agencies` 裡恰好一個 agency 有、不是私有、摘要表有文字列的 chore；hooks.md 與 twin 寫明這個例外，`test_hooks.py` 多了 4 個 case；`pull-forge-tmp.md` 的兩處「步驟」改成 step；CHANGES.md 記一則。
- commit 只在本機。
