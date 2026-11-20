# Task 66 - README 的共用句子換成 STE template 的寫法

**Status**：
- 完成——asd-ste、check-skill 與 gen-skill 的 README 與中文版，共用句子都換成新 template 的寫法

**Goal**：
- asd-ste、check-skill、gen-skill 的 README 中照舊 template 抄的共用句子，都換成新 template 對應的句子：
  - 三份中文版照 chinese skill 跟著改。
  - 每份 README 列的檢查都通過，記錄它的檔案都重記。

**Raised**：
- 2026-10-19，[[Task 32.10]] 以 Step 7 取代 README-tmp 之後，照 [[Task 32]] 的「template 的後續」列出受影響的句子；使用者決定另開本 task，一次改完。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 32.10]] - README-tmp | 取代 README-tmp 之後提出。 |
| [[Task 32]] - 人工審核 STE 草稿，通過後由 asd-ste 取代原檔 | 「template 的後續」的規定；Task 32 完成時，template 的後續中 README 的部分交給本 task。 |
| [[Task 32.11]] - SKILL-tmp | SKILL-tmp 取代之後，SKILL.md 的共用句子交給 [[Task 70]]。 |
| [[Task 70]] - SKILL.md 的共用句子換成 STE template 的寫法 | SKILL.md 的共用句子，和本 task 是同一件事的另一半。 |

## 1. 背景

gen-skill 寫新 skill 的 `README.md` 時，整份抄 [README-tmp.md](../skill-groups/common/templates/README-tmp.md)，所以每份新格式的 README 都有一批和 template 相同的共用句子。
[[Task 32.10]] 把 README-tmp 換成 STE 版，template 的說法改了，已經寫好的 README 還是舊的說法。
`check_parity.py` 只檢查和 template 完全相同的行，所以這些舊句子不會被報出來，也不會再被檢查。

## 2. 結論

- 三份 README 裡舊 template 的共用句子，都換成新 template（STE 版的 README-tmp.md）對應的段落，見表 1；skill 自己的內容沒有動。
- 三份中文版照 chinese skill 改，共用句子照抄 README-tmp-tw.md 的同一行：chinese run 261119.110、261120.1 與 261120.2，都是 INCREMENTAL。
  README 的檔頭以 Markdown 連結記錄 README-tmp.md，`scan_md.py` 認不出它是 template，所以共用句子是依行號手動對照的。
- 檢查：中文版的 `check_parity.py` 與 `diff_md.py --verify` 都是 0 failure；`depends_on.py check` 都是 UNCHANGED；`scan_skill.py`（check-skill run 261119.26 與 261120.1，只跑 script）三份都沒有缺的標題。
  完整的 `/check-skill` 照使用者的決定沒有跑；沒有別的檔記錄這三份 README。
- 留下的問題：`scan_md.py` 只從 `[[…-tmp]]` 找 template，README 這種以 Markdown 連結記錄 template 的檔，共用句子不會自動照抄。
- 來源：「收集的資料」與日誌；commit `c8a4a5a`、`81cc0b9` 與結案的 commit，只在本地。

**表 1：換掉的共用句子**

| Skill | 段落數 | skill 自己的變體 |
| --- | --- | --- |
| check-skill | 10 | `check_parity.py` 多比對 checking-criteria.md，寫成「三次檢查」 |
| asd-ste | 11 | `check_parity.py` 多比對 ste-custom.md；`depends_on.py check` 跑在 SKILL.md 與 README 兩份上；Tracked Dependencies 中間保留「SKILL.md 只宣告 ste-rules.md」，後一句改成「其他檔案」 |
| gen-skill | 11 | 多了「No run reads …」一句 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 受影響的行。
- ✅ 重新盤點：README-tmp 換成 STE 版之後，三份 README 又改過很多次，行號已經不準。

### 收集的資料

- 受影響的行；template 的行號指取代前的 README-tmp.md，也就是 commit `3f62423` 那一版：
  - [asd-ste/README.md](../skill-groups/common/skills/asd-ste/README.md)：18 行，第 13–16、26–29、159、160、182、204、326、327、429、438、445、475 行。
  - [check-skill/README.md](../skill-groups/common/skills/check-skill/README.md)：20 行，第 12–15、24–27、97、98、107、126、181、182、225、229、230、234、235、249 行。
  - [gen-skill/README.md](../skill-groups/common/skills/gen-skill/README.md)：22 行，第 11–14、23–26、93、94、104、123、169、173、174、213、215–217、222、223、236 行。
  - 三份的中文版各有對應的行。
- 牽涉的 template 句子有 22 句：舊 template 第 13–16、25–28、68、70、75、86、110、114、115、147、149–151、156、157、172 行。
- 第 18、63、66 行新舊 template 相同，不必改。
- 重新盤點的結果：舊 template 中、不在新 template 裡的句子有 38 句；三份 README 裡還有 asd-ste 20 行、check-skill 20 行、gen-skill 22 行和它們幾乎相同，中文版各有對應的行。
- 新 template 是 STE 版，句子重新寫過、也拆開了，不能一行對一行替換，要一段一段換成新 template 對應的段落。
- 照新 template 寫的 README，例如 gen-rsdc-app 的，沒有 STE 的檔頭，只用 template 的句子。

### 要問使用者的問題

- ✅ 改的範圍：只換共用句子，或整份對齊新 template。
- ✅ 中文版怎麼改。
- ✅ 要不要跑完整的 `/check-skill`。
- ✅ 順序怎麼排。
- ✅ commit 怎麼分。
- ✅ 要不要加 CHANGES.md 的 entry。

### 使用者的回答

- SKILL-tmp 已由 [[Task 32.11]] 取代；SKILL.md 的共用句子由 [[Task 70]] 處理，不在本 task。
- 只換舊 template 的共用句子，換成新 template 對應的段落，placeholder 填各 skill 自己的值；skill 自己的內容不動。
- 中文版照 chinese skill 改，共用句子照抄 README-tmp-tw.md。
- 不跑完整的 `/check-skill`，只跑 `scan_skill.py` 與 README 列的其他檢查。
- 先改 check-skill 給使用者看，OK 再改 asd-ste 與 gen-skill。
- 每個 skill 一個 commit；不加 CHANGES.md 的 entry，因為只改措辭、不改做法。

## 4. 要做的

- ✅ Step 1 - check-skill 的 README：把舊 template 的共用句子換成新 template 對應的段落；README-tw.md 照 chinese skill 改，共用句子照抄 README-tmp-tw.md；跑 README 列的檢查（完整的 `/check-skill` 除外）與 `scan_skill.py`，重記記錄它的檔；commit，給使用者看。
- ✅ Step 2 - 使用者看過之後，照同樣的做法改 asd-ste 的 README，一個 commit。
- ✅ Step 3 - 照同樣的做法改 gen-skill 的 README，一個 commit。

## 5. 驗證

- 三對中英對照 `check_parity.py` 0 failure，`diff_md.py --verify` PASS。
- 三份 README 的 `depends_on.py check` 都是 UNCHANGED；check-skill 的 `scan_skill.py` 沒有新的問題。

## 6. 知識

—

## 7. 日誌

### 2026-10-19

#### 當天摘要

- 提出
  - 建立。
  - SKILL-tmp 已由 [[Task 32.11]] 取代，SKILL.md 的共用句子另開 [[Task 70]]；[[Task 32]] 完成時，README 的部分交給本 task。

#### 當天成果

- 狀態：尚未開始——2026-10-19 記下：README-tmp 換成 STE 版之後，asd-ste、check-skill、gen-skill 的 README 與中文版還有 60 行照舊範本抄的共用句子。
- 受影響的行記在「收集的資料」。

### 2026-11-19

#### 當天摘要

- 開始
  - 重新盤點三份 README 的共用句子，結果寫在「收集的資料」。
  - 分兩輪問了使用者 6 個問題；「要做的」改成 3 個 step，狀態改成進行中。
- Step 1：check-skill
  - README.md 的 10 處換成新 template 對應的段落。
  - README-tw.md 照 chinese run 261119.110 改，共用句子照抄 README-tmp-tw.md。
  - parity、verify、depends_on 與 `scan_skill.py`（check-skill run 261119.26）都通過。

#### 當天成果

- 狀態：進行中——check-skill 的 README 改好，等使用者看過再改 asd-ste 與 gen-skill
- check-skill 的 README 與中文版換好共用句子，commit `81cc0b9`，只在本地。

### 2026-11-20

#### 當天摘要

- Step 2 與 Step 3：asd-ste 與 gen-skill
  - 使用者看過 check-skill 的改法，決定照做。
  - 兩份 README.md 各 11 處換成新 template 對應的段落；中文版照 chinese run 261120.1 與 261120.2 改。
  - parity、verify、depends_on 與 `scan_skill.py`（check-skill run 261120.1）都通過。
- 結案
  - 3 個 step 都做完，本 task 完成。

#### 當天成果

- 狀態：完成——asd-ste、check-skill 與 gen-skill 的 README 與中文版，共用句子都換成新 template 的寫法
- 三份 README 與中文版都不再有舊 template 的共用句子；見「結論」的表 1。
- commit 是結案的這一個，只在本地。
