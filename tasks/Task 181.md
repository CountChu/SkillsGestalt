# Task 181 - 用 script 找 skill 與 chore 的位置

**Status**：
- 進行中——Step 1、2 完成：使用者答了 8 題，`locate.py` 與它的 rule doc、twin、test 已寫好，AGENTS-tmp.md、gen-skill、imp-app 與 check-skill 的 criteria 都改成用它，hook 的規則 6 不再看 `SKILL.md`，CHANGES.md 有一則；剩下 Step 6 的試跑與 `/check-skill`。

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

—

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
- ⬜ Step 6 - README 要求、還沒跑的檢查：gen-skill 寫一個用過即丟的 skill 試跑一次；對 gen-skill、imp-app 與 check-skill 各跑一次 `/check-skill`。

## 5. 驗證

- test 對 skill、本 workspace 的 chore、別的 agency 的 chore、私有 chore、同名與找不到各有對錯的例子，都通過。
- 在 SkillsGestalt 與一個 Forge 跑一次，spike 261129.6 的 11 個名稱都給出相同的結果。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-29

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 建立 task

- 使用者要為 spike 261129.6 開 task；問了 5 題：標題、放表 2.5 的獨立 task、範圍是正式的 script 與 AGENTS-tmp、⬜、Related 列 [[Task 176]] 與 [[Task 158.5]]。

#### 從 Task 180 移來 L17

- [[Task 180]] 把 L17 的修正移到本 task：L17 說 rule 6 擋下 `AGENTS.md` 已經 stale 的 commit，但 rule 6 只在 commit 加了或刪了 `SKILL.md`，或改了 `config.shared.yaml`、`AGENTS.shared.md` 或 `AGENTS-tmp.md` 時才查；本 task 若不留 skill 表，這幾種 commit 也會變。

#### Step 1 收集資料與問使用者

- 讀了找 skill 與 chore 的 script 與 AGENTS-tmp.md 的 Skills 與 Chores 兩節，寫成「收集的資料」。
- [[Task 180]] 已把 L17 的問題寫進本 task；分三輪問了使用者 8 題，決定寫在「使用者的回答」；「要做的」寫成 Step 2 到 5。

#### Step 2 locate.py

- `skill-groups/common/scripts/locate.py`：7 條規則，名稱、`config.yaml`、skill、本 workspace 的 chore、別的 agency 的 chore、skill 優先、找不到；印一行或 `--json`，結束碼 0、1、2。
- `test_locate.py` 有 15 個 case，包括收集時找到的四個：兩個 skill group 同名、沒有 `SKILL.md` 的目錄、沒有 `config.yaml`、名稱帶路徑；15 個都通過。
- 在 SkillsGestalt 與 InvestFeed 跑 spike 261129.6 的名稱，結果相同。
- `locate.md` 的 STE 是 PASS；twin 經 chinese 的 run 261129.105，FULL，parity 0 failure。

#### Step 3 AGENTS-tmp.md 改成跑 locate.py

- Skills 一節拿掉 skill 表，改成跑 `locate.py <name>`，三種結果各一句；Chores 一節加兩句，說 `locate.py` 也找別的 agency 的 chore；開頭的 L16 拿掉，L17 保留。
- `gen_agents_md.py` 拿掉 `{skillGroupRoots}` 與 `skill_names()`；`gen_config.py` 重產 AGENTS.md，少了 5 行。
- AGENTS-tmp.md 的 STE 是 PASS，WARN 從 9 個降到 8 個。
- 找到另外三處提到 skill 表：gen-skill 的 Step 7、imp-app 的 L455 與 check-skill 的 criteria L297；問了使用者 3 題，寫成 Step 3.1。

#### Step 3.1 提到 skill 表的三處

- gen-skill：Step 7 改成以新 skill 的名稱跑 `locate.py`，它沒給出新的 `SKILL.md` 就停下；**Config generator** 這個 term 換成 **Locator**，**Workspace instructions** 拿掉，description 的最後一句跟著改；README pair 的 Overview、Dataflow、Step Purposes、Files Each Step Uses、相依樹、檢查與檔頭引用區跟著改，DFD 拿掉 AGENTS 的兩個節點與兩個箭頭，藍色箭頭重新編號。
- imp-app 的 L455 拿掉跑 `gen_config.py` 那半句；L452 留著，因為改了 `config.shared.yaml` 之後仍要重產 `config.yaml`。
- check-skill 的 `checking-criteria.md` L297 換成 `AGENTS.md` 只用 `locate.py` 找 skill 的例子。
- 五份 twin 經 chinese 的 run 261129.106、.107、.110 與 .111，都是 INCREMENTAL，parity 與 `--verify` 0 failure。
- `run_skill_checks.py` 的 FAIL 都是 reduce-md 還沒進 repository 的兩份 twin，是 [[Task 182]] 的工作；gen-skill 的試跑與 `/check-skill` 還沒做。

#### Step 4 hook 的規則 6

- `hooks.py` 的規則 6 只在 `config.shared.yaml`、`AGENTS.shared.md` 或 AGENTS-tmp.md 改動時跑 `gen_config.py --check`；加減 `SKILL.md` 不再觸發它。
- hooks.md 與 twin 的規則 6 改名為 AGENTS.md Is Not Stale，例子改成 AGENTS-tmp.md；STE 是 PASS，twin 經 chinese 的 run 261129.113。
- `test_hooks.py`：錯的例子改成改了 AGENTS-tmp.md 而沒重產，另加一個「只加 skill 不觸發」的 case，57 個都通過。

#### Step 5 CHANGES.md

- CHANGES.md 加一則：Forge 跑 `gen_config.py`，加減自己的 skill 不必再重產 AGENTS.md；InvestFeed、InvestForge 與本 workspace 的 `AGENTS.shared.md` 都沒有提到 skill 表。
- gen-skill 的試跑與三個 skill 的 `/check-skill` 還沒做，寫成 Step 6。
