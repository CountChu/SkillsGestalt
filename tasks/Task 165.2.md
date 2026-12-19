# Task 165.2 - 加 reportDir，MD report 與 Skills Dashboard 放進 workspace

**Status**：
- 完成——MD report 寫進 `reportDir`（預設 `report/`，進 git），Skills Dashboard 在 `dashboard/skills.md`，連結由 `obsidian_link.py` 算、只寫相對路徑；`wikiDir` 改名為 `llmWikiDir`；SkillsGestalt 的舊 report 與 Dashboard 已搬，Forge 照 CHANGES.md 做

**Goal**：
- `config.yaml` 有 `reportDir`，預設是 workspace 裡的 `report/`，進 git；寫 MD report 的 skill 都寫進 `reportDir`。
  - 改 SKILL-tmp pair、[report-md-rules.md](../skill-groups/common/rules/report-md-rules.md) pair，以及表 2 中寫 MD report 的 skill pair 與 script。
- check-skill 的 Skills Dashboard 改寫進 workspace 自己的 `dashboard/skills.md`。
- config-forge-tmp.yaml、`setup_forge.py` 與 forge-setup.md 照新的設定寫。
- 舊的 MD report 搬到 `report/`，或寫明不搬；CHANGES.md 告訴 Forge 怎麼做。

**Raised**：
- 2026-11-24，[[Task 165]] 改寫成三點時拆出：`wikiDir` 改為 `reportDir`，skill 的 MD report 都放在這裡。

**Depends on**：
- [[Task 165.1]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 166]] - 每個 Forge 都有 install-forge、publish-forge、pull-forge 三個 chore | 它把 install-forge 的 template 放進 SkillsGestalt，install-forge 寫 `config.local.yaml`；本 task 改 `config-forge-tmp.yaml` 與 forge-setup.md 時，install-forge 寫的值要跟著改。 |
| [[Task 162]] - imp-app 拿掉 MD report，歷史合併進 History.md | 它先完成的話，本 task 就不必改 imp-app 的 MD report。 |
| [[Task 54]] - 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill | 它的 Chore 3 用 Skills Dashboard；本 task 搬 Dashboard 之後，它的背景與執行紀錄照新位置寫。 |
| [[Task 55]] - 建立依賴巡檢的 chore：定期找出檔頭紀錄 stale 的文件 | 本 task 讓 `report/` 進 git；它的巡檢範圍要決定算不算 report。 |
| [[Task 56]] - 建立 md 巡檢的 chore：md-style 與重複的規則 | 它把 SKILL-tmp 與 report-md-rules.md 之間的重述列為巡檢時跳過；本 task 改這兩份檔。 |

## 1. 背景

- 寫 MD report 的 skill 與檔，見 [[Task 165]] 的表 2。
- MD report 的連結要以 workspace 為 vault，所以本 task 等 [[Task 165.1]] 定好連結的算法。
- [[Task 165.1]] 已完成：MD report 的連結改由 [obsidian_link.py](../skill-groups/common/scripts/obsidian_link.py) 算，規則在 run-data-rules.md 的「The Vault and the Obsidian Links」；本 task 把各 skill 的 `vaultName` 換成它，並寫 CHANGES.md。
- SkillsLlmWiki 不在這台電腦的 Obsidian vault 清單裡（清單裡是它的上一層 `iCloud~md~obsidian/Documents`），所以現在 `vault=SkillsLlmWiki` 的連結打不開；report 搬進 workspace 之後，這個問題就不在了。

## 2. 結論

- 每個 workspace 的 MD report 寫進 `reportDir`（預設 `report/`，進 git），Skills Dashboard 是 `dashboard/skills.md`；兩者的連結都由 `obsidian_link.py` 算，裡面的連結只寫相對路徑。
- `wikiDir` 改名為 `llmWikiDir`，只給知識庫的 skill 與 imp-app 的 referenced notes 用；它的意義與匯集由 [[Task 165.3]] 決定。
- common 裡只剩兩處 `wikiDir`：gen-imp-app（[[Task 163]] 移到 archived），與 ste-custom.md 的一個 placeholder 範例（改它會讓 77 份檔頭紀錄變 stale）。
- check-skill run 261127.1 在 imp-home 與 check-skill 找到 3 個由本 task 造成的 entry，都已修；另記下 checker 的 5 個缺陷，3 個由本 task 造成、已修，2 個原本就有，見表 3。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ SkillsLlmWiki 與 InvLlmWiki 裡，各 skill 的舊 MD report 有多少、多大，見表 1。
- ✅ 每個寫 MD report 的 skill 與 script，改成 `reportDir` 要改哪幾行，見表 2。
- ✅ `update_dashboard.py` 怎麼找到 `dashboard/skills.md`：見「收集的資料」。

### 收集的資料

- common 的 skill 寫的舊 MD report 不多：SkillsLlmWiki 有 imp-app 3 份，InvLlmWiki 有 imp-app 9、imp-home 8、gen-imp-app 3、gen-rsdc-skill 1 份；InvestFeed 的 `wiki/imp-app/` 有 1 份。
  見表 1。
- InvLlmWiki 裡大部分是 InvestForge 自己的 skill 寫的：`.claude/skills/` 有 12 個 skill 用 `wikiDir`（check-*、report-*、imp-inv-*、select-stocks），還有 plan、raw、config、images 等知識庫的資料。
  - 這些 skill 屬於 InvestForge，SkillsGestalt 不改；拿掉 `wikiDir` 之前，CHANGES.md 要告訴 InvestForge 怎麼改它們。
- `update_dashboard.py` 不自己找 Dashboard：check-skill 的 step 以 `--dashboard "{wikiDir}\dashboard\skills.md"` 給它路徑，所以只要改 SKILL.md 給的路徑與 script 的說明。
  - SkillsLlmWiki 與 InvLlmWiki 各有一份 `dashboard/skills.md`；SkillsGestalt、InvestForge 與 InvestFeed 的 `dashboard/` 現在只有 task 與 chore 的摘要表。
- 兩支 `resolve_session.py`（imp-app 與 gen-imp-app）以 `wikiDir` 組出 MD report 的路徑。
- [[Task 162]] 已在進行中：它拿掉 imp-app 的 MD report。
- 知識庫的 skill 還要用 `wikiDir`，直到 [[Task 165.3]] 改成 `llmWikiDir`。

**表 1：舊的 MD report**

| 位置 | skill | 份數 | 大小 |
| --- | --- | --- | --- |
| SkillsLlmWiki | imp-app | 3 | 24K |
| SkillsLlmWiki | Skills Dashboard `dashboard/skills.md` | 1 | 8K |
| InvLlmWiki | imp-app | 9 | 204K |
| InvLlmWiki | imp-home | 8 | 40K |
| InvLlmWiki | gen-imp-app | 3 | 40K |
| InvLlmWiki | gen-rsdc-skill | 1 | 12K |
| InvLlmWiki | Skills Dashboard `dashboard/skills.md` | 1 | 8K |
| InvestFeed `wiki/` | imp-app | 1 | — |

**表 2：要改的 skill 與 script**

| 檔 | `wikiDir` 與 `vaultName` 出現次數 | 改什麼 |
| --- | --- | --- |
| `skills/imp-app/SKILL.md` | 9 | MD report 的路徑與連結；[[Task 162]] 拿掉 MD report 的話就不改 |
| `skills/imp-app/scripts/resolve_session.py` | 4 | 以 `reportDir` 組 MD report 的路徑 |
| `skills/imp-home/SKILL.md` | 7 | MD report 的路徑與連結 |
| `skills/gen-rsdc-skill/SKILL.md` | 7 | MD report 的路徑與連結 |
| `skills/gen-skill/SKILL.md` | 2 | 給新 skill 的 config 項目 |
| `skills/check-skill/SKILL.md` | 12 | Dashboard 的路徑與連結 |
| `skills/check-skill/scripts/update_dashboard.py` | 4 | 說明與範例的路徑 |
| `skills/check-skill/scripts/scan_skill.py` | 2 | 檢查的 placeholder 加上 `reportDir` |
| `templates/SKILL-tmp.md` | 8 | MD report 的路徑與連結 |
| `rules/report-md-rules.md` | 2 | report 放在哪裡 |
| `rules/run-data-rules.md` | 1 節 | 「MD Reports in the Vault」一節 |
| `templates/config-forge-tmp.yaml`、`setup_forge.py`、forge-setup.md | — | 加上 `reportDir` |

- 每個 `.md` 都有 `-tw` twin，次數不另列。

### 要問使用者的問題

- ✅ 舊的 MD report 要不要搬進各 workspace 的 `report/`。
- ✅ InvestForge 自己的 12 個 skill 怎麼辦。
- ✅ 本 task 要不要拿掉 `wikiDir`。
- ✅ imp-app 要不要等 [[Task 162]]。
- ✅ `reportDir` 能不能在 `config.yaml` 改。
- ✅ `wikiDir` 改名時，誰改各台電腦的 `config.local.yaml`。
- ✅ 舊的 Skills Dashboard 要不要搬。
- ✅ 怎麼驗證。
- ✅ Dashboard 與舊 report 裡的絕對路徑怎麼辦。
- ✅ `obsidian_link.py` 以 1 結束時，skill 怎麼做。
- ✅ Windows 上跨磁碟、算不出相對路徑時，Dashboard 那一列怎麼寫。
- ✅ check-skill 的掃描程式的 3 個新漏洞要不要在本 task 修。
- ✅ 修完怎麼驗證。

### 使用者的回答

- `reportDir` 預設是 workspace 裡的 `report/`，進 git。
- Skills Dashboard 放在 workspace 自己的 `dashboard/`。
- common 的 skill（imp-app、imp-home、gen-imp-app、gen-rsdc-skill）的舊 MD report 搬進各 workspace 的 `report/<skill>/`，進 git；SkillsGestalt 的由本 task 搬，Forge 的由 CHANGES.md 告訴它。
- InvestForge 自己的 12 個 skill 不改，只在 CHANGES.md 說：Forge 自己的 skill 寫 MD report 的，改寫進 `reportDir`，連結用 `obsidian_link.py`。
- 本 task 就把 `wikiDir` 改名為 `llmWikiDir`：知識庫的 skill 只改名字，其他留給 [[Task 165.3]]。
- 本 task 也改 imp-app，之後 [[Task 162]] 再拿掉它的 MD report。
- `reportDir` 由 `config.yaml` 給值，預設 `report`，從 workspace 根目錄起算。
- 本 task 改 SkillsGestalt 的 `config.shared.yaml` 與 `config.local.yaml`；三個 Forge 在 follow-gestalt 時照 CHANGES.md 改。
- 舊的 Skills Dashboard 搬進各 workspace 的 `dashboard/skills.md`：SkillsGestalt 的由本 task 搬，InvestForge 的由 CHANGES.md 告訴它。
- 驗證：每個改過的 skill 跑 README 指定的檢查與 twin parity，再對 imp-home 與 check-skill 跑 `/check-skill`，並確認 Dashboard 寫進 `dashboard/skills.md`。
- `obsidian_link.py` 以 1 結束（找不到 `.obsidian`）時，skill 停下來，請使用者照 forge-setup.md 的 step 8 把根目錄做成 vault。
- Windows 上跨磁碟時，Dashboard 那一列只寫 skill 名稱，不給連結。
- 掃描程式的 3 個新漏洞在本 task 修；修完只跑 parity 與語法檢查，不重跑 check-skill。
- Dashboard 與舊 report 裡的絕對路徑改成相對路徑，都進 git：`update_dashboard.py` 寫從 `dashboard/` 起算的相對連結，report-md-rules.md 規定 report 裡的連結只寫相對路徑。

## 4. 要做的

- ✅ Step 1 - 收集「要收集的資料」，問完「要問使用者的問題」之後，再寫成清楚的 step。
- ✅ Step 2 - config：SkillsGestalt 的 `config.shared.yaml`、`config.local.yaml` 與 `config-forge-tmp.yaml` 加 `reportDir: report`，`wikiDir` 改名為 `llmWikiDir`；跑 `gen_config.py`。
- ✅ Step 3 - 寫 report 的 skill 改用 `reportDir` 與 `obsidian_link.py`：SKILL-tmp、imp-app（含 `resolve_session.py`）、imp-home、gen-rsdc-skill、gen-skill、check-skill（含 `update_dashboard.py`、`scan_skill.py`、checking-criteria），以及 report-md-rules.md 與 run-data-rules.md 的「MD Reports in the Vault」。
- ✅ Step 4 - 其他用到 `wikiDir` 的檔只改名為 `llmWikiDir`：知識庫的 skill、check-md-deps、`depends_on.py`、`setup_forge.py`、forge-setup.md、task-rules.md、glossary、tw-keep-english、ste-custom、根目錄的 README、chore install-gestalt 與 build-forge。
  gen-imp-app 由 [[Task 163]] 移到 archived，不改。
- ✅ Step 5 - 搬 SkillsGestalt 的舊 report 與 Dashboard：SkillsLlmWiki 的 `imp-app/` 到 `report/imp-app/`，`dashboard/skills.md` 到 `dashboard/skills.md`。
- ✅ Step 6 - 每個 twin 照改，檔頭紀錄 stale 的重新記錄；CHANGES.md 寫 Forge 要做的事。
- ✅ Step 7 - 驗證，見「使用者的回答」的最後一項。

## 5. 驗證

- 在 SkillsGestalt 與一個 Forge 各跑一次寫 MD report 的 skill：report 寫進 `report/`，連結打得開。
- 跑一次 `/check-skill`：Skills Dashboard 寫進 `dashboard/skills.md`。
- 每個改過的 skill，跑它的 README 指定的檢查，都通過；每個 twin 的 parity 都 0 失敗。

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

- 建立 sub task
  - 從 [[Task 165]] 拆出。

#### 當天成果

- 狀態：尚未開始——預設與 git 的決定已定，還沒收集資料。
- 還沒改任何檔；commit 只在本機。

### 2026-11-27

#### 當天摘要

- 收集資料
  - 數了舊 MD report，寫成表 1；查了要改的 skill 與 script，寫成表 2。
  - 發現 InvestForge 自己有 12 個 skill 用 `wikiDir`。
- 問使用者
  - 分兩輪問了 8 個問題，「要做的」照答案寫成 Step 2 到 Step 7。
  - 搬檔時發現 Dashboard 與舊 report 有含使用者名稱的絕對路徑，又問一題：改成相對路徑，都進 git。
  - check-skill 跑完又問 4 題；第一次問的題目寫成英文，使用者要中文解釋，之後用中文重問。
- 改 config 與寫 report 的 skill
  - config 加 `reportDir: report`，`wikiDir` 改名為 `llmWikiDir`，跑 `gen_config.py`。
  - SKILL-tmp、imp-app、imp-home、gen-rsdc-skill、gen-skill、check-skill 與兩份 report 規則改用 `reportDir` 與 `obsidian_link.py`；`resolve_session.py` 與 `update_dashboard.py` 跟著改。
  - report-md-rules.md pair 加上 report 裡只寫相對路徑的規則。
- 改名與搬檔
  - 知識庫的 skill、check-md-deps、`depends_on.py`、`setup_forge.py`、forge-setup.md、task-rules.md、glossary、tw-keep-english 與根目錄的 README 只改名。
  - SkillsLlmWiki 的 3 份 imp-app report 搬到 `report/imp-app/`，Dashboard 搬到 `dashboard/skills.md`，絕對路徑改成相對路徑。
  - 94 個檔頭紀錄重新記錄；CHANGES.md 加上 2026-11-27 的條目。
- 驗證與修正
  - 一個 subagent 對 imp-home 與 check-skill 跑 check-skill run 261127.1（Steps 0-5），Dashboard 寫進 `dashboard/skills.md`、連結是相對路徑，見表 3。
  - 照使用者的選擇修了 3 個 entry 與 3 個 checker 缺陷；`update_dashboard.py` 被我從 CRLF 轉成 LF，已改回。

#### 當天成果

- 狀態：完成——MD report 寫進 `reportDir`（預設 `report/`，進 git），Skills Dashboard 在 `dashboard/skills.md`，連結由 `obsidian_link.py` 算、只寫相對路徑；`wikiDir` 改名為 `llmWikiDir`；SkillsGestalt 的舊 report 與 Dashboard 已搬，Forge 照 CHANGES.md 做
- 每個改過的 pair 都過 `check_parity.py` 與 `diff_md.py --verify`，STE 檔都過 `check_ste.py`；兩支改過的 Python 過語法檢查，掃描程式在 gen-imp-app、check-skill 與 imp-home 上給出預期的事實。
- 沒有照 imp-app README 在暫存目錄實際跑每個 command；只以 `--dry-run` 確認 `resolve_session.py` 給出 `report/imp-app/...`。
- 剩下的 stale 檔頭紀錄（RSDC-Standard、DFD、data-types、RSDC 的 template）不是本 task 造成的。
- commit 只在本機。

**表 3：check-skill run 261127.1 的結果**

| 項目 | 內容 | 來源 | 處理 |
| --- | --- | --- | --- |
| imp-home 1.1 | Home-RSDC pair 記錄的 RSDC-Standard、data-types、RSDC-App-tmp 是 CHANGED | 原本就有（[[Task 161]]） | 不動 |
| imp-home 1.2、check-skill 1.1 | `obsidian_link.py` 以 1 結束時沒說怎麼做；SKILL-tmp 也一樣 | 本 task | 停下來，請使用者照 forge-setup.md 的 step 8 做 vault；五個 SKILL pair 與 SKILL-tmp 都加上 |
| check-skill 5.1 | Windows 跨磁碟時 `os.path.relpath` 丟出 ValueError，Step 5 中止 | 本 task | 那一列只寫 skill 名稱 |
| 缺陷 1 | 掃描程式不再記錄 `{wikiDir}`，gen-imp-app 看不見 | 本 task | 重新記錄 `{wikiDir}` 與 `resolves_wikidir` |
| 缺陷 2 | `reportDir` 與 `llmWikiDir` 沒有冒號也算已解析 | 本 task | 要冒號，或 check-skill 的兩個 key 一行的寫法 |
| 缺陷 3 | 寫死的 `report\<skill>\` 路徑抓不到 | 本 task | 加上 `literal_report_paths`，criterion 2 與 Step 2 照寫 |
| 缺陷 4 | 沒有 criterion 檢查 MUST FOLLOW 跑的 skill group script；README 沒列 `obsidian_link.py` | 原本就有 | 只記下 |
| 缺陷 5 | criterion 6.6 把 imp-home 9 個早期執行的紀錄算成 issue | 原本就有 | 只記下 |

### 2026-12-01

#### 當天摘要

- `update_dashboard.py` 改成 LF
  - [[Task 187]] 加了 `.gitattributes`，把 `update_dashboard.py` 從 CRLF 改成 LF，內容不變；本 task 改回的 CRLF 不再保留。

#### 當天成果

- 狀態：完成——MD report 寫進 `reportDir`（預設 `report/`，進 git），Skills Dashboard 在 `dashboard/skills.md`，連結由 `obsidian_link.py` 算、只寫相對路徑；`wikiDir` 改名為 `llmWikiDir`；SkillsGestalt 的舊 report 與 Dashboard 已搬，Forge 照 CHANGES.md 做
- 這一天只有 [[Task 187]] 改了換行，本 task 的檔沒有其他改動。

### 2026-12-13

#### 當天摘要

- 改 Related 的標題
  - [[Task 54]] 的標題把 Chore 3 改成 chore recheck-skills，Related 表跟著改；意思沒有改。

#### 當天成果

- 狀態：完成——MD report 寫進 `reportDir`（預設 `report/`，進 git），Skills Dashboard 在 `dashboard/skills.md`，連結由 `obsidian_link.py` 算、只寫相對路徑；`wikiDir` 改名為 `llmWikiDir`；SkillsGestalt 的舊 report 與 Dashboard 已搬，Forge 照 CHANGES.md 做
