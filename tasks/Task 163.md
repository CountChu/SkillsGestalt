# Task 163 - 把 gen-imp-app 移到 archived

**Status**：
- 完成——gen-imp-app 在 `skill-groups/archived/skills/`，AGENTS.md 的 skill 表、gen-rsdc-app 的 README pair 與 Skills Dashboard 不再有它；[[Task 161.4]] 不再重記它的 README；Forge 照 CHANGES.md 跑 `gen_config.py`

**Goal**：
- gen-imp-app 在 `skill-groups/archived/skills/gen-imp-app/`，不在 common，agent 找不到它，也不能跑它。
- 提到它的地方都跟著改：
  - [gen-rsdc-app 的 README pair](../skill-groups/common/skills/gen-rsdc-app/README.md) 的相依樹拿掉 gen-imp-app。
  - 重跑 `gen_config.py`，AGENTS.md 的 skill 表拿掉它。
  - [archived 的 README.md](../skill-groups/archived/README.md) 指向本 task，寫出移來的原因。
- [CHANGES.md](../skill-groups/common/CHANGES.md) 記一則：gen-imp-app 不在 common 了，Forge 已產生的 owner skill 照常可用。

**Raised**：
- 2026-11-21，開 [[Task 162]] 時，使用者問有了 imp-app 還需要 gen-imp-app 嗎；兩個 workspace 都沒有 gen-imp-app 的 run record，imp-app 已涵蓋它的用途，使用者決定移到 archived，另開 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 162]] - imp-app 拿掉 MD report，歷史合併進 History.md | gen-imp-app 也寫 MD report 與 prompt log；它移走之後，[[Task 162]] 不必改它。 |
| [[Task 161]] - 評估把 RSDC 的兩份 template 與填好的 RSDC 改成 STE | [[Task 161.2]] 與 [[Task 161.4]] 把 gen-imp-app 的 README 列為要處理的檔，移走前要先協調。 |
| [[Task 165]] - wikiDir 拆成 reportDir 與 llmWikiDir，每個 workspace 都是 vault | 它不改 gen-imp-app 的 `wikiDir` 與 `vaultName`，留給本 task 移走；`config.yaml` 已經沒有 `wikiDir`，所以 gen-imp-app 現在在 Step 0 就停。 |
| Task 5 @ InvestForge - 讓 4 個 owner skill 的 design pair 跟上 App 範本 <!-- keep-english: ok --> | 它處理 gen-imp-app 產生的 owner skill；gen-imp-app 移走之後，就不能再用它重新產生 owner skill。 |

## 1. 背景

- gen-imp-app 與 imp-app 是兩種做法：
  - [gen-imp-app](../skill-groups/archived/skills/gen-imp-app/SKILL.md) 為每個 app 產生一個 owner skill，把程式搬進那個 skill，app dir 變成 build 出的產物。
  - [imp-app](../skill-groups/common/skills/imp-app/SKILL.md) 是一個通用的 skill，app dir 就是程式的原始檔，有 doc 指令、C4 model 與 dsl 草稿。
- 使用情形：
  - SkillsGestalt 與 InvestForge 都沒有 `database/skill-runs/gen-imp-app/`。
  - InvestForge 的 `.claude/skills/` 有它產生的 3 個 owner skill：`imp-inv-ctl`、`imp-inv-database`、`imp-inv-tech-rank`，最後在 2026-11-10 改過；它們的 SKILL.md 沒有提到 gen-imp-app。
- 提到 gen-imp-app 的地方：
  - gen-rsdc-app 的 README.md 與 README-tw.md 的相依樹（README.md 267 行）。
  - AGENTS.md 的 skill 表，由 `gen_config.py` 產生。
  - CHANGES.md 的舊的則，是歷史，不改。
  - [[Task 161.2]] 與 [[Task 161.4]] 列了 gen-imp-app 的 README。
- gen-imp-app 在 [[Task 165]] 之後跑不起來：
  - 它的 Step 0（[SKILL.md](../skill-groups/archived/skills/gen-imp-app/SKILL.md) 268–276 行）從 `config.yaml` 找 `wikiDir`，並以它的最後一段當 `vaultName`；缺少必要的 key 就停。
  - [[Task 165.2]] 把 `wikiDir` 改名為 `llmWikiDir`，所以每個 workspace 跑它都在 Step 0 停。
  - 不移走的話，要照 [[Task 165.2]] 改：MD report 寫進 `{reportDir}\gen-imp-app\`，連結用 `obsidian_link.py`，不再有 `vaultName`。
- [archived 的 README.md](../skill-groups/archived/README.md)：這裡的 skill 不在 `skillGroups`，不發佈到 GitHub；要再用時移回 skill group，並以 check-skill 檢查。

## 2. 結論

- gen-imp-app 以 `git mv` 搬到 `skill-groups/archived/skills/gen-imp-app/`；沒進 git 的 `scripts/__pycache__/` 刪掉。
- `gen_config.py` 重寫了 AGENTS.md 的 skill 表；Skills Dashboard（`dashboard/skills.md`）刪掉它的一列。
- [gen-rsdc-app 的 README pair](../skill-groups/common/skills/gen-rsdc-app/README.md) 的「the skills that use this skill」只剩 imp-app。
- [archived 的 README.md](../skill-groups/archived/README.md) 連到本 task。
- README 的 `../../references/` 等相對連結搬過去之後會斷，照 [[Task 148]] 不改：搬回 skill group 時就接上。
- [[Task 161.4]] 的「背景」寫明不再重記 gen-imp-app 的 README。
- [[Task 158]] 的盤點（[[Task 158.2]]、[[Task 158.5]]、[[Task 158.7]]、[[Task 158.9]]）列了 gen-imp-app 的規則行；另一個 session 正在改 158.x，所以不改，做到那些列時跳過 gen-imp-app。
- [[Task 162]]、[[Task 169]]、[[Task 173]] 的提及是歷史或已寫明由本 task 移走，不改。
- [[Task 14]]、[[Task 93]]、[[Task 132.9]] 連到 gen-imp-app 的 SKILL.md，搬移後會斷：連結改指 archived，各加一節日誌，字句不改。
- [CHANGES.md](../skill-groups/common/CHANGES.md) 2026-11-27 記一筆：跑 `gen_config.py`；已產生的 owner skill 照常可用；新的 app 改用 imp-app，仍要用 gen-imp-app 的 Forge 搬回並先照 [[Task 165.2]] 改。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 所有提到 gen-imp-app 的檔，包括 dashboard、chores、Forge 與 InvestForge 的 owner skill 用到的 script（例如 `check_owner_skill.py`）。
- ✅ [[Task 161]] 現在對 gen-imp-app 的 README 做到哪裡。
- ✅ [[Task 100.1]] 與 [[Task 148]] 移 skill 到 archived 時做了哪些事。

### 收集的資料

- common 之中：gen-rsdc-app 的 README pair（267 行）、AGENTS.md 的 skill 表、`dashboard/skills.md` 的一列、CHANGES.md 的歷史；chores 沒有提到它。
- Forge 之中：InvestForge 的 owner skill 不提 gen-imp-app，也不用 `check_owner_skill.py`；LineForge 的 AGENTS.md 由 `gen_config.py` 產生。
- [[Task 161.4]] 還沒開始，「背景」把 gen-imp-app 的 README 列成等它重記的檔。
- [[Task 158.2]]、[[Task 158.5]]、[[Task 158.7]]、[[Task 158.9]] 的盤點列了 gen-imp-app 的規則行；另一個 session 正在改 158.x。
- [[Task 148]] 的做法：搬目錄、跑 `gen_config.py`、改提到它的 README、archived 的 README 連到 task、Skills Dashboard 刪列、CHANGES.md 記一筆、執行紀錄不動，相對連結不改。

### 要問使用者的問題

- ✅ 和 [[Task 161]] 怎麼協調：先等它做完，還是請它把 gen-imp-app 的 README 拿出範圍。
- ✅ Skills Dashboard 上 gen-imp-app 的一列怎麼處理。
- ✅ [[Task 158]] 的盤點、斷掉的相對連結、`__pycache__`、其他提到它的 task、CHANGES.md 的內容、驗證與 commit。

### 使用者的回答

- 現在搬，[[Task 161.4]] 拿掉 gen-imp-app 的 README。
- 不碰 158.x，記在本 task 的結論。
- Skills Dashboard 刪掉它的一列。
- 相對連結照 [[Task 148]] 不改。
- 只改 gen-rsdc-app 的 README pair 與 [[Task 161.4]]；162、169、173 不改。
- `__pycache__` 刪掉，只用 `git mv` 搬。
- CHANGES.md 寫三件事：跑 `gen_config.py`、已產生的 owner skill 照常可用、新的 app 改用 imp-app。
- 照「5. 驗證」四條，再加 gen-rsdc-app 的 parity，一個 commit。

## 4. 要做的

- ✅ Step 1 - 收集資料，分兩輪問使用者 8 個問題。
- ✅ Step 2 - 搬 gen-imp-app，跑 `gen_config.py`，改 gen-rsdc-app 的 README pair、Skills Dashboard、archived 的 README、[[Task 161.4]] 與 CHANGES.md。
- ✅ Step 3 - 驗證並 commit。

## 5. 驗證

- ✅ `skill-groups/common/skills/` 沒有 gen-imp-app，`skill-groups/archived/skills/gen-imp-app/` 有。
- ✅ `gen_config.py` 之後 AGENTS.md 的 skill 表沒有 gen-imp-app。
- ✅ 在 common 裡找 `gen-imp-app`，只剩 CHANGES.md 的歷史與新的一則。
- ✅ `check_tasks.py` 通過。
- ✅ gen-rsdc-app 的 README pair，`check_parity.py` 0 失敗；`depends_on.py check` 的兩個 CHANGED（chinese 與 c4 的 SKILL.md）是別的 session 的改動，不是本 task 的。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-21

#### 當天摘要

- 開 task
  - 開 [[Task 162]] 時使用者問 gen-imp-app 還要不要；查了它的使用情形與提到它的地方，使用者決定移到 archived，另開本 task。
  - 問了 4 個問題：標題、與 [[Task 162]] 互列 Related 不相依、放表 2.4、⬜。

#### 當天成果

- 狀態：尚未開始——要改的地方已列出，還沒和 [[Task 161]] 協調。
- 還沒改任何 skill 的檔；commit 只在本機。

### 2026-11-27

#### 當天摘要

- 記下 Task 165 的影響
  - [[Task 165]] 收尾時，查了 gen-imp-app 的 Step 0：`config.yaml` 已經沒有 `wikiDir`，它在 Step 0 就停。
  - 分兩輪問了使用者 6 個問題：Related 加 [[Task 165]]、「背景」加一項，Status 補一句。
- 收集資料與問使用者
  - 找了 common、Forge 與 task 檔裡提到 gen-imp-app 的地方，讀了 [[Task 148]] 的做法，寫成「收集的資料」。
  - 分兩輪問了使用者 8 個問題，決定見「使用者的回答」。
- 搬移與驗證
  - `git mv` 搬到 archived，跑 `gen_config.py`，改 gen-rsdc-app 的 README pair、Skills Dashboard、archived 的 README、[[Task 161.4]] 與 CHANGES.md。
  - [[Task 14]]、[[Task 93]]、[[Task 132.9]] 的連結改指 archived，各加一節日誌。
  - 「5. 驗證」五條都通過。
- 改格式
  - Related 表裡 Task 5 @ InvestForge 的標題照原樣抄，加上 `<!-- keep-english: ok -->`（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——gen-imp-app 在 `skill-groups/archived/skills/`，AGENTS.md 的 skill 表、gen-rsdc-app 的 README pair 與 Skills Dashboard 不再有它；[[Task 161.4]] 不再重記它的 README；Forge 照 CHANGES.md 跑 `gen_config.py`
- commit 只在本機。
