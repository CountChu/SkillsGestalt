# Task 100.1 - 把很少用的 skill 搬到 skill-groups/archived

**Status**：
- 完成——6 個 skill 搬到 `skill-groups/archived/skills/`，report-my-chats 的空殼移到垃圾桶，發佈時排除 `skill-groups/archived/`。

**Goal**：
- 把 [[Task 100]] 表 3 決定封存的 skill 搬到 `skill-groups/archived/skills/<name>/`，搬過去的 skill 不能執行，只是保存。
  - 提到這些 skill 的地方跟著改，發佈時不發佈 `skill-groups/archived/`。
  - CHANGES.md 加一筆，讓 Forge 跟上。

**Raised**：
- 2026-11-06，[[Task 100]] 盤點很少用的 skill，使用者決定封存其中 7 個，搬過去的 skill 不能執行，只是保存。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 100]] - 決定 skill 執行中的資料該寫進 checkpoints 還是 temp | 本 task 的上層；封存的決定寫在它的表 3。 |
| [[Task 78]] - 把 SkillsGestalt 公開到 GitHub，排除 checkpoints 與公司內部資訊 | 定下發佈時排除 `skill-groups/external/`。 |
| [[Task 97]] - 讓 SkillsGestalt 同時適用於 VS Code Copilot 與 Claude Code | Copilot 找 skill 的位置；InvestForge 的 workspace 檔仍列著 `skill-groups/external/skills`，經 CHANGES.md 處理。 |

## 1. 背景

- [[Task 100]] 的表 3 列出封存的決定與證據：`database\skill-tokens` 的執行紀錄、兩個 vault 的報告資料夾，以及別的 skill 有沒有用它。
- 封存的 skill 不必跟著 [[Task 100]] 改成新的 checkpoint 與 `handoff` 做法。

## 2. 結論

- report-logs、report-week、report-skills、notify-week、synch-two-mds 從 `common`、eli5 從 `external` 搬到 `skill-groups/archived/skills/`；`common` 剩 22 個 skill。
- report-my-chats 只剩 git 不追蹤的 `scripts\__pycache__\`，沒有 SKILL.md，移到垃圾桶，不搬。
- 新增 `skill-groups/archived/README.md` 說明這裡的 skill 不能執行；`skill-groups/external/README.md` 說明 `external` 的用途，`skillGroups.external` 照舊保留。
- [publish_snapshot.py](../skill-groups/common/scripts/publish_snapshot.py) 的 `EXCLUDED` 與 `PRIVATE_PATH` 加上 `skill-groups/archived`，[publish-gestalt](../chores/publish-gestalt.md) 的三處跟著改，因為 eli5 的原作者與授權不明。
- compile-skill 與中文版的例子換成 chinese 與 reformat-md；glossary.md 與中文版、`config.example.yaml` 拿掉「例如 eli5」；CHANGES.md 加一筆。
- add-tags 與 del-tags 的 Step 2 照使用者的決定先不動：vault 裡舊的 report-logs 報告還在。
- 「驗證」一章沒有記下各項的結果。
- 來源：Status、「收集的資料」的「改好之後」與「已決定」、「驗證」與日誌；commit 是以 `task 100.1:` 開頭的 1 個，rebase 前後各一份：`bee405e`（只在本地的 tag `archive/m1-261110-pull`）與 `4cb99a7`（只在本地的 tag `archive/m1-261110-1`）。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 改好之後

- **搬到 `skill-groups/archived/skills/`**：report-logs、report-week、report-skills、notify-week、synch-two-mds 從 `common` 搬過來，eli5 從 `external` 搬過來。
- **report-my-chats**：只剩 git 不追蹤的 `scripts\__pycache__\`，沒有 SKILL.md，移到垃圾桶，不搬。
- **`skill-groups/archived/README.md`**：說明這裡的 skill 不在 `skillGroups` 裡，不能執行；要再用時搬回 skill group，再跑 check-skill。
- **`skill-groups/external/README.md`**：eli5 搬走之後 `external` 沒有 skill，`skillGroups.external` 照舊保留；這個檔說明它的用途，也讓 git 留著這個目錄。
- **發佈**：[publish_snapshot.py](../skill-groups/common/scripts/publish_snapshot.py) 的 `EXCLUDED` 與 `PRIVATE_PATH` 加上 `skill-groups/archived`；[publish-gestalt](../chores/publish-gestalt.md) 的三處跟著改。
- **compile-skill 的例子**：[SKILL.md](../skill-groups/archived/skills/compile-skill/SKILL.md) 與中文版的 report-skills 換成 chinese，report-logs 換成 reformat-md。
- **eli5 的例子**：[glossary.md](../skill-groups/common/references/glossary.md) 與中文版、[config.example.yaml](../config.shared.yaml) 拿掉「例如 eli5」。
- **CHANGES.md** 加一筆，讓 Forge 跟上。

#### 已決定

使用者回答了 8 個問題：

1. **封存哪些**：report-skills、report-logs、report-week、notify-week、synch-two-mds、eli5、report-my-chats。
2. **note 與 tag 一族、write-topic、check-wiki-doc 不封存**。
3. **怎麼進行**：開本 task，當場做。
4. **add-tags 與 del-tags 的 Step 2 先不動**：vault 裡舊的 report-logs 報告還在，Step 2 仍改得到。
5. **結構**：`skill-groups/archived/skills/<name>/`。
6. **`skillGroups.external` 保留**。
7. **`skill-groups/archived/` 整個不發佈**：eli5 的原作者與授權不明。
8. **compile-skill 的例子換成 chinese 與 reformat-md**；report-my-chats 移到垃圾桶。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

—

## 5. 驗證

- `skill-groups/common/skills/` 剩 22 個 skill，`skill-groups/archived/skills/` 有 6 個。
- `git grep` 在 `skill-groups/common` 找不到這 6 個 skill 的名稱，只剩 add-tags 與 del-tags 提到的 `{wikiDir}\report-logs\` 報告路徑。
- `check_parity.py`：compile-skill 的 SKILL.md、glossary.md 各和中文版比對。

## 6. 知識

—

## 7. 日誌

### 2026-11-06

#### 當天摘要

- 提出與結案
  - 提出並完成：6 個 skill 搬到 `skill-groups/archived/skills/`，report-my-chats 移到垃圾桶。
- 改表格的引用
  - [[Task 100]] 的表格重新編號，封存的決定從表 5 改為表 3，本檔的兩處引用跟著改。

#### 當天成果

- 狀態：完成——6 個 skill 搬到 `skill-groups/archived/skills/`，report-my-chats 的空殼移到垃圾桶，發佈時排除 `skill-groups/archived/`。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；1 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——6 個 skill 搬到 `skill-groups/archived/skills/`，report-my-chats 的空殼移到垃圾桶，發佈時排除 `skill-groups/archived/`。
