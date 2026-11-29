# Task 166 - 每個 Forge 都有 install-forge、publish-forge、pull-forge 三個 chore

**Status**：
- 完成——有 remote 的 Forge 都有自己的 install-forge、publish-forge、pull-forge；InvestFeed 與 InvestForge 已補上並第一次發佈，SkillsGestalt 多了 build-forge

**Goal**：
- 每個 Forge 都有三個 chore，照 SkillsGestalt 的 clone-gestalt、publish-gestalt、pull-gestalt 的做法：
  - `install-forge`：在新電腦上 clone 這個 Forge 的快照、建本機的 work branch 並設成不能 push、寫 `config.local.yaml`、建 `.venv`、跑 `gen_config.py`，最後確認另兩個 chore 能跑。
  - `publish-forge`：以 `publish_snapshot.py check` 掃描，使用者看過變動、同意之後，以 `publish` 推一個快照，work branch 從快照重新開始。
  - `pull-forge`：以 `incoming` 掃描別台發佈的快照，使用者同意之後，快照分支移到遠端，work branch rebase 上去。
- 三個 chore 由每個 Forge 擁有，放在它自己的 `chores/`，標 Private；SkillsGestalt 只放它們的 template，`setup_forge.py --remote` 把它們複製進新的 Forge。
  Forge 之間不同的值（分支、remote、遠端分支、排除的路徑、掃描）寫在各 Forge 根目錄 `config.yaml` 的 `publish:`。
- SkillsGestalt 的 clone-gestalt 改名為 install-gestalt，和 install-forge 對稱。
- SkillsGestalt 有 private 的 chore build-forge，建立一個全新的 Forge：需要時以 `gh repo create --private` 建 remote，以 `setup_forge.py` 建好，所有檢查 PASS 之後 commit。
- 新的 Forge 一建好就有它們：[setup_forge.py](../skill-groups/common/scripts/setup_forge.py) 與 [forge-setup.md](../skill-groups/common/references/forge-setup.md)（含 twin）跟著改，`config-forge-tmp.yaml` 寫明 `publish:` 的每一個值。
- 已有的 Forge 照 [CHANGES.md](../skill-groups/common/CHANGES.md) 的一則，在 [follow-gestalt](../chores/follow-gestalt.md) 時補上：寫 `publish:`、設 `pushRemote no_push`、在 chore 摘要表加這三列，第一次發佈照 publish-forge 的「第一次發佈」。

**Raised**：
- 2026-11-25，使用者在 InvestFeed 問它的 push 有沒有照 publish-forge 做；InvestFeed 沒有 publish-forge，只照它的 task 直接 push work branch。
  使用者給了一個 Forge 的三個 chore 當範例（`~/Downloads/forge-chores`），要每個 Forge 都有這三個，並在 SkillsGestalt 建一個 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 164]] - 用 setup_forge.py 建立 Forge | 本 task 改它的 script 與 `templates/forge/`，讓新的 Forge 有這三個 chore。 |
| [[Task 102]] - publish_snapshot.py 改成可以設定，讓 Forge 也能照 publish-gestalt、pull-gestalt 發佈快照 | 它讓 `publish_snapshot.py` 讀 `publish:`，並加了 `--orphan` 與 `incoming`；本 task 的 chore 都用它。 |
| [[Task 104]] - 整理在新電腦上安裝 SkillsGestalt 的做法 | 它建了 clone-gestalt；install-forge 照它寫，準備要先做它。 |
| [[Task 89]] - 設計 chore pull-gestalt：把 GitHub 上的新快照拿進 m1 | pull-forge 照它寫。 |
| [[Task 78]] - 把 SkillsGestalt 公開到 GitHub，排除 checkpoints 與公司內部資訊 | 它定下 publish-gestalt 的做法；publish-forge 照它寫。 |
| [[Task 165]] - wikiDir 拆成 reportDir 與 llmWikiDir，每個 workspace 都是 vault | 它改 `config-forge-tmp.yaml` 與 forge-setup.md，本 task 也改；install-forge 寫 `config.local.yaml` 的值會跟著它變。 |

## 1. 背景

- SkillsGestalt 自己有三個 chore，都標 **Private**，只有 SkillsGestalt 做，用 `publish_snapshot.py` 裡 SkillsGestalt 的值：
  - [install-gestalt](../chores/install-gestalt.md)（原名 clone-gestalt）：在新電腦上裝 SkillsGestalt。
  - [publish-gestalt](../chores/publish-gestalt.md)：發佈快照到 GitHub 的 `main`，work branch 設 `pushRemote no_push`，每次發佈之後從快照重新開始，舊的歷史存成 tag `archive/<work>-<yymmdd>`。
  - [pull-gestalt](../chores/pull-gestalt.md)：把別台發佈的快照拿進 work branch。
  - 它們的 Private 一欄寫著：Forge 以 `publish:` 改這些值，寫自己的 chore。
- 範例 `~/Downloads/forge-chores` 是一個放在公司 git 伺服器的 Forge 的檔；它的名稱與伺服器不寫在這裡，因為不能公開。
  它有：
  - `chores/install-forge.md`、`publish-forge.md`、`pull-forge.md`，各自照 SkillsGestalt 的三個寫，也都標 Private。
  - `config.shared.yaml` 的 `publish:`：`name`、`chore`、`branch`（本機的快照分支）、`remote`、`remoteBranch`（遠端的分支名稱和本機的不同）、`excluded`、`privatePaths`、`scans`、`emailAllowed`；與 `identity`，快照的作者。
  - 它的兩個 task：一個把本機分支改名、設成不能 push，建了三個 chore，並做了第一次發佈（遠端原本的歷史以 `--orphan` 換掉）；一個讓 `config.yaml` 與 `AGENTS.md` 由 `gen_config.py` 產生、不進 git。
  - 範例附的 SkillsGestalt script 中，`publish_snapshot.py`、`gen_config.py` 與 `requirements.txt` 和現在的相同；`check_tasks.py`、`check_chores.py` 與 `gen_agents_md.py` 不同，是比較舊的版本。
- 範例的三個 chore 有些 step 只屬於那個 Forge，不能照搬：
  - 只 clone 一個分支（`--single-branch`），因為那個遠端 repo 有上萬個分支。
  - 從原本那台複製一個 skill 的 `config.local.yaml`。
  - vault 在雲端硬碟，要先登入。
  - Windows 的 `core.autocrlf` 與 `.bat` shim 會切斷多行參數。
- 現在的 Forge（2026-11-25）：

**表 1：各 Forge 的發佈方式**

| Forge | remote | `publish:` | work branch 的 `pushRemote` | `chores/` |
| --- | --- | --- | --- | --- |
| InvestForge | GitHub 的 `CountChu/InvestForge` | 沒有 | 沒有設 | 沒有 |
| InvestFeed | GitHub 的 `CountChu/InvestFeed`，private，直接 push work branch `m1` 與它全部的歷史 | 沒有 | 沒有設 | 沒有 |
| LineForge | 沒有 | 沒有 | 沒有設 | 沒有 |

- chore 摘要表可以列另一個 agency 的 chore：`check_chores.py` 由 `config.yaml` 的 `agencies` 找到它的定義，範例的摘要表就這樣列出 SkillsGestalt 的 clean-checkpoints、follow-gestalt 與 keep-english。

## 2. 結論

- 三個 chore 由每個 Forge 擁有：SkillsGestalt 只放 `templates/forge/chores/` 的三份 template，`setup_forge.py --remote` 把它們複製成 Forge 的 private chore，值從 Forge 的 `publish:` 讀；見日誌的「使用者改成由 Forge 擁有三個 chore」與「Step 3」。
- 改了的規則與程式，見表 2。
- 現有的 Forge，見表 3。
- 沒有留下的問題；LineForge 沒有 remote，照決定等它有 remote 再補。

**表 2：SkillsGestalt 的改動**

| 檔 | 改動 |
| --- | --- |
| `publish_snapshot.py` | `publish:` 多 `singleBranch` 與 `bundle`，`check` 印出它們 |
| `templates/forge/chores/*-tmp.md` | install-forge、publish-forge、pull-forge 的 template |
| `setup_forge.py`、`templates/forge/`、`config-forge-tmp.yaml` | `--remote` 與 `--remote-branch`：remote、`no_push`、`publish:`、關鍵字檔、三個 chore；AGENTS.md 與 CLAUDE.md 不進 git |
| forge-setup.md 與 twin | `--remote` 做的事；第 9 步不 commit AGENTS.md 與 CLAUDE.md |
| chore-rules.md 與 twin | chore 只要在一個 workspace 看得到的範圍內不同名 |
| `chores/install-gestalt.md` | 原名 clone-gestalt |
| `chores/build-forge.md` | 新的 private chore：建立一個新的 Forge |
| CHANGES.md | 2026-11-25 一則 |

**表 3：現有的 Forge**

| Forge | 結果 |
| --- | --- |
| InvestFeed | 照 follow-gestalt 補上；第一次發佈 `0682fd9`，遠端只剩 `main` |
| InvestForge | 照 follow-gestalt 補上；第一次發佈 `aabb1a2`，遠端只剩 `main`，舊歷史在 `archive/m1-261125` |
| LineForge | 沒有 remote，不補 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 三個 chore 中，哪些 step 對每個 Forge 都一樣、哪些要由 `publish:` 給值、哪些只屬於一個 Forge，列成一張表。
- ✅ `publish_snapshot.py` 是否已經讀得到三個 chore 要的每一個值。
- ✅ [chore-rules.md](../skill-groups/common/rules/chore-rules.md) 是否允許一個 chore 由別的 agency 定義、但每個 agency 以自己的 `publish:` 跑。
- ✅ InvestForge 與 InvestFeed 的第一次發佈要怎麼接上遠端已有的歷史。
- ✅ 範例中比較舊的 `check_tasks.py`、`check_chores.py` 與 `gen_agents_md.py`，和本 task 有沒有關係。

### 收集的資料

- 三個 chore 的 step 分成三種，見表 4。

**表 4：三個 chore 的 step 從哪裡得到值**

| chore | 每個 Forge 都一樣 | 由 `publish:` 給值 | 只屬於一個 Forge |
| --- | --- | --- | --- |
| install-forge | 先裝好 SkillsGestalt；`core.autocrlf=false`；建 work branch、設 `pushRemote no_push`；寫 `config.local.yaml`、建 `.venv`、跑 `gen_config.py`；跑 `check` 與 `incoming`；`git push` 要失敗；記執行紀錄 | clone 的 URL（`remote`）、遠端分支（`remoteBranch`）、本機的快照分支（`branch`）、要從原本那台複製的不進 git 的檔 | 只 clone 一個分支（遠端有上萬個分支）、複製某個 skill 的 `config.local.yaml`、雲端硬碟上的 vault 要先登入 |
| publish-forge | `git fetch`、`check`、有 `[FIND]` 就改內容、寫英文摘要、使用者同意後 `publish`、確認遠端、記執行紀錄；第一次發佈用 `--orphan` | `name`、`chore`、`branch`、`remote`、`remoteBranch`、`excluded`、`privatePaths`、`scans`、`emailAllowed`；`identity` | SkillsGestalt 的 `gh api` 確認與 bundle 備份 |
| pull-forge | `git status` 乾淨、`git fetch`、`incoming`、使用者同意、存 `archive/<work>-<yymmdd>-pull`、移快照分支、rebase、跑 `gen_config.py` 與檢查、記執行紀錄 | `branch`、`remote`、`remoteBranch` | bundle 備份 |

- `publish_snapshot.py` 已經讀得到 publish-forge 與 pull-forge 要的每一個值：
  - `configure()` 讀 `publish:` 的 `name`、`chore`、`branch`、`remote`、`remoteBranch`、`excluded`、`privatePaths`、`scans`、`keywords` 與 `emailAllowed`，`identity` 另外讀。
  - `publish --orphan` 讓第一個快照沒有 parent，push 換掉遠端分支原本的 commit。
  - `incoming` 比對 `REMOTE/REMOTE_BRANCH` 與本機的 `BRANCH`。
  - 不認得的 key，`configure()` 以 `2` 結束：要加新的值（例如只 clone 一個分支、要不要做 bundle），就要把它加進 `PUBLISH_KEYS`。
- chore-rules.md：
  - 一個 workspace 可以做別的 agency 的 chore：在自己的摘要表加一列，`config.yaml` 的 `agencies` 給那個 agency 的根目錄，`check_chores.py` 由它找到 chore 檔。
  - 不做別的 agency 的 private chore；SkillsGestalt 的三個 chore 都是 private，因為寫死了 SkillsGestalt 的 GitHub repo、bundle 的路徑與 `gh api`。
  - 所有 agency 的 chore 不能同名；範例 Forge 已有自己的 install-forge、publish-forge、pull-forge，都是 private。
- InvestForge 與 InvestFeed 現在：
  - InvestForge：`m1` 有 910 個 commit，本機 `main` 追蹤 `origin/main`，是 `m1` 的祖先，也就是遠端放的是 work branch 的完整歷史。
  - InvestFeed：直接 push `m1`（68 個 commit）到 `origin/m1`。
  - 兩者都沒有設 `pushRemote no_push`，也都沒有 `chores/`。
- 範例附的比較舊的 `check_tasks.py`、`check_chores.py` 與 `gen_agents_md.py`，是那台電腦還沒跟上；三個 chore 只用 `publish_snapshot.py` 與 `gen_config.py`，這兩個和現在的相同，所以和本 task 無關。

### 要問使用者的問題

- ✅ 三個 chore 放在哪裡。
- ✅ 每個 Forge 都要發佈嗎，沒有 remote 的 LineForge 也要嗎。
- ✅ InvestForge 與 InvestFeed 也改成只推快照嗎。
- ✅ 只屬於一個 Forge 的 step 放在哪裡。
- ✅ Forge 也要有關鍵字檔與 bundle 備份嗎。

### 使用者的回答

- ~~三個 chore 由 SkillsGestalt 寫一份，不是 private；各 Forge 經 `agencies` 在自己的摘要表列它們。
  ~~ 使用者在 Step 2 之後改了這個決定，見下面的「第二輪的決定」。
- 有 remote 的 Forge 才有這三個 chore；LineForge 等到有 remote 再補。
- InvestForge 與 InvestFeed 改成只推快照：第一次發佈用 `--orphan` 換掉遠端的歷史，舊的歷史留在本機的 `archive/*` tag。
- 只屬於一個 Forge 的 step：能通用的由 `publish:` 的選項處理，例如只 clone 一個分支；其餘寫在各 Forge 的 `AGENTS.shared.md`。
- 關鍵字檔 `publish-keywords.local.txt` 每個 Forge 都必須有；bundle 備份由 `publish:` 的一個值決定要不要做。
- 第四輪的決定：build-forge 做成 SkillsGestalt 的 chore，標 Private；要 remote 時，chore 以 `gh repo create --private` 建，建之前問使用者；做到 `setup_forge.py` 全部 PASS、commit、Task 1 完成，有 remote 時第一次發佈交給新 Forge 的 publish-forge。
- 第三輪的決定（Step 8 之後）：Forge 的 `AGENTS.md` 與 `CLAUDE.md` 不進 git，每台由 `gen_config.py` 產生；Step 9 交給 InvestFeed 的 session 照 follow-gestalt 做。
- 第二輪的決定（Step 2 之後）：
  - 三個 chore 由 Forge 擁有，不放在 SkillsGestalt：SkillsGestalt 只放 `templates/forge/chores/` 的三份 template，`setup_forge.py --remote` 把它們複製進新 Forge 的 `chores/`。
  - 複製進 Forge 的 chore 標 Private，值仍從 `publish:` 讀；`setup_forge.py` 只代換 Forge 的名稱與日期。
    Forge 之後可以把自己特有的 step 直接寫進自己的 chore。
  - chore-rules.md 的「所有 agency 的 chore 不能同名」改成「一個 workspace 看得到的 chore 不能同名」：Forge 之間不互相引用，只看自己與 SkillsGestalt 的 chore，所以每個 Forge 的名稱都是 install-forge、publish-forge、pull-forge。
  - clone-gestalt 改名為 install-gestalt，放在本 task；git 歷史裡以 `chore clone-gestalt: ` 開頭的 commit 不改，chore 檔註明舊名。
  - 使用者問的 build-gestalt，是「建立一個全新的 Forge」；先查有沒有 skill 做得到。
    查到沒有：skill 只在缺 `.venv` 時指向 forge-setup.md 的第 3 步，建 Forge 的是 `setup_forge.py` 與 forge-setup.md。
    要不要做成 chore 或 skill，在本 task 之外另外決定。

## 4. 要做的

- ✅ Step 1 - [publish_snapshot.py](../skill-groups/common/scripts/publish_snapshot.py) 的 `PUBLISH_KEYS` 加兩個值：只 clone 一個分支的選項與 bundle 備份的路徑，`configure()` 檢查它們的形式；說明與 `config-forge-tmp.yaml` 的 `publish:` 註解跟著寫；在 scratchpad 的 repo 上試 `check` 讀得到它們。
- ✅ Step 2 - 在 SkillsGestalt 的 `chores/` 寫三個 chore，不是 private（之後由 Step 3 改成 template）。
- ✅ Step 3 - 三個 chore 改成 template：從 `chores/` 移到 `templates/forge/chores/install-forge-tmp.md`、`publish-forge-tmp.md` 與 `pull-forge-tmp.md`，加上 `**Private**` 行與 `{FORGE}`、`{DATE}`；chore 摘要表拿掉這三列；`check_chores.py` PASS。
- ✅ Step 4 - [chore-rules.md](../skill-groups/common/rules/chore-rules.md) 與 twin：chore 的名稱只要在一個 workspace 看得到的 chore 之中不同；`check_ste.py` 與 HEAD 相同，twin 的 parity 與 `diff_md.py --verify` 都是 0 failure；記錄 chore-rules.md 的檔重記。
- ✅ Step 5 - clone-gestalt 改名為 install-gestalt：`git mv` chore 檔，改摘要表、pull-gestalt、publish-gestalt 與其他引用它的檔；chore 檔註明舊名與舊的 commit 前綴。
- ✅ Step 6 - [setup_forge.py](../skill-groups/common/scripts/setup_forge.py) 與 `templates/forge/`：`--remote` 時加 remote `origin`、設 `pushRemote no_push`、寫 `publish:` 與關鍵字檔，把三份 template 複製成 `chores/`，chore 摘要表加這三列（wikilink）；[forge-setup.md](../skill-groups/common/references/forge-setup.md) 與 twin 跟著改。
- ✅ Step 7 - [CHANGES.md](../skill-groups/common/CHANGES.md) 加一則：有 remote 的 Forge 從 template 複製三個 chore、寫 `publish:` 與關鍵字檔、設 `pushRemote no_push`；第一次發佈照 publish-forge 的「第一次發佈」用 `--orphan`。
- ✅ Step 8 - 在 scratchpad 以 `setup_forge.py --remote` 建一個 Forge（remote 是本機的 bare repo），照三個 chore 各跑一次：install-forge 在另一個目錄 clone、publish-forge 發佈兩次、pull-forge 拿進另一個 clone 發佈的快照。
- ✅ Step 9 - 交給 InvestFeed 的 session 照 follow-gestalt 做（使用者決定）：在 InvestFeed 照 CHANGES.md 補上，跑 publish-forge 的 `check` 與 pull-forge 的 `incoming`；第一次以 `--orphan` 發佈之前，先給使用者看變動與要換掉的遠端歷史，使用者同意才推。
  InvestForge 之後照同一則補上。
- ✅ Step 10 - 在 SkillsGestalt 寫 private 的 chore [build-forge](../chores/build-forge.md)，chore 摘要表加一列，`check_chores.py` PASS。

## 5. 驗證

- 以 `setup_forge.py` 在 scratchpad 建一個新的 Forge：它有這三個 chore，`check_chores.py` PASS。
  結果：有 `--remote` 的 Forge 15 項 PASS，`check_chores.py` PASS（日誌的「Step 6」與「AGENTS.md 不進 Forge 的 git」）。
- 在一個已有的 Forge 照 CHANGES.md 補上之後，跑一次 publish-forge 的 `check` 與 pull-forge 的 `incoming`：前者的掃描是 `nothing found`，後者印出 `nothing to pull`；work branch 上 `git push` 失敗。
  結果：InvestFeed 與 InvestForge 都是這樣（日誌的「InvestFeed 照 follow-gestalt 補上」與「結案」）。
- forge-setup.md 與它的 twin 的 parity 0 失敗。
  結果：`check_parity.py` 與 `diff_md.py --verify` 都是 0 failure。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-25

#### 當天摘要

- 建立 task
  - 由 InvestFeed 的 session 建立：讀了範例 Forge 的三個 chore、`publish:` 與它的兩個 task，比了它附的 SkillsGestalt script，也看了 InvestForge、InvestFeed 與 LineForge 的 remote 與設定（表 1）。
  - 範例的 Forge 名稱在不公開的關鍵字中，本 task 不寫它、它的伺服器、帳號與 email。
- 收集資料與問使用者
  - 使用者要在 SkillsGestalt 的 session 處理本 task。
  - 比對了 SkillsGestalt 與範例的三個 chore、`publish_snapshot.py` 的 `configure()`、chore-rules.md 與兩個 Forge 的分支（表 4）。
  - 分兩輪問了 5 個問題，「要做的」寫成 Step 1 到 Step 6。
- Step 1：publish_snapshot.py 的兩個新值
  - `PUBLISH_KEYS` 加 `singleBranch` 與 `bundle`，script 只檢查形式，`check` 印出它們；`config-forge-tmp.yaml` 最後加上註解掉的 `publish:` 與 `identity:`。
- Step 2：三個 chore
  - 在 SkillsGestalt 的 `chores/` 寫了三個不是 private 的 chore，值寫成 `publish.<key>`；chore 摘要表加三列。
- 使用者改成由 Forge 擁有三個 chore
  - 使用者說三個 chore 應該由 Forge 擁有，並問 clone-gestalt 改名與 build-gestalt；再問了 5 個問題，「要做的」改成 Step 3 到 Step 9。
- Step 3：三個 chore 改成 template
  - 三個 chore 移到 `templates/forge/chores/*-tmp.md`，加上 `**Private**`、`{FORGE}` 與 `{DATE}`；SkillsGestalt 的 task 寫成 `Task N @ SkillsGestalt`；摘要表拿掉三列。
- Step 4：chore 的名稱
  - chore-rules.md 與 twin 改成只要求一個 workspace 看得到的 chore 不同名；clean-checkpoints 的 README 重記。
- Step 5：clone-gestalt 改名為 install-gestalt
  - `git mv` chore 檔，pull-gestalt、chore 摘要表與 Task 104、105、109、111 的連結跟著改；文字裡的舊名不改。
- Step 6：setup_forge.py 與 forge-setup.md
  - `setup_forge.py` 加 `--remote` 與 `--remote-branch`：加 remote、設 `no_push`、寫 `publish:` 與關鍵字檔、複製三個 chore 並加摘要表的列；forge-setup.md 與 twin 跟著改，remote 與 snapshot 加進 Technical words。
- Step 7：CHANGES.md
  - 加了 2026-11-25 的一則，告訴有 remote 的 Forge 怎麼補上；已經有同名 chore 的 Forge 留著自己的。
- Step 8：在 scratchpad 跑三個 chore
  - 以本機的 bare repo 當 remote，兩台輪流發佈、install-forge 與 pull-forge 都照寫的運作（表 5）。
  - 掃描找到 AGENTS.md 的家目錄：`gestaltRoot` 是絕對路徑，而 AGENTS.md 在 git 裡；InvestFeed 與 LineForge 也是這樣。
- AGENTS.md 不進 Forge 的 git
  - 使用者決定 AGENTS.md 與 CLAUDE.md 不進 Forge 的 git，每台由 `gen_config.py` 產生；`gitignore-tmp`、`setup_forge.py`、forge-setup.md 與 CHANGES.md 跟著改。
  - 重建的 Forge 不加 `excluded` 也掃描乾淨；Step 9 交給 InvestFeed 的 session 照 follow-gestalt 做。
- Step 10：build-forge
  - 使用者問「標 Private」的意思，決定 build-forge 做成 SkillsGestalt 的 private chore：要 remote 時以 `gh repo create --private` 建，建之前問使用者。
  - `check_chores.py` 把 `../<Forge>` 讀成執行檔案的指令，改成用文字寫預設的根目錄。
- InvestFeed 照 follow-gestalt 補上
  - InvestFeed 補上三個 chore、`publish:`、`no_push`，AGENTS.md 移出 git；第一次發佈 `0682fd9`。
- 結案
  - InvestForge 也補上，第一次發佈 `aabb1a2`，舊歷史在 `archive/m1-261125`；兩個 Forge 的 `check`、`incoming` 與 `git push` 都照預期；使用者決定結案。

#### 當天成果

- 狀態：完成——有 remote 的 Forge 都有自己的 install-forge、publish-forge、pull-forge；InvestFeed 與 InvestForge 已補上並第一次發佈，SkillsGestalt 多了 build-forge
- SkillsGestalt 的改動見「結論」的表 2，現有的 Forge 見表 3；commit 都在 m1，從 `03e5dc2e` 到本次結案，還沒發佈到 GitHub。
- 三個 chore 在 scratchpad 的結果：

**表 5：三個 chore 在 scratchpad 的結果**

| chore | 做了什麼 | 結果 |
| --- | --- | --- |
| publish-forge（FA，第一次） | `check`、`publish` | 掃描 `nothing found`；遠端 `main` 只有一個快照；`m1` 從快照重新開始，舊的歷史在 `archive/m1-261125`；在 `m1` 上 `git push` 失敗 |
| install-forge（FC） | 照步驟 clone、建 `devbox`、設 `no_push`、寫 `config.local.yaml`、把 `devbox` 加進 `workBranches`、`gen_config.py` | `check_tasks.py` 與 `check_chores.py` PASS；`check` 印出 `no change since the last release`，`incoming` 印出 `nothing to pull`；`git push` 失敗 |
| publish-forge（FC，第二次） | commit 執行紀錄後發佈 | 快照接在第一個後面，`devbox` 從新的快照重新開始 |
| pull-forge（FA） | `incoming`、存 tag、移 `main`、rebase `m1` | `incoming` 列出 FC 的快照與 1 個改動的檔；rebase 之後 `m1` 的 `workBranches` 有 `devbox`；再跑 `incoming` 印出 `nothing to pull` |
