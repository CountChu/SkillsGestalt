# install-forge - 在新電腦上裝 {FORGE}

**Status**：使用中——先裝好 SkillsGestalt，再 clone {FORGE} 的快照，建自己的 work branch 並設成不能 push，最後確認 pull-forge 與 publish-forge 都能跑。
**Started**：{DATE}，{FORGE} 可以在不只一台電腦上改、發佈；setup_forge.py 從 SkillsGestalt 的 template 建立本 chore（Task 166 @ SkillsGestalt）。
**When**：要在一台新電腦上裝 {FORGE}，也要在上面改、發佈時
**Private**：只有 {FORGE} 做——它 clone 的是 {FORGE} 自己的 remote，值寫在根目錄 `config.yaml` 的 `publish:`。

## 1. 目的

一個有 remote 的 Forge 可以在不只一台電腦上改、發佈，每台有自己的 work branch，例如 `m1`、`devbox`。
本 chore 讓一台新電腦第一次裝好這個 Forge，之後就照 pull-forge 跟上別台的快照，照 publish-forge 發佈。
本 chore 的值都在 Forge 根目錄 `config.yaml` 的 `publish:`；clone 之前這台還沒有它，所以先在原本那台讀：`publish.remote`、`publish.remoteBranch`、`publish.branch`、`publish.singleBranch`，以及 `git remote get-url <publish.remote>` 給的 URL。

## 2. 何時要做

- 要在一台還沒有這個 Forge 的電腦上改、發佈它時。
- 根目錄已經有這個 Forge 的 clone 時不做，改做 pull-forge。

## 3. 怎麼做

`<work>` 是這台的 work branch，例如 `devbox`；名稱不能是 `publish.branch`，也不能是 Forge `config.shared.yaml` 的 `workBranches` 裡已經有的名稱，那些是別台的。

### 準備

- 要有 git 與 Python 3.10 以上，以及可以推到 Forge 的 remote 的帳號。
- 先在這台裝好 SkillsGestalt：要改、發佈 SkillsGestalt 的話做 install-gestalt，只要用的話照它 README 的 Getting Started。
  Forge 的 `config.yaml` 以 `skillGroups.common` 指到 SkillsGestalt 的 `skill-groups/common`，以 `agencies` 指到它的根目錄。
- {FORGE} 只有自己才有的準備，例如先登入放 vault 的雲端硬碟，寫在它的 `AGENTS.shared.md`；在原本那台讀它，照它做。

### 步驟

1. 到要放 Forge 的目錄，通常在 SkillsGestalt 旁邊。
2. clone：`git clone -c core.autocrlf=false --branch <publish.remoteBranch> <URL> <Forge 的名稱>`，再 `cd` 進去。
   `publish.singleBranch` 是 `true` 時再加 `--single-branch`：遠端有很多分支時，只下載快照分支，之後的 `git fetch` 也只抓它。
   `-c core.autocrlf=false` 讓檔案照 repo 裡的行尾 checkout，不轉成 CRLF。
   根目錄的 `.gitattributes` 也讓文字檔以 LF checkout；這個設定仍留著，保護還沒有 `.gitattributes` 的舊快照。
3. clone 建出來的本機分支叫 `<publish.remoteBranch>`；和 `publish.branch` 不同時改名：`git branch -m <publish.remoteBranch> <publish.branch>`。
4. `git switch -c <work> <publish.branch>`，再 `git config branch.<work>.pushRemote no_push`。
   從本機的快照分支建，`<work>` 就不追蹤遠端；`git push` 會失敗，只有 publish-forge 推快照分支。
5. 在根目錄寫 `config.local.yaml`：Forge `config.shared.yaml` 裡每個 `{name}` 的值，路徑用 `/`，`workBranch` 是 `<work>`。
   它與第 8 步產生的 `config.yaml` 都不進 git。
   把 `<work>` 加進 `config.shared.yaml` 的 `workBranches`，只寫分支名稱，不寫電腦名稱；這個改動和第 11 步的紀錄一起 commit。
6. 從原本那台複製不進 git 的檔，不要經過 git：
   - 關鍵字檔 `publish.keywords`（沒寫時是 `publish-keywords.local.txt`）：`publish.scans` 有 `keyword` 而沒有它，`publish_snapshot.py` 以 `2` 結束。
   - {FORGE} 的 `AGENTS.shared.md` 列出的其他檔，例如某個 skill 的 `config.local.yaml`。
7. 建 `.venv`：`python -m venv .venv`，再用 `.venv` 的 python 執行 `-m pip install -r {skillGroups.common}/requirements.txt`；`.venv/` 不進 git。
8. 從根目錄跑 `python {skillGroups.common}/scripts/gen_config.py`：它產生 `config.yaml`，再跑 `gen_agents_md.py`。
   再跑 AGENTS.md 給出的 `check_tasks.py` 與 `check_chores.py`，都要 PASS。
9. 跑 `git fetch <publish.remote>`，再跑 `python {skillGroups.common}/scripts/publish_snapshot.py check` 與 `incoming`：印出 `no change since the last release` 與 `nothing to pull`。
10. 在 `<work>` 上跑 `git push`，要失敗。
11. 在摘要表 `## 執行紀錄` 的 `### install-forge` 下記一筆：哪台電腦、`<work>` 的名稱、clone 到的快照；摘要表的「上次執行」改成當天。
    這一筆在新電腦的 `<work>` 上 commit，commit 以 `chore install-forge: ` 開頭，下次 publish-forge 時發佈。

## 4. 驗證

- `git branch -vv`：`<work>` 沒有 upstream，`git config branch.<work>.pushRemote` 是 `no_push`。
- `git config --local core.autocrlf` 是 `false`。
- 根目錄有 `.gitattributes`：`git check-attr eol -- AGENTS.shared.md` 印出 `AGENTS.shared.md: eol: lf`。
- `gen_config.py --check`、`check_tasks.py` 與 `check_chores.py` 都是 PASS。
- `publish_snapshot.py check` 的掃描是 `nothing found`，`incoming` 印出 `nothing to pull`。
- `git status` 不列出 `config.yaml`、`config.local.yaml`、`.venv/` 與關鍵字檔。

## 5. 與其他 task、chore 的關係

- Task 166 @ SkillsGestalt：建立本 chore、publish-forge 與 pull-forge。
- Task 104 @ SkillsGestalt：SkillsGestalt 的 install-gestalt；本 chore 照它的做法寫。
- Task 187 @ SkillsGestalt：`.gitattributes` 讓文字檔都是 LF；第 2 步的 `core.autocrlf=false` 留著。
- install-gestalt：要在這台改 SkillsGestalt 時，先做它。
- pull-forge：裝好之後，用它跟上別台的快照。
- publish-forge：裝好之後，用它發佈。
