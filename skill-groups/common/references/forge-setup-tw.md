# Forge Setup

> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-31`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：introduction、InvestForge、license、package、plugin、remote、setup、skill group、snapshot、theme。

本文件說明怎麼建立一個 Forge，也就是使用 SkillsGestalt 的 `common` skill group 的 agency。
[glossary.md](glossary.md) 說明 agency、Gestalt 與 Forge 這些 term。
InvestForge 就是照這些 step 建立的 Forge。
例子用 BookForge，它只是一個例子。

## Make a Forge

[setup_forge.py](../scripts/setup_forge.py) 用 [templates/forge/](../templates/forge/) 裡的檔，做那些不需要判斷的 step。
從 SkillsGestalt 的根目錄執行它，並給它 Forge 的根目錄：

```bash
python skill-groups/common/scripts/setup_forge.py ~/Library/CloudStorage/Dropbox/2-Areas-I/BookForge
```

script 不會覆蓋它找到的檔。
它印出它建立的每個檔，以及它沒有寫的每個檔。
然後它做每一步的檢查，並印出要由你做的 step。
寫好 `AGENTS.shared.md`（第 4 步）之後，再執行一次 script。
給 script 下面這些值，可以改變它使用的值：

- `--work-branch`：這個 clone 的 work branch。
  沒有給時，script 用 SkillsGestalt 的 work branch。
- `--llm-wiki-dir`：這個 Forge 的 LLM wiki，寫進 `config.local.yaml`。
  沒有給時，script 用 Forge 的根目錄。
- `--date`：設定的那一天，寫進 `tasks/Task 1.md` 與摘要表。
  沒有給時，script 用它執行的那一天。
- `--remote`：這個 Forge 的 remote repository 的 URL，有的話才給。
  這樣 Forge 以它的 chore `install-forge`、`publish-forge` 與 `pull-forge` 把快照放上 remote，第 1、2、7 步有說明。
  沒有給時，這個 Forge 沒有 remote，script 不做這幾步的這些部分。
- `--remote-branch`：remote 上收快照的 branch。
  沒有給時，script 用 `main`。
- `--check`：script 不建立任何檔。
  它印出缺少的檔，並做檢查。

下面的 step 說明 script 做的事，以及不用 script 時每一步怎麼做。
依這個順序做。
每個 step 寫出要做的事，以及怎麼檢查。

1. **在 SkillsGestalt 的根目錄旁邊建立 workspace 的根目錄，並把它做成 git repository。**
   script 做這一步。
   例如 `~/Library/CloudStorage/Dropbox/2-Areas-I/BookForge`。
   兩個根目錄並排時，script 在第 5 步寫出的連結比較短。
   不並排時，連結會很長，但仍然正確。
   檢查：在根目錄執行 `git status`，看得到它是一個 repository。

   有 `--remote` 時，script 也加上 remote `origin`，並把 `branch.<work branch>.pushRemote` 設成 `no_push`。
   這樣你不能以 `git push` 推 work branch：只有 chore `publish-forge` 推，而且它推的是快照。
   檢查：`git config branch.<work branch>.pushRemote` 印出 `no_push`。
2. **把 [config-forge-tmp.yaml](../templates/config-forge-tmp.yaml) 複製成根目錄的 `config.shared.yaml`，並在它旁邊寫 `config.local.yaml`。**
   script 做這一步。

   在 `config.shared.yaml` 裡，把 `{WORK_BRANCH}` 換成這個 clone 的 work branch，例如 `m1`。
   `config.local.yaml` 寫這台電腦的值，一行一個，例如 `workBranch: m1`。
   它寫 `gestaltRoot`（SkillsGestalt 的根目錄）、`workBranch`，以及 `llmWikiDir`（這個 Forge 的 LLM wiki）。
   檢查：`config.shared.yaml` 中 `workBranches` 的那一項是這個 clone 的 work branch，而不是 `{WORK_BRANCH}`。
   `config.local.yaml` 有這三個值。

   在 `.gitignore` 加上 [gitignore-tmp](../templates/forge/gitignore-tmp) 的每一行。
   git 不保存 `config.yaml` 與 `config.local.yaml`，因為每台電腦的值都不同。
   git 也不保存 `checkpoints/`、`temp/`、`database/` 與 `handoff/`：skill 執行時把資料寫在那裡，[run-data-rules.md](../rules/run-data-rules.md) 有說明。
   每個 clone 各有一個 work branch，不能是 `main`。
   這個 Forge 在另一台電腦的 clone，寫它自己的 `config.local.yaml`，並把它的 work branch 加進 `config.shared.yaml` 的 `workBranches`。
   檢查：`.gitignore` 有 `gitignore-tmp` 的每一行。

   在 `.gitattributes` 加上 [gitattributes-tmp](../templates/forge/gitattributes-tmp) 的每一行。
   這樣，git 以 LF 保存每個文字檔，在 Windows 上也一樣。
   Windows 的批次檔與 `skill-groups/external/` 的 skill 照原樣。
   檢查：`.gitattributes` 有 `gitattributes-tmp` 的每一行。

   有 `--remote` 時，script 也在 `config.shared.yaml` 加上 `publish:` 一節，並寫出 `publish-keywords.local.txt`。
   這一節給三個 chore 的值，`config-forge-tmp.yaml` 最後的文字有說明。
   在 `publish-keywords.local.txt` 寫上快照不能含有的名稱，一行一個。
   git 不保存這個檔。
   檢查：`config.shared.yaml` 有 `publish:` 一節，根目錄有 `publish-keywords.local.txt`。
3. **在根目錄建立 Python environment `.venv`，並安裝 `common` skill group 需要的套件。**
   script 做這一步。
   從根目錄執行 `python3 -m venv .venv`（Windows 上是 `py -m venv .venv`），再執行 `{python} -m pip install -r {skillGroups.common}/requirements.txt`。
   這一步與後面的 step 裡，`{python}` 是 `.venv` 的 Python：`.venv/bin/python`，Windows 上是 `.venv\Scripts\python.exe`。
   `common` skill group 的 skill 以它執行它們的 script；workspace 沒有 `.venv` 時，它們會停下來。
   檢查：`{python} -c "import yaml, pypdf"` 沒有錯誤。
4. **在根目錄寫 `AGENTS.shared.md`。**
   你做這一步：script 不寫 `AGENTS.shared.md`。

   它放只有這個 Forge 才有的規則，例如怎麼設定它的 Python environment。
   一行 `{AGENTS-shared}` 把它分成兩段。
   script 把這一行以上的部分放在 `AGENTS.md` 的引言之後，以下的部分放在最後。
   這個 Forge 還沒有自己的規則時，寫一節 `## Settings of This Agency`，裡面一句話。
   檢查：這個檔在根目錄。

   也在根目錄照 [claude-settings.json](../templates/forge/claude-settings.json) 寫 `.claude/settings.json`：這樣 Claude Code 的 commit 訊息就不會有 `Co-Authored-By`，和 `AGENTS.md` 說的一樣。
   script 會寫這個檔。
   檢查：這個檔在根目錄。
5. **產生 `config.yaml`、`AGENTS.md` 與 `CLAUDE.md`：從根目錄執行 `{python} {skillGroups.common}/scripts/gen_config.py`。**
   `AGENTS.shared.md` 在根目錄時，script 做這一步。
   `gen_config.py` 用 `config.shared.yaml` 與 `config.local.yaml` 產生 `config.yaml`。
   再用 `config.yaml` 的值與 `AGENTS.shared.md` 填入 `common` skill group 的 template，寫出 `AGENTS.md`。
   它也寫出 `CLAUDE.md`，裡面只有一行 `@AGENTS.md`。

   不要改 `config.yaml`、`AGENTS.md` 或 `CLAUDE.md`。
   要改規則，就改 `AGENTS.shared.md`，再執行一次 `gen_config.py`。
   git 不保存這三個檔：它們含有這台電腦的路徑，例如 SkillsGestalt 的根目錄。
   每個 clone 都以 `gen_config.py` 重新產生它們。
   檢查：`{python} {skillGroups.common}/scripts/gen_config.py --check` 對三個檔都印出 `PASS`。
6. **把這次的設定記成第一個 task：寫 `tasks/Task 1.md` 與 `dashboard/task-summary.md`。**
   Forge 沒有 `tasks/` 目錄時，script 做這一步。
   git 不保留空的目錄，而沒有 `tasks/` 時，task 的檢查就會停下來。
   用 [Task-1-tmp.md](../templates/forge/Task-1-tmp.md) 與 [task-summary-tmp.md](../templates/forge/task-summary-tmp.md)。
   task 檔與它那一列裡的 `{DATE}`，換成設定的那一天。
   檢查：`AGENTS.md` 給出的 `check_tasks.py` 指令印出 `PASS`。
7. **照 [chore-summary-tmp.md](../templates/forge/chore-summary-tmp.md) 寫 `dashboard/chore-summary.md`。**
   script 做這一步。

   它的一列是 SkillsGestalt 的 chore `keep-english`，也就是 `config.yaml` 的 `keepEnglishChore` 指定的那一個。
   Title 與何時要做和 SkillsGestalt 的 chore 檔一樣。
   Started 是設定的那一天：換掉 `{DATE}`。
   這個 Forge 不做這個 chore 時，拿掉這一列與 `keepEnglishChore` 那一行。
   這個 Forge 有自己的 chore 之前，沒有 `chores/` 目錄。

   有 `--remote` 時，script 也把 [templates/forge/chores/](../templates/forge/chores/) 的三份 template 複製成 `chores/install-forge.md`、`chores/publish-forge.md` 與 `chores/pull-forge.md`。
   它把 `{FORGE}` 換成 Forge 的名稱，`{DATE}` 換成設定的那一天。
   它也在表裡為三個 chore 各加一列。
   它們是這個 Forge 自己的 chore：Forge 有自己的 step 時，就改它們。
   檢查：`AGENTS.md` 給出的 `check_chores.py` 指令印出 `PASS`。
8. **把根目錄做成 Obsidian vault，並寫 VS Code 的檔。**
   script 做這一步。

   把 [templates/forge/obsidian/](../templates/forge/obsidian/) 複製成根目錄的 `.obsidian/`。
   它有這個 vault 的 JSON 檔、theme GitHub Theme 與 plugin Unhide。
   template 的 [README.md](../templates/forge/README.md) 寫出它們的 version、license 與來源。
   git 保存 `.obsidian/`，但不保存 `.obsidian/workspace.json`，因為 Obsidian 每次打開 vault 都會改它。
   然後在 Obsidian 中把根目錄當作 vault 打開一次。
   在這之前，Obsidian 打不開指到這個 Forge 的檔的 `obsidian://` 連結。

   也把 [vscode-settings.json](../templates/forge/vscode-settings.json) 複製成 `.vscode/settings.json`，把 [code-workspace-tmp.json](../templates/forge/code-workspace-tmp.json) 複製成 `<Forge>.code-workspace`，例如 `BookForge.code-workspace`。
   在 `<Forge>.code-workspace` 裡，把 `{GESTALT_PATH}` 換成從 Forge 的根目錄到 SkillsGestalt 根目錄的路徑。
   git 不保存這兩個檔。
   檢查：`.obsidian/` 有 template 的每個檔。
9. **commit `.gitignore`、`.gitattributes`、`config.shared.yaml`、`AGENTS.shared.md`、`.claude/settings.json`、`.obsidian/`、`tasks/` 與 `dashboard/`。**
   你做這一步。
   有 `--remote` 時，也 commit `chores/`。
   用 `{python} {skillGroups.common}/scripts/commit_own.py` commit，如 `AGENTS.md` 所說。
   這一步之前 repository 還沒有 commit，所以每個檔都用 `--file` 給。
   `--file` 接受檔，不接受目錄：`git ls-files --others --exclude-standard` 列出這些檔。
   然後在 `tasks/Task 1.md` 寫下設定完成，改它的狀態，再 commit 一次。
   檢查：`git status` 沒有任何變動。

## Change an Older Workspace

有些 workspace 使用 `common` skill group，但它的 `CLAUDE.md` 是人寫的。
要把這樣的 workspace 改成 Forge，照下面的 step 做。
然後執行 script，或做「Make a Forge」一節的第 3 步，以及第 5 到 9 步。
workspace 可能有自己的 `config.yaml`，而沒有 `config.shared.yaml`。
這時 script 不寫 `config.shared.yaml` 與 `config.local.yaml`，並告訴你先搬 `config.yaml`。

- **把只有這個 workspace 才有的規則，從 `CLAUDE.md` 搬到 `AGENTS.shared.md`。**
  `common` skill group 的 template 已經有的規則不要搬。
  template 有 twin、Markdown 檔、task 與 chore 的規則。
- **用 `git mv` 把 `config.yaml` 改名為 `config.shared.yaml`，再對它做第 2 步。**
  把 [config-forge-tmp.yaml](../templates/config-forge-tmp.yaml) 有、而這個檔沒有的值加上去，例如 `agencies`、`workBranches` 與 `keepEnglishChore`。
  這台電腦的每個路徑寫成 placeholder，例如 `{llmWikiDir}`。
  它的值寫在 `config.local.yaml`。
- **workspace 的某個 chore 和 SkillsGestalt 的 chore 做同樣的工作時，刪掉它的檔。**
  它那一列的 Chore 欄，寫成 SkillsGestalt 那個 chore 的文字名稱。
  它的執行紀錄搬到摘要表的 `## 執行紀錄` 一節，報告搬到 `checkpoints/chores/<name>`。
- **照 [chore-rules.md](../rules/chore-rules.md) 給自己的每個 chore 取名稱。**

## After a Change in SkillsGestalt

Forge 直接讀 SkillsGestalt 原本的位置。
所以 SkillsGestalt 一改，Forge 立刻跟著變。
這樣的改動之後，再執行一次 `AGENTS.md` 的 `gen_config.py`、`check_tasks.py` 與 `check_chores.py` 指令。
