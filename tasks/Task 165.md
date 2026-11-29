# Task 165 - wikiDir 拆成 reportDir 與 llmWikiDir，每個 workspace 都是 vault

**Status**：
- 完成——`wikiDir` 拆成 `reportDir` 與 `llmWikiDir`，每個 workspace 都是 vault，連結由 `obsidian_link.py` 算；common 只在 ste-custom 的範例與 check-skill 的舊 key 偵測留有 `wikiDir` 與 `vaultName`；各 Forge 照 CHANGES.md 做

**Goal**：
- 每個 workspace 都是一個 Obsidian vault：vault 是 workspace 的根目錄，vault 名稱是 workspace 的資料夾名稱，不必另設值（[[Task 165.1]]）。
- `wikiDir` 拆成兩個值，不再有 `wikiDir`：
  - `reportDir`：skill 的 MD report 都放在這裡，預設是 workspace 裡的 `report/`，進 git（[[Task 165.2]]）。
  - `llmWikiDir`：指到一個外部的 vault，由許多 Forge 的資料匯集而成，知識庫的 skill 寫在這裡（[[Task 165.3]]）。
- skill 給的 `obsidian://` 連結都打得開：InvestFeed 這種 `wikiDir` 在 vault 子目錄的情況不再出現。
- [CHANGES.md](../skill-groups/common/CHANGES.md) 記下每個 Forge 要改的 config 與要搬的檔，讓各 Forge 在 [follow-gestalt](../chores/follow-gestalt.md) 時照做。

**Raised**：
- 2026-11-24，InvestFeed 把 `wikiDir` 設成 workspace 底下的 `wiki/`，Obsidian 的 vault 仍是整個 workspace；imp-app 以 `wikiDir` 的最後一段當 vault 名稱，給出 `vault=wiki` 的連結，打不開。
  使用者要在 SkillsGestalt 建一個 task 處理。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 166]] - 每個 Forge 都有 install-forge、publish-forge、pull-forge 三個 chore | 它把 install-forge 的 template 放進 SkillsGestalt，install-forge 寫 `config.local.yaml`；本 task 改 `config-forge-tmp.yaml` 與 forge-setup.md 時，install-forge 寫的值要跟著改。 |
| [[Task 162]] - imp-app 拿掉 MD report，歷史合併進 History.md | 它拿掉 imp-app 的 MD report，以及只為它讀的 `wikiDir` 與 `vaultName`；它先完成的話，[[Task 165.2]] 就不必改 imp-app。兩邊改同一個 SKILL pair 時要協調。 |
| [[Task 163]] - 把 gen-imp-app 移到 archived | gen-imp-app 也用 `wikiDir` 與 `vaultName`；它移到 archived，所以本 task 不改它。 |
| [[Task 164]] - 用 setup_forge.py 建立 Forge | 它讓 Forge 的根目錄成為 Obsidian vault；[[Task 165.1]] 要讓 `setup_forge.py` 與 forge-setup.md 照新的設定寫。 |
| [[Task 157]] - skill 的 README 開頭加上概述 | 它改 gen-skill 與 check-skill 的 SKILL pair 與 `scan_skill.py`；兩邊改同一批檔時錯開。 |
| [[Task 156]] - check-skill 比對 MUST FOLLOW 與 Workflow 開頭跟 step 的動作 | 它改 check-skill；兩邊改同一個 SKILL pair 時錯開。 |
| [[Task 140]] - 修正 check-skill run 261118.4 找到的 3 個 checker 缺陷 | 它改 check-skill；兩邊改同一個 SKILL pair 時錯開。 |
| [[Task 139]] - check-skill 找出跨 skill 的 term 撞名 | 它改 check-skill 與 SKILL-tmp 的共用 term；兩邊改同一批檔時錯開。 |
| [[Task 161.4]] - gen-rsdc-app 與 gen-rsdc-skill 寫出 STE 的 RSDC | 它改 gen-rsdc-skill 的 SKILL pair；兩邊改同一個 SKILL pair 時錯開。 |

## 1. 背景

- 用到 `vaultName` 的 skill，都把它定義成「`wikiDir` 路徑的最後一段」，連結寫成 `obsidian://open?vault={vaultName}&file=<從 wikiDir 起算的路徑>`。
  - 這只在 `wikiDir` 就是 vault 根目錄時成立。
  - InvestForge 與 SkillsGestalt 的 `wikiDir` 是 iCloud 上的 InvLlmWiki 與 SkillsLlmWiki，都是 vault 的根目錄，所以連結打得開。
  - InvestFeed 的 `wikiDir` 是 `<workspace>/wiki`，vault 是 workspace 根目錄（`.obsidian/` 在那裡），所以連結應該是 `vault=InvestFeed&file=wiki/imp-app/…`，現在卻是 `vault=wiki&file=imp-app/…`。
- `wikiDir` 現在身兼兩種用途，見表 2：放 skill 的 MD report，以及放知識庫（筆記、topic、問答）。
- [task-rules.md](../skill-groups/common/rules/task-rules.md) 已經有兩個相關的規則：
  - 「一個檔的 vault，是它上面最近的、含有 `.obsidian` 目錄的目錄」。
  - `vaultDir` 在 `config.yaml` 中給 task 與 chore 的 vault，沒設時是 workspace 根目錄 `.`。
    它和 `wikiDir` 的 vault 不一定相同：SkillsGestalt 的 task 在 repo 根目錄的 vault，`wikiDir` 卻是 iCloud 上的 SkillsLlmWiki，所以 skill 的連結不能直接沿用 `vaultDir`。

**表 1：用到 `vaultName` 的檔**

| 檔 | 次數 |
| --- | --- |
| `skills/imp-app/SKILL.md` | 4 |
| `skills/imp-home/SKILL.md` | 4 |
| `skills/check-skill/SKILL.md` | 4 |
| `skills/gen-rsdc-skill/SKILL.md` | 4 |
| `skills/gen-imp-app/SKILL.md` | 4 |
| `skills/ask-note/SKILL.md` | 3 |
| `skills/write-topic/SKILL.md` | 3 |
| `skills/gen-skill/SKILL.md` | 1 |
| `templates/SKILL-tmp.md`、`templates/SKILL-tmp-tw.md` | 各 4 |

- 每個 `SKILL.md` 都有 `-tw` twin，次數不另列。

**表 2：`wikiDir` 的用途，與拆開後的去處**

| 用途 | skill 與檔 | 拆開後 |
| --- | --- | --- |
| 寫 MD report | imp-app、imp-home、gen-rsdc-skill、gen-skill（給新 skill 的 report 路徑）、SKILL-tmp、report-md-rules.md | `reportDir` |
| Skills Dashboard | check-skill 的 `dashboard/skills.md`、`update_dashboard.py` | workspace 自己的 `dashboard/` |
| 知識庫：筆記、topic、問答 | write-note、write-note-new-files、write-topic、ask-note、check-wiki-doc | `llmWikiDir` |
| 其他 | check-md-deps、`depends_on.py`、`setup_forge.py`、`scan_skill.py`、`build_dependency_graph.py`、imp-app 的 `resolve_session.py`、`config-forge-tmp.yaml`、forge-setup.md、chore install-gestalt 與 build-forge | 由各 sub task 逐一決定 |

## 2. 結論

- 三個 sub task 都完成：
  - [[Task 165.1]]：每個 workspace 的根目錄都是 vault，`obsidian://` 連結只由 [obsidian_link.py](../skill-groups/common/scripts/obsidian_link.py) 算。
  - [[Task 165.2]]：MD report 寫進 workspace 的 `reportDir`（預設 `report/`，進 git），Skills Dashboard 在 workspace 的 `dashboard/skills.md`，`wikiDir` 改名為 `llmWikiDir`。
  - [[Task 165.3]]：知識庫的 skill 寫進共用的 `llmWikiDir`（這台電腦是 iCloud 的 `LlmWiki`），沒設就拒跑，每一節寫 `Forge: <名稱>`，圖檔名加 Forge 名稱。
- common 裡刻意留下的 `wikiDir` 與 `vaultName`，只有兩處：
  - [ste-custom.md](../skill-groups/common/skills/asd-ste/references/ste-custom.md) pair 的 placeholder 例子 `{wikiDir}`：77 份檔記錄它，改了就要全部重記，所以保留。
  - check-skill 的 check 3（SKILL pair、[checking-criteria.md](../skill-groups/common/skills/check-skill/references/checking-criteria.md) pair）與 `scan_skill.py`：仍記錄 `{wikiDir}` 與 `{vaultName}`，用來抓 Forge 的 skill 還沒改掉的舊 key。
- gen-imp-app 也用 `wikiDir` 與 `vaultName`，本 task 不改它；[[Task 163]] 已把它移到 archived，它不在 common 了。
- 每個 Forge 要做的事寫在 [CHANGES.md](../skill-groups/common/CHANGES.md) 2026-11-27 的兩筆 entry，各 Forge 在 [follow-gestalt](../chores/follow-gestalt.md) 時照做。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 用到 `vaultName` 的檔，見表 1。
- ✅ `wikiDir` 的用途與拆開後的去處，見表 2。
- ✅ 各 Forge 的 `wikiDir` 現在設在哪裡，各有多少舊的 MD report 要搬：不在本 task 收集，各 Forge 照 CHANGES.md 自己搬。

### 收集的資料

- 表 1 與表 2。

### 要問使用者的問題

- ✅ 是否改成三個值的做法：`reportDir`、每個 workspace 都是 vault、`llmWikiDir`。
- ✅ `reportDir` 的預設與 git。
- ✅ Skills Dashboard 放哪裡。
- ✅ Forge 沒有設 `llmWikiDir` 時怎麼做。
- ✅ 怎麼拆 sub task。
- ✅ 多個 Forge 寫進同一個 `llmWikiDir` 時，檔名衝突怎麼辦：[[Task 165.3]] 決定共用，加兩條規則。

### 使用者的回答

- 不採用「從 `wikiDir` 往上找 `.obsidian`」或「沿用 `vaultDir`」，改成三點：
  1. `wikiDir` 改為 `reportDir`：skill 的 MD report 都放在這裡，預設名稱是 `report`。
  2. 每個 workspace 都有 `.obsidian`，所以每個 workspace 都是一個 vault。
  3. 新增 `llmWikiDir`，指到一個外部的 vault，資料由許多 Forge 匯集而成。
- `reportDir` 預設是 workspace 裡的 `report/`，進 git。
- Skills Dashboard（check-skill 的 `dashboard/skills.md`）放在 workspace 自己的 `dashboard/`。
- Forge 沒有設 `llmWikiDir` 時，知識庫的 skill 拒跑，並說明要先設。
- 檔名衝突現在不定，記成問題。
- 分成三個 sub task：vault 就是 workspace、`reportDir`、`llmWikiDir`。
- 標題改成「wikiDir 拆成 reportDir 與 llmWikiDir，每個 workspace 都是 vault」。

## 4. 要做的

- ✅ Step 1 - 照 sub task 的順序做：先 [[Task 165.1]]，再 [[Task 165.2]] 與 [[Task 165.3]]。
- ✅ Step 2 - 三個 sub task 都完成後，確認 common 裡沒有 `wikiDir` 與 `vaultName`，CHANGES.md 有每個 Forge 要做的事。

sub task：

- [[Task 165.1]] ✅ 每個 workspace 都是 vault，skill 的 Obsidian 連結以 workspace 為 vault
- [[Task 165.2]] ✅ 加 reportDir，MD report 與 Skills Dashboard 放進 workspace
- [[Task 165.3]] ✅ 加 llmWikiDir，知識庫的 skill 寫進外部的匯集 vault

## 5. 驗證

- ➡️ 在 InvestFeed 跑一次會給連結的 skill：連結在 Obsidian 打得開。
  - 交給 InvestFeed 的 follow-gestalt：它要先照 CHANGES.md 改 config；[[Task 165.1]] 已在四個 workspace 試過 `obsidian_link.py`，連結都打得開。
- ➡️ 在 SkillsGestalt 與 InvestForge 各跑一次：MD report 寫進 `report/`，連結打得開。
  - SkillsGestalt 的舊 report 已搬進 `report/imp-app/`（[[Task 165.2]]）；InvestForge 交給它的 follow-gestalt。
- ✅ common 的 skill、template、規則與 script 都沒有 `wikiDir` 與 `vaultName`：2026-11-27 掃過，只剩結論列的兩處；[[Task 163]] 移走 gen-imp-app 之後又掃一次，結果相同。
- ✅ 每個改過的 skill，跑它的 README 指定的檢查，都通過；每個 twin 的 parity 都 0 失敗：見 [[Task 165.2]] 與 [[Task 165.3]] 的驗證。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-24

#### 當天摘要

- 建立 task
  - 由 InvestFeed 的 session 建立：InvestFeed 的 `wikiDir` 是 `<workspace>/wiki`，vault 是 workspace 根目錄，imp-app 給出 `vault=wiki` 的連結。
  - 在 SkillsGestalt 數了用到 `vaultName` 的檔（表 1）。
- 改寫成三點
  - 指出 `vaultDir` 是 task 與 chore 的 vault，不能直接給 skill 的連結用。
  - 使用者提出三點：`wikiDir` 改為 `reportDir`、每個 workspace 都是 vault、新增外部匯集的 `llmWikiDir`。
  - 查了 `wikiDir` 的用途，整理成表 2。
  - 分兩輪問了使用者 6 個問題；標題、Goal 與「要做的」照回答改寫，開出三個 sub task。

#### 當天成果

- 狀態：進行中——方向已定，分成 [[Task 165.1]]、[[Task 165.2]]、[[Task 165.3]]，還沒開始做
- 還沒改任何 skill 的檔；commit 只在本機。

### 2026-11-27

#### 當天摘要

- 做完三個 sub task
  - [[Task 165.1]]、[[Task 165.2]]、[[Task 165.3]] 都完成，各自 commit。
- 收尾（Step 2）
  - 掃了 common：`wikiDir` 與 `vaultName` 只剩 gen-imp-app、ste-custom 的範例與 check-skill 的舊 key 偵測，寫進「結論」。
  - 確認 CHANGES.md 2026-11-27 的兩筆 entry 寫了每個 Forge 要做的事。
  - 分兩輪問了使用者 7 個問題：三處都保留；在 InvestFeed 與 InvestForge 實際跑交給各 Forge 的 follow-gestalt。
  - 更新 [[Task 163]]：Related 加本 task，「背景」寫明 gen-imp-app 現在在 Step 0 就停。
  - [[Task 163]] 移走 gen-imp-app 之後，Status、「結論」與「驗證」改成只剩兩處。

#### 當天成果

- 狀態：完成——`wikiDir` 拆成 `reportDir` 與 `llmWikiDir`，每個 workspace 都是 vault，連結由 `obsidian_link.py` 算；common 只在 ste-custom 的範例與 check-skill 的舊 key 偵測留有 `wikiDir` 與 `vaultName`；各 Forge 照 CHANGES.md 做
- 「結論」、「規劃」、「要做的」與「驗證」照收尾的結果更新。
- commit 只在本機。
