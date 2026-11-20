# Task 138 - 修正 check-skill run 261118.1 找到的 2 個 checker 缺陷

**Status**：
- 完成——2 個 checker 缺陷都修好了，check-skill run 261118.2 驗證通過；twin 裡寫死的連結與 16 處寫死的連結留到之後。

**Goal**：
- 修好 check-skill run 261118.1 找到的 2 個 checker 缺陷（表 1）：字面的 `skill-groups/...` 連結，以及訊息跨行的 stub。
  - 準則的措辭改動先請使用者確認；README 照 When the Skill Is Changed 一起改，twin 照 chinese 更新。
- 以 `/check-skill` 檢查受影響的 skill，報告不再列出這些缺陷。

**Raised**：
- 2026-11-18，[[Task 128]] 的重新檢查（run 261118.1）找到；使用者決定另開 task，讓 Task 128 結案。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 128]] - 修正 check-skill run 261115.4 與沙盒測試找到的 7 個 checker 缺陷 | 在它的重新檢查找到這些缺陷；`scripts_that_are_stubs` 與 `{skillGroups.…}` 連結的解析是它加的。 |

## 1. 背景

[[Task 128]] 修好 check-skill 的 7 個 checker 缺陷之後，以 check-skill run 261118.1 重新檢查 check-skill、compile-skill 與 gen-skill，6 個 check 全做。
那次報告另外列出 3 個新的 checker 缺陷：第 1 個是 Task 128 自己漏改的 README，在 Task 128 修好了；另外 2 個記在本 task，見表 1。
checker 缺陷是 check-skill 自己的問題：它讓 check 漏判或誤判，但不計入任何 skill 的 finding。

## 2. 結論

- 表 1 的 2 個缺陷都照表 2 修好了：準則 2.4 讀新的 `literal_group_links`，判寫死 skill group 根目錄的連結；`scripts_that_are_stubs` 認得跨行的訊息。
- check-skill run 261118.2 以 check 1 與 2 檢查 compile-skill：2.4 把 SKILL.md:64 的寫死連結判成 recommendation，`scripts_that_are_stubs` 是空的，沒有誤判；check 1 全部 ✅。
- 留下的問題：那次的 item 2.1 與 common 裡其他寫死的連結，留給之後照 finding 修；`literal_group_links` 只看 SKILL.md，twin 裡寫死的連結沒有準則判，和 pairing line 一起記在第 7 章。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 提出時的狀態

**表 1：run 261118.1 找到的 checker 缺陷**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | check 1 的 1.16 與 check 2 | 字面寫的 `skill-groups/...` 連結在 SkillsGestalt 解析得到，所以 1.16 通過，check 2 也不判連結目標；但在 common 位於 workspace 外的 Forge，這種連結會斷 | compile-skill SKILL.md:64，以及三份 SKILL-tw.md 第 7 行的 pairing line |
| 2 | `scan_skill.py` 的 `STUB_MARK` | 只認同一行的 `sys.exit("…not written yet")` 或 `raise X("…")`；gen-skill 沒規定 stub 的訊息怎麼寫，訊息跨行的 stub 會被漏掉 | [[Task 128]] 加的 `scripts_that_are_stubs` |

#### 使用者的決定

- 開始修改之前，分兩輪問了使用者 8 個問題，每一題都選建議的做法，見表 2。

**表 2：使用者的決定**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 表 1 第 1 項怎麼判 | 掃描器列出 fact `literal_group_links`，準則 2.4 判 |
| 2 | 它的等級 | recommendation：在這個 workspace 跑得動，只是在 Forge 會斷 |
| 3 | 11 份 SKILL-tw.md 寫死的 pairing line | 不在本 task，記在第 7 章 |
| 4 | 表 1 第 2 項 | 掃描器讀到 `sys.exit` 或 `raise` 的右括號為止，訊息跨行也算；gen-skill 不改 |
| 5 | common 裡 10 個 skill 共 16 處寫死的連結 | 不在本 task 改，等 check-skill 報出來再照 finding 修 |
| 6 | 驗證 | 測試 workspace 對照新舊掃描器，再對 compile-skill 跑 check-skill 的 check 1 與 2 |

#### 修改

- `scan_skill.py` 原本就以 `literal_github_paths` 收集寫死的 `skill-groups` 路徑，但沒有準則讀它；新增的 `literal_group_links` 只列 Markdown 連結，準則 2.4 讀它。
- check 2 開頭那一句原本說這種連結「永遠不是 finding」，改成：它不是路徑類準則的 finding，準則 4 只判它是否寫死群組的根目錄。
- stub 的判斷改成函式 `is_stub`：讀 `sys.exit` 或 `raise` 的括號內容，拿掉相鄰字串之間的引號與空白，再找 not written yet。
- 測試 workspace：新的掃描器把跨行的 `two.py` 認成 stub，不誤判 `real.py`，也列出寫死的連結；舊的只認得一行的 `one.py`，也沒有連結的 fact。
- README 的檢查都通過：`scan_skill.py` 掃 asd-ste、gen-skill、check-skill 與 compile-skill，`literal_group_links` 在 asd-ste 列出 3 處、在 compile-skill 列出第 64 行；中文版以 chinese 的 run 261118.17 與 261118.18 更新，`check_parity.py` 與 `--verify` 都通過；`depends_on.py check` 是 UNCHANGED；md-style 沒有要改的地方。
- CHANGES.md 在 2026-11-18 的最上面加了一筆。

#### 驗證

- 由 subagent 以 check-skill run 261118.2 檢查 compile-skill 的 check 1 與 2，只做 Step 0 到 5。
- check 1 是 ✅；check 2 是 ⚠️，唯一的 item 是 2.1：SKILL.md:64 與中文版第 57 行的 compile SOP 連結寫死 `skill-groups/common`，recommendation，修法是改成 `{skillGroups.common}/...`。
- 上一次 run 261118.1 的 1.1 與 1.2 不見了，[[Task 128]] 的 Step 6 修好了它們。
- 那次也指出：`literal_group_links` 只收 SKILL.md 的連結，SKILL-tw.md:7 這種 twin 裡寫死的連結沒有準則判。
- 使用者決定：commit 並結案；item 2.1 與 twin 的缺陷都留到之後。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 先讀 check-skill 的 [README.md](../skill-groups/common/skills/check-skill/README.md)，照 When the Skill Is Changed 一起改；中文版照 [chinese](../skill-groups/common/skills/chinese/SKILL.md) skill 更新。
- ✅ Step 2 - 修表 1 的缺陷，例如讓 1.16 或 check 2 判出字面的 `skill-groups/...` 連結，或讓 gen-skill 規定 stub 的訊息寫成一行；準則的措辭會影響每個 Forge 的檢查結果，先列出要改的文字請使用者確認。
- ✅ Step 3 - 改完之後，以 `/check-skill` 檢查受影響的 skill，確認這些缺陷不再出現。

## 5. 驗證

- check-skill README 列的檢查都通過：`check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED。
- 再跑一次 `/check-skill`，報告沒有再列出表 1 的缺陷。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 11 份 SKILL-tw.md 的 pairing line 寫死 `skill-groups/...`，例如 asd-ste 的 `本文件為 [SKILL.md](skill-groups/common/skills/asd-ste/SKILL.md) 的繁體中文版。`，在 Forge 會斷；有些 twin 寫成相對的 `[SKILL.md](SKILL.md)`。
  要不要改 chinese skill 的寫法，另外處理。
- common 裡 10 個 skill 的 SKILL.md 共 16 處寫死的連結，留給之後的 check-skill 照 finding 修；compile-skill 的那一處已是 run 261118.2 的 item 2.1。
- `literal_group_links` 只收 SKILL.md 的連結；twin 與其他檔裡寫死的連結只以路徑出現在 `dir_config_shape.hardcoded_paths`，沒有準則判它，和上面的 pairing line 一起處理。

## 7. 日誌

### 2026-11-18

#### 當天摘要

- 提出
  - 提出：[[Task 128]] 的重新檢查（run 261118.1）找到，使用者決定另開 task。
- 改好 2 個缺陷
  - 問了使用者 8 個問題（表 2），改好 2 個缺陷，README 的檢查通過；見第 3 章。
- 結案
  - 結案：check-skill run 261118.2 驗證通過；剩下的寫死連結留到之後；見第 2 章。

#### 當天成果

- 狀態：完成——2 個 checker 缺陷都修好了，check-skill run 261118.2 驗證通過；twin 裡寫死的連結與 16 處寫死的連結留到之後。
