# Task 181 - 用 script 找 skill 與 chore 的位置

**Status**：
- 完成——`locate.py` 以名稱找出 skill 的 `SKILL.md` 或 chore 的檔；AGENTS-tmp.md 拿掉 skill 表，Skills 與 Chores 兩節改成跑它；hook 的規則 6 不再看 `SKILL.md`；gen-skill 的 Step 7 改名，改成以它確認新 skill；試跑與 check-skill 找到的既有問題交給 [[Task 184]]。

**Goal**：
- agent 用一支 script，以名稱找出 skill 的目錄或 chore 的檔，不必讀 AGENTS.md 的 skill 表。
  - common 有正式的 script、rule doc、twin 與 test：skill 依 `skillGroups` 的順序找；chore 先找本 workspace 的 `chores/`，再找 `agencies` 裡不是私有、而且本 workspace 的 chore 摘要表有文字列的；同名時 skill 優先。
  - AGENTS-tmp.md 的 Skills 一節改成跑這支 script；要不要留 skill 表，在本 task 問使用者。
  - AGENTS-tmp.md 的 L17 改成準確的說法：hook 的 rule 6 只在幾種 commit 才查；從 [[Task 180]] 移來，因為 skill 表留不留決定 rule 6 查哪些 commit。

**Raised**：
- 2026-11-29，spike 261129.6 用 scratchpad 的原型找出 skill 與 chore 的位置，SkillsGestalt 與 InvestFeed 的 11 個名稱都對；使用者要開 task 做成正式的 script，並讓 AGENTS-tmp 改成跑它

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 176]] - hook 的規則 1 接受 agencies 的 chore，pull-forge 的 template 寫 step | 原型找別的 agency 的 chore，用的是它給 hook 規則 1 的條件：不是私有，摘要表有文字列。 |
| [[Task 158.5]] - run_skill_checks.py 一次跑完 README 的檢查，手動測試改成 test script | 它的 `run_skill_checks.py` 有 `skill_dir()`，只找 skill；新的 script 可以取代它。 |
| [[Task 180]] - 縮短 AGENTS：刪掉別處已說的行 | 它把 AGENTS-tmp.md L17 的修正移到本 task，因為本 task 決定 skill 表留不留、規則 6 查哪些 commit。 |
| [[Task 180]] - 縮短 AGENTS：刪掉別處已說的行 | L17 的修正從它移來。 |

## 1. 背景

- spike 261129.6 在 scratchpad 寫了原型 `find_item.py <root> <name>`，輸出 JSON：skill 的 group 與目錄，或 chore 的 agency 與檔；找不到時以 1 結束。
  - SkillsGestalt 與 InvestFeed 的 11 個名稱都給出對的路徑。
  - 第 1 次只看 `agencies` 有沒有那個檔，InvestFeed 的 `publish-gestalt` 被誤報成 chore；加上私有與摘要表的條件之後才對。
- AGENTS.md 的 Skills 一節有 34 行、約 2,200 字元，其中 skill 表由 `gen_config.py` 產生；它規定照表找 skill，不用檔案搜尋。

## 2. 結論

- 做到的：
  - `skill-groups/common/scripts/locate.py`、`locate.md` 與 twin、`test_locate.py` 的 15 個 case：skill 依 `skillGroups` 的順序找，chore 先找本 workspace 的 `chores/`，再找 `agencies` 裡不是私有、而且摘要表有文字列的；同名時 skill 優先；印一行或 `--json`。
  - AGENTS-tmp.md 的 Skills 一節拿掉 skill 表，改成跑 `locate.py`；Chores 一節也指向它；開頭的 L16 拿掉，L17 保留；`gen_agents_md.py` 不再產生 `{skillGroupRoots}`。
  - hook 的規則 6 改名為 AGENTS.md Is Not Stale，加減 `SKILL.md` 不再觸發它。
  - gen-skill 的 Step 7 改名為 Make sure an agent finds the new skill，以 `locate.py` 確認新 skill；imp-app 與 check-skill 的 criteria 不再提到 skill 表。
  - CHANGES.md 有一則。
- 沒做的：
  - 試跑與 check-skill 找到、在本 task 之前就有的問題，交給 [[Task 184]]，包括 imp-app 的 description 超過 1024 字元。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 現在哪些 script 與文件各自找 skill 或 chore：`run_skill_checks.py` 的 `skill_dir()`、hook 的規則 1、`check_chores.py` 的規則 4、`gen_agents_md.py`，以及 AGENTS-tmp.md 與 chore-rules.md 的文字。
- ✅ 原型在 Forge、沒有 `agencies` 的 workspace 與名稱撞在一起時的行為，還缺哪些 case。

### 收集的資料

- 找 skill 的有兩份一樣的 `skill_dir()`：`run_skill_checks.py` L89 與 `save_step.py` L120，都依 `skillGroups` 的順序找 `skills/<name>/SKILL.md`。
- 找別的 agency 的 chore 的有三處：hook 的規則 1 的 `agency_chore`、`check_chores.py` 的規則 4，與 `gen_agents_md.py` L224 只找 keepEnglishChore。
- AGENTS-tmp.md 的 Skills 一節要 agent 照 `{skillGroupRoots}` 的表找 skill，表由 `gen_config.py` 產生；L16 要加減 skill 後跑 `gen_config.py`，L17 說規則 6 擋下 AGENTS.md 不是最新的 commit。
- AGENTS-tmp.md 只說「root 有 `chores/<name>.md` 就是 chore」，沒提 Forge 經 `agencies` 做的 chore。
- 原型還缺的 case：同一個名稱在兩個 skill group、`skills/<name>/` 沒有 `SKILL.md`、沒有 `config.yaml`、名稱帶路徑。

### 要問使用者的問題

- ✅ script 放在哪裡、叫什麼名字，輸出 JSON 還是一行路徑。
- ✅ AGENTS-tmp.md 還要不要留 skill 表，`gen_config.py` 還要不要產生它。
- ✅ Chores 一節也改嗎；hook 的規則 6 怎麼辦；與 [[Task 180]] 怎麼協調；rule doc 怎麼寫。
- ✅ L17 要怎麼寫：寫出 rule 6 查的幾種 commit、只說有些 commit，或拿掉；不留 skill 表的話，L16 也拿掉，rule 6 也不再查加或刪 `SKILL.md`。

### 使用者的回答

- 分三輪問了 8 題，每一題都選了建議的做法：
  - script 是 `skill-groups/common/scripts/locate.py`，旁邊有 `locate.md`、twin 與 `test_locate.py`。
  - 預設印一行，例如 `skill common skill-groups/common/skills/chinese/SKILL.md`；`--json` 印原型那樣的 JSON。
  - AGENTS-tmp.md 拿掉 skill 表，Skills 與 Chores 兩節都改成跑 `locate.py`；`gen_config.py` 不再產生表；L16 拿掉。
  - L17 保留：改了 `config.shared.yaml`、`AGENTS.shared.md` 或 AGENTS-tmp.md 而沒重產時，規則 6 仍擋下。
  - hook 的規則 6 拿掉加減 `SKILL.md` 這個觸發。
  - [[Task 180]] 已完成，Related 列它，記下 L17 由本 task 改。
  - `locate.md` 用 STE，有 twin，每條規則有編號、原因、例外、對錯例子與訊息。

## 4. 要做的

- ✅ Step 1 - 收集「要收集的資料」，問完「要問使用者的問題」之後，再寫成清楚的 step。
- ✅ Step 2 - `locate.py`、`test_locate.py`、`locate.md` 與 twin：skill、本 workspace 的 chore、別的 agency 的 chore、私有、同名、找不到，與收集時找到的四個 case。
- ✅ Step 3 - AGENTS-tmp.md 的 Skills 與 Chores 兩節改成跑 `locate.py`，拿掉 skill 表與 L16，L17 保留；`gen_agents_md.py` 不再產生 `{skillGroupRoots}`；`gen_config.py` 重產 AGENTS.md。
- ✅ Step 3.1 - 提到 skill 表的三處：gen-skill 的 Step 7 改成跑 `locate.py` 確認新 skill，SKILL pair 與 README pair 跟著改；imp-app 的 SKILL pair L455 拿掉跑 `gen_config.py` 那半句；check-skill 的 `checking-criteria.md` pair L297 換一個仍成立的例子。
- ✅ Step 4 - hook 的規則 6 拿掉加減 `SKILL.md` 的觸發：`hooks.py`、`hooks.md` 與 twin、`test_hooks.py`。
- ✅ Step 5 - CHANGES.md 加一則。
- ✅ Step 6 - README 要求、還沒跑的檢查：gen-skill 寫一個用過即丟的 skill 試跑一次；對 gen-skill、imp-app 與 check-skill 各跑一次 `/check-skill`。

## 5. 驗證

- ✅ test 對 skill、本 workspace 的 chore、別的 agency 的 chore、私有 chore、同名與找不到各有對錯的例子，都通過：`test_locate.py` 15 個 case。
- ✅ 在 SkillsGestalt 與一個 Forge 跑一次，spike 261129.6 的 11 個名稱都給出相同的結果：SkillsGestalt 與 InvestFeed。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-29

#### 當天摘要

- 建立 task
  - 使用者要為 spike 261129.6 開 task；問了 5 題：標題、放表 2.5 的獨立 task、範圍是正式的 script 與 AGENTS-tmp、⬜、Related 列 [[Task 176]] 與 [[Task 158.5]]。
  - [[Task 180]] 把 AGENTS-tmp.md L17 的修正移到本 task。
- Step 1 收集資料與問使用者
  - 讀了找 skill 與 chore 的 script 與 AGENTS-tmp.md 的兩節；分三輪問了使用者 8 題，「要做的」寫成 Step 2 到 5。
- Step 2 與 3：script 與 AGENTS
  - `locate.py`、`locate.md` 與 twin、`test_locate.py` 15 個 case；SkillsGestalt 與 InvestFeed 的結果與 spike 相同。
  - AGENTS-tmp.md 拿掉 skill 表，Skills 與 Chores 兩節改成跑 `locate.py`；`gen_agents_md.py` 不再產生表。
- Step 3.1 與 4：連帶的檔與 hook
  - gen-skill 的 Step 7 改成跑 `locate.py`，README pair 的 DFD 拿掉 AGENTS 的節點；imp-app 與 check-skill 的 criteria 跟著改；問了使用者 3 題。
  - hook 的規則 6 不再看 `SKILL.md`，`test_hooks.py` 57 個 case 都通過。
  - commit 一度被 [[Task 182]] 還沒寫好 twin 的 reduce-md 擋下，等它的 twin 出現後才 commit。
- Step 5 CHANGES.md
  - CHANGES.md 加一則；三份 `AGENTS.shared.md` 都沒有提到 skill 表。

#### 當天成果

- 狀態：進行中——Step 1 到 5 完成；剩下 Step 6 的試跑與 check-skill。
- 這一天的 commit：`1746ba8a`、`0cf59052`、`3e1a2c20`、`92179fe7`、`8ae370fb`、`34948703`。

### 2026-11-30

#### 當天摘要

- Step 6 試跑與 check-skill
  - 一個 subagent 在 clone 裡用 gen-skill 寫出 zz-trial：Step 7 以 `locate.py` 印出 `skill common skill-groups/common/skills/zz-trial/SKILL.md`，所有檢查都 PASS；clone 已刪除。
  - 另一個 subagent 對 gen-skill、imp-app 與 check-skill 跑 check-skill，run 261129.1、261130.1 與 261130.2；Task 181 造成的有四項。
  - 使用者答了 7 題：四項都修，既有的問題另開 [[Task 184]]，review server 關掉，dashboard 一起 commit。
- 修 Task 181 造成的四項
  - gen-skill 的 Step 7 改名為 Make sure an agent finds the new skill；README pair 的 Overview 那一列補上 Reads 與 Writes，DFD 的 S7 到 SKILL.md 的箭頭改成黑色。
  - check-skill 的 criteria L297 的例子寫明那個 skill 放在 `skillGroups` 以外。
  - 三份 twin 經 chinese 的 run 261130.3、.4 與 .5，parity 與 `--verify` 0 failure。
- 開 [[Task 184]]
  - 收試跑的 6 處、check-skill 既有的 recommendation、checker defect，與 imp-app 的 description 超過 1024 字元；[[Task 162]] 已完成，所以最後一項不記在它那裡。

#### 當天成果

- 狀態：完成——`locate.py` 以名稱找出 skill 的 `SKILL.md` 或 chore 的檔；AGENTS-tmp.md 拿掉 skill 表，Skills 與 Chores 兩節改成跑它；hook 的規則 6 不再看 `SKILL.md`；gen-skill 的 Step 7 改名，改成以它確認新 skill；試跑與 check-skill 找到的既有問題交給 [[Task 184]]。
- commit 只在本機。
