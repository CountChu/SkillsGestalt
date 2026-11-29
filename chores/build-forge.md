# build-forge - 建立一個新的 Forge

**Status**：使用中——問清楚名稱、位置與要不要 remote，以 `setup_forge.py` 建好 Forge，寫 `AGENTS.shared.md`，所有檢查 PASS 之後 commit；有 remote 時，第一次發佈交給新 Forge 的 publish-forge。
**Started**：2026-11-25，使用者要一個做法，從 SkillsGestalt 建一個全新的 Forge；現有的 skill 都做不到，由 [[Task 166]] 建立。
**When**：使用者要建立一個新的 Forge 時
**Private**：只有 SkillsGestalt 做——Forge 由 SkillsGestalt 建立，Forge 不建 Forge；remote 建在使用者的 GitHub 帳號下。

## 1. 目的

一個 Forge 是使用 SkillsGestalt 的 `common` skill group 的 agency，[forge-setup.md](../skill-groups/common/references/forge-setup.md) 寫了建立它的每一步。
[setup_forge.py](../skill-groups/common/scripts/setup_forge.py) 做其中不必判斷的部分；本 chore 把整件事串起來：問使用者要的值、需要時建 remote、跑 script、寫只有人能寫的 `AGENTS.shared.md`、commit，直到 forge-setup.md 每一步的檢查都通過。

## 2. 何時要做

使用者說要建一個新的 Forge 時。
已經有的 workspace 要變成 Forge 時，照 forge-setup.md 的「Change an Older Workspace」做，不做本 chore。

## 3. 怎麼做

以下的 `<Forge>` 是新 Forge 的名稱，例如 `BookForge`；`<root>` 是它的根目錄；`<work>` 是這台的 work branch。

### 準備

1. 問使用者，答完才往下做：
   - `<Forge>` 的名稱：英文字母與數字，通常以 `Forge` 結尾。
   - `<root>`：預設是在 SkillsGestalt 旁邊、名稱為 `<Forge>` 的目錄；兩個根目錄並排時，連結比較短。
   - `<work>`：預設是 SkillsGestalt 的 `workBranch`。
   - `llmWikiDir`：Forge 的 LLM wiki，知識庫 skill 寫筆記的 vault，預設是 `<root>`。
   - 要不要 remote：要的話，以 `gh repo create` 在 GitHub 建一個 private repository，名稱預設是 `<Forge>`。
   - 這個 Forge 自己的規則，寫進 `AGENTS.shared.md`；沒有的話，只寫一節 `## Settings of This Agency`。
   - 有 remote 時，快照不能含有的名稱，寫進 `publish-keywords.local.txt`。
2. `<root>` 已經存在、而且不是空的目錄時停下來，告訴使用者：本 chore 只建新的 Forge。

### 步驟

1. 要 remote 時，先給使用者看要執行的指令：`gh repo create <GitHub 帳號>/<Forge> --private`，使用者同意之後才執行。
   `<GitHub 帳號>` 是 `gh api user --jq .login` 印出的帳號。
   它印出 repository 的 URL；建好的 repository 是空的。
2. 從 SkillsGestalt 的根目錄跑 `python {skillGroups.common}/scripts/setup_forge.py <root> --work-branch <work> --llm-wiki-dir <llmWikiDir>`；要 remote 時再加 `--remote <URL>`。
   它建好根目錄與 git repository、`config.shared.yaml`、`config.local.yaml`、`.gitignore`、`.venv`、`.claude/settings.json`、`tasks/Task 1.md`、兩張摘要表與 `.obsidian/`；有 remote 時也加 remote、設 `no_push`、寫 `publish:`、關鍵字檔與三個 chore。
   第一次跑時沒有 `AGENTS.shared.md`，所以它列出「step 4: write AGENTS.shared.md」，以 `1` 結束。
3. 照第 1 步「準備」的回答，在 `<root>` 寫 `AGENTS.shared.md`，照 forge-setup.md 第 4 步的格式；有 remote 時，也把名稱寫進 `publish-keywords.local.txt`。
4. 再跑一次第 2 步的指令：它跑 `gen_config.py`，產生 `config.yaml`、`AGENTS.md` 與 `CLAUDE.md`，再做每一步的檢查。
   每一項都要是 `[PASS]`，「left to do」只剩 step 9；有 `[FAIL]` 就照它印出的原因修好，再跑一次。
5. 在 `<root>` 照 script 印出的 step 9 commit：`git add` 它列出的檔，commit 以 `task 1: ` 開頭。
   `AGENTS.md`、`CLAUDE.md`、`config.yaml`、`config.local.yaml` 與關鍵字檔不進 git。
6. 在 `<root>/tasks/Task 1.md` 寫下設定完成：Status 改成完成，日誌記下這次建立；摘要表跟著改，跑 `check_tasks.py`，PASS 之後再 commit 一次。
7. 有 remote 時，告訴使用者：第一次發佈照新 Forge 的 `chores/publish-forge.md` 做，在新 Forge 的 session 裡做；遠端是空的，所以不必加 `--orphan`。
8. 在 SkillsGestalt 的摘要表 `## 執行紀錄` 的 `### build-forge` 下記一筆：`<Forge>`、`<root>`、有沒有 remote 與它的 URL、Task 1 的 commit；摘要表的「上次執行」改成當天。
   commit 以 `chore build-forge: ` 開頭。

## 4. 驗證

- 從 SkillsGestalt 的根目錄跑 `python {skillGroups.common}/scripts/setup_forge.py <root> --check`（有 remote 時加 `--remote <URL>`）：每一項都是 `[PASS]`。
- 在 `<root>` 跑 `git status`：沒有任何變動；`git ls-files` 沒有 `AGENTS.md`、`CLAUDE.md` 與 `config.yaml`。
- 有 remote 時：`git config branch.<work>.pushRemote` 是 `no_push`，`gh repo view <GitHub 帳號>/<Forge> --json visibility` 是 `PRIVATE`。

## 5. 與其他 task、chore 的關係

- [[Task 166]]：建立本 chore，並讓 `setup_forge.py --remote` 給新 Forge 三個 chore。
- [[Task 164]]：寫了 `setup_forge.py`。
- install-forge、publish-forge、pull-forge：新 Forge 有 remote 時，`setup_forge.py` 從 template 給它的三個 chore；第一次發佈照它的 publish-forge。
