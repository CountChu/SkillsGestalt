# Task 148 - 把 5 個 tag skill 搬到 skill-groups/archived

**Status**：
- 完成——add-tags、add-tags-note、del-tags、write-note-tags 與 set-tag-status 搬到 `skill-groups/archived/skills/`

**Goal**：
- 5 個 tag skill 不再是可執行的 skill：
  - 它們的目錄在 `skill-groups/archived/skills/`，`AGENTS.md` 的 skill 表沒有它們。
  - `common` 裡沒有檔把它們當成一起改的 skill。
  - Skills Dashboard 沒有它們的列。

**Raised**：
- 2026-11-19，[[Task 24]] 的 Step 19 要使用者決定表 2 的 entry 時，使用者決定把這 5 個 skill 封存。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 24]] - 把其餘 skill 改成 SKILL.md 與 README.md 的新格式 | 它表 2 的 14 個 entry 屬於這 5 個 skill，本 task 之後標成不處理。 |
| [[Task 100.1]] - 把很少用的 skill 搬到 skill-groups/archived | 同樣的封存做法；當時決定 note 與 tag 一族不封存。 |

## 1. 背景

- [[Task 24]] 把這 5 個 skill 改成了新格式，它們在表 2 留下 14 個 entry。
- 使用者看了和 tag 有關的 7 個 skill 之後，決定封存其中 5 個；write-note 與 write-note-new-files 照舊留在 `common`，它們仍讀 `database/tags.yaml`。
- [[Task 100.1]] 定下封存的做法：搬到 `skill-groups/archived/skills/<name>/`，這個目錄不在 `skillGroups` 裡，也不發佈。

## 2. 結論

- 5 個 skill 搬到 `skill-groups/archived/skills/`，`gen_config.py` 重寫了 `AGENTS.md` 的 skill 表。
- write-note 與 write-note-new-files 的 README.md 不再把 add-tags-note、write-note-tags 列成一起改的 skill。
- `skill-groups/archived/README.md` 連到本 task，Skills Dashboard 刪掉 5 列。
- [[Task 24]] 表 1 的 5 列標成已封存，表 2 的 14 個 entry 標成不處理。
- 它們在 `checkpoints/` 與 `database/skill-runs/` 的執行紀錄不動。
- [CHANGES.md](../skill-groups/common/CHANGES.md) 記一筆。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 哪些檔提到這 5 個 skill。

### 收集的資料

- `common` 之中只有 write-note 與 write-note-new-files 的 README.md 在 When the Skill Is Changed 提到 add-tags-note 與 write-note-tags；其餘是 [[Task 24]]、舊 task 的紀錄與 CHANGES.md。

### 要問使用者的問題

- ✅ 記在哪個 task、[[Task 24]] 的表 1 與表 2、其他 README、Skills Dashboard、archived 的 README、CHANGES.md 與執行紀錄怎麼處理。

### 使用者的回答

- 開新 task，當場做。
- [[Task 24]] 表 2 的 14 個 entry 標成「封存，不處理」；表 1 的 5 列留著，標成已封存。
- write-note 與 write-note-new-files 的 README.md 拿掉那兩個 skill。
- Skills Dashboard 刪掉 5 列。
- `skill-groups/archived/README.md` 加上本 task 的連結。
- CHANGES.md 記一筆。
- 執行紀錄不動。

## 4. 要做的

- ✅ Step 1 - 搬 5 個 skill，跑 `gen_config.py`，改兩份 README、archived 的 README、Skills Dashboard、[[Task 24]] 與 CHANGES.md

## 5. 驗證

- `skill-groups/common/skills/` 沒有這 5 個目錄，`skill-groups/archived/skills/` 有 11 個 skill。
- `git grep` 在 `skill-groups/common` 與 `AGENTS.md` 找不到這 5 個名稱，只剩 CHANGES.md。
- 兩份 README.md 的 `depends_on.py check` 都是 UNCHANGED。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-19

#### 當天摘要

- 封存
  - 5 個 skill 以 `git mv` 搬到 `skill-groups/archived/skills/`；`gen_config.py` 重寫 `AGENTS.md` 的 skill 表。
  - write-note 與 write-note-new-files 的 README.md 拿掉這些 skill。
  - `skill-groups/archived/README.md` 連到本 task；Skills Dashboard 刪掉 5 列，剩 19 列。
  - [[Task 24]] 表 1 的 5 列標成已封存，表 2 的 14 個 entry 標成不處理。

#### 當天成果

- 狀態：完成——add-tags、add-tags-note、del-tags、write-note-tags 與 set-tag-status 搬到 `skill-groups/archived/skills/`
- add-tags、add-tags-note、del-tags、write-note-tags 與 set-tag-status 在 `skill-groups/archived/skills/`，不再出現在 `AGENTS.md` 的 skill 表與 Skills Dashboard。
- commit `bf9c448`，只在本地。
