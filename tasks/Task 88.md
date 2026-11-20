# Task 88 - 讓別的 agency 能自己接上 SkillsGestalt

**Status**：
- 完成——2026-10-31 三個 sub task 都完成：Forge 用的設定 template、接上的指南 forge-setup.md，以及 CHANGES.md 與 chore follow-gestalt。

**Goal**：
- 新的 Forge 能自己接上 SkillsGestalt，不必靠人帶。
  - Forge 用的 `config.yaml` template（[[Task 88.1]]）。
  - 照著做就能接上的指南 forge-setup.md（[[Task 88.2]]）。
  - 改了會影響 Forge 的東西時，Forge 知道要做什麼（[[Task 88.3]]）。

**Raised**：
- 2026-10-31，使用者問 SkillsGestalt 現在的架構是否已經能被別的 agency 引用；InvestForge 已經在用，但新的 Forge 要靠人帶才接得上。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 81]] - glossary：Agency、Gestalt 與 Forge | glossary 的 agency、Gestalt 與 Forge。 |
| [[Task 84]] - 由 CLAUDE-tmp.md 與 CLAUDE-local.md 產生 CLAUDE.md | Forge 接上時要用的機制。 |
| [[Task 85]] - 讓 Forge 像使用 skill 一樣使用本 agency 的 chore，以 {agencies.X} 定位 | Forge 接上時要用的機制。 |
| [[Task 86]] - chore 改用名稱，不用編號，和 skill 一樣 | Forge 接上時要用的機制。 |
| [[Task 87]] - chore 不放自己的程式，只呼叫 skill group 裡的 | Forge 接上時要用的機制。 |

## 1. 背景

- InvestForge 已經實際使用 SkillsGestalt：`skillGroups.common` 指向本 repo 的 `.github/common`，CLAUDE.md 由 `CLAUDE-local.md` 與 template 產生，keep-English 稽核透過 `agencies` 做 [[keep-english]]；`gen_claude_md.py --check` 與 `check_chores.py` 都是 PASS。
- 但怎麼接上，散在 [[Task 82]] 到 [[Task 87]]、[chore-rules.md](../skill-groups/common/rules/chore-rules.md) 與 [CLAUDE-tmp.md](../skill-groups/common/templates/AGENTS-tmp.md) 裡，README 的 Getting Started 只講本 repo 自己。
- `config.example.yaml` 是本 repo 自己的例子，沒有 Forge 會用到的 `agencies`，也沒說明每個鍵。
- Forge 直接讀本 repo 的工作目錄，本 repo 一改，Forge 立刻跟著變；[[Task 86]] 改了 `check_chores.py`，InvestForge 就有一陣子 FAIL，靠手動通知 Task 13 @ InvestForge 的 session 才修好。

其他關係：

- BookMaster 改成新的機制，在 BookMaster 自己的 tasks 做；它可以當指南的第一個試用者。
- GitHub 上的公開版還停在 `258940e`，之後的機制都還沒發佈；發佈照 [[publish-gestalt]]，由使用者決定時機。

## 2. 結論

- 三個 sub task 都完成：
  - [[Task 88.1]] 寫好 Forge 用的 [config-forge-tmp.yaml](../skill-groups/common/templates/config-forge-tmp.yaml)。
  - [[Task 88.2]] 寫好 [forge-setup.md](../skill-groups/common/references/forge-setup.md) 與中文版，照它在暫用資料夾從零接上，三個檢查都 PASS。
  - [[Task 88.3]] 會影響 Forge 的改動記在 [CHANGES.md](../skill-groups/common/CHANGES.md)，Forge 以 chore [[follow-gestalt]] 處理。
- 本 task 自己只建立了 task 與三個 sub task，其他的改動都在 sub task 裡。
- BookMaster 改成新的機制，在 BookMaster 自己的 tasks 做；GitHub 上的公開版何時發佈由使用者決定。
- 來源：Status、「要做的」、「驗證」、「其他關係」與日誌；commit 是以 `task 88:` 開頭的 1 個，`94caadd`（只在本地的 tag `archive/m1-261031-1`）。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 各 agency 的情況

- InvestForge：照新的機制，CLAUDE.md 與 chore 的檢查都 PASS，沒有 `chores/`。
- BookMaster：`config.yaml` 指向本 repo，但 CLAUDE.md 仍是手寫的舊版，沒有 `CLAUDE-local.md`，也沒有 `chores/`。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

依編號順序做；[[Task 88.2]] 依賴 [[Task 88.1]]，[[Task 88.3]] 可以單獨做。

- [[Task 88.1]] ✅ Forge 用的 config.yaml template
- [[Task 88.2]] ✅ 接上 SkillsGestalt 的指南 forge-setup.md
- [[Task 88.3]] ✅ 改了會影響 Forge 的東西時怎麼通知

## 5. 驗證

- 三個 sub task 都完成。
- 照指南，在一個新的暫用資料夾從零接上本 repo：`gen_claude_md.py --check`、`check_tasks.py` 與 `check_chores.py` 都是 PASS。

## 6. 知識

—

## 7. 日誌

### 2026-10-31

#### 當天摘要

- 提出與拆成 sub task
  - 建立 task 與三個 sub task：Forge 的設定範本、接上的指南、改動的通知方式。
- Task 88.1 完成
  - [[Task 88.1]] 完成，本 task 改成進行中。
- Task 88.2 完成
  - [[Task 88.2]] 完成：`forge-setup.md` 與中文版。
- Task 88.3 完成與結案
  - [[Task 88.3]] 完成：`CHANGES.md` 與 [[follow-gestalt]]；本 task 完成。
- 改連結
  - [[Task 91]] 把 chore `publish-github` 改名為 `publish-gestalt`：本檔的連結跟著改，意思不變。

#### 當天成果

- 狀態：完成——2026-10-31 三個 sub task 都完成：Forge 用的設定範本、接上的指南 forge-setup.md，以及 CHANGES.md 與 chore follow-gestalt。

### 2026-11-02

#### 當天摘要

- 改連結
  - 連結的目標從 `CLAUDE-local.md`、`CLAUDE-tmp.md`、`gen_claude_md.py` 改成改名後的 `AGENTS-local.md`、`AGENTS-tmp.md`、`gen_agents_md.py`，字句沒有改（[[Task 97.2]]）。
  - 連結的目標路徑從 `../.github/` 改成 `../skill-groups/`，字句沒有改（[[Task 97.7]]）。

#### 當天成果

- 狀態：完成——2026-10-31 三個 sub task 都完成：Forge 用的設定範本、接上的指南 forge-setup.md，以及 CHANGES.md 與 chore follow-gestalt。
