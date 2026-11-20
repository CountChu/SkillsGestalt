# Task 155 - 摘要表的「尚未完成的」也列出近兩天完成的 task

**Status**：
- 完成——表 2 保留完成或取消的 task 兩天，放在主題子表的最後；check_tasks.py 接受這些列，超過兩天給 WARN

**Goal**：
- 摘要表「2. 尚未完成的」的各張子表，在最後幾列列出近兩天完成或取消的 task：
  - 近兩天是今天與昨天，依 task 檔日誌最後一天的日期。
  - 依主題放進子表；那個主題的子表不在了，就重新建。
  - 每次改摘要表時，拿掉超過兩天的列。
- [task-rules.md](../skill-groups/common/rules/task-rules.md) 與中文版寫明這條規則；`check_tasks.py` 接受這些列，對超過兩天的列給 WARN。

**Raised**：
- 2026-11-20，使用者要「尚未完成的」一節也列出近兩天完成的 task。

**Depends on**：
- [[Task 154]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 66]] - README 的共用句子換成 STE template 的寫法 | 它結案時表 2.3 空了而拿掉；依新規則，它所屬的子表要重新建 |

## 1. 背景

- 摘要表的「2. 尚未完成的」由表 2.1 到表 2.6 組成，只列 ⬜ 與 🔄 的 task；一個 task 完成或取消，就從表 2 拿掉，只留在表 3。
- 使用者要在表 2 也看得到近兩天完成或取消的 task。
- [[Task 154]] 正在改 task-rules.md 與 `check_tasks.py`，本 task 也要改這兩個檔，所以等它完成。

## 2. 結論

- [task-rules.md](../skill-groups/common/rules/task-rules.md) 與中文版：
  - task 完成或取消時，從表 1 拿掉它的列，在表 2 把它的列移到它的子表最後。
  - 表 2 保留它兩天：日誌最後一個日期 section 的那一天，以及下一天；之後每次改摘要表時拿掉。
  - 那個主題的子表不在時重新建；尚未完成的 task 的 sub task 仍然放在那個 task 的正下方。
- [check_tasks.py](../skill-groups/common/scripts/check_tasks.py) 的第 18 項接受子表最後的 ✅ 與 ⊘ 列，順序照表 3，並對日誌最後一天早於昨天的列給 WARN。
- 摘要表的表 2 加上 17 個近兩天完成的 task，見表 1；重建了表 2.3「skill 的格式與 template」，後面的子表依序重新編號。
- CHANGES.md 加了一筆：Forge 不必改檔，現在的摘要表照樣 PASS。
- 驗證：完成的列放在尚未完成的前面時 FAIL；放一個 2026-11-15 完成的 task 時 WARN、仍然 PASS。
- 來源：「收集的資料」與日誌；commit `d28a4b5` 與結案的 commit，只在本地。

**表 1：放進表 2 的近兩天完成的 task**

| 子表 | Task |
| --- | --- |
| 2.1 check-skill 的 checker 缺陷與準則 | 129、137、145、151、152 |
| 2.3 skill 的格式與 template（重建） | 24、66、143、148、149 |
| 2.4 imp-app 與 RSDC | 136.1（放在進行中的 136 下面）、146 |
| 2.5 task 與發佈的 script | 147、150、150.1、150.2、154，以及本 task |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 近兩天完成或取消的 task，以及它們各自屬於哪個主題。
- ✅ `check_tasks.py` 比對表 2 的程式：它現在只接受 ⬜ 與 🔄 的列，要改哪裡。
- ✅ task-rules.md 中寫表 2 的規則，要改哪幾條。

### 收集的資料

- 近兩天完成的 task 有 17 個，沒有取消的；分到子表的結果見「結論」的表 1。
  - [[Task 136.1]] 是進行中的 [[Task 136]] 的 sub task，照 sub task 的規則放在 136 的正下方。
  - [[Task 150]]、[[Task 150.1]] 與 [[Task 150.2]] 都完成了，整組放在子表最後。
  - 「skill 的格式與 template」那張子表在 [[Task 66]] 結案時拿掉了，要重新建。
- `check_tasks.py` 以 `open_rows()` 從表 3 算出表 2 應有的列，只取 ⬜ 與 🔄；要加上表 2 裡出現的 ✅ 與 ⊘ 列，並讓它們排在子表最後。
- task-rules.md 要改的有 3 處：「沒有 task 時沒有表」、完成或取消時從表 2 拿掉的那一句，以及新的「保留兩天」規則。
- clean-checkpoints 的 script 讀摘要表時只取 ⬜ 與 🔄 的列，不受影響。

### 要問使用者的問題

- ✅ 近兩天完成的 task 放在哪裡。
- ✅ 近兩天怎麼算。
- ✅ 取消的 task 也列嗎。
- ✅ 完成的 task 放在哪張子表。
- ✅ 超過兩天的列什麼時候拿掉，`check_tasks.py` 要不要檢查。
- ✅ 和 [[Task 154]] 怎麼排。

### 使用者的回答

- 放在所屬子表的最後幾列。
- 今天與昨天，依 task 檔日誌最後一天的日期。
- 取消的也列。
- 照主題放；那個主題的子表不在了，就重新建。
- 每次改摘要表時拿掉超過兩天的列；`check_tasks.py` 對超過兩天的列只給 WARN，不給 FAIL，因為隔天什麼都沒改也會失敗。
- 等 [[Task 154]] commit 之後再做。

## 4. 要做的

- ✅ Step 1 - 收集「要收集的資料」，再寫清楚 Step 2 之後的做法。
- ✅ Step 2 - `check_tasks.py`：表 2 接受子表最後的 ✅ 與 ⊘ 列，超過兩天給 WARN；改開頭的說明。
- ✅ Step 3 - 摘要表：把近兩天完成的 task 放進子表最後，重建「skill 的格式與 template」。
- ✅ Step 4 - task-rules.md 與中文版寫明規則；跑 `check_ste.py`、`check_parity.py`；重記記錄 task-rules.md 的 README；CHANGES.md 加一筆。

## 5. 驗證

- 摘要表的表 2 有近兩天完成或取消的 task，在所屬子表的最後幾列。
  結果：17 個都放好了，見「結論」的表 1。
- `check_tasks.py` PASS；把一列的日期改成三天前，它給 WARN。
  結果：23 項都是 PASS；在副本放一個 2026-11-15 完成的 task 時給 WARN、仍然 PASS；把完成的列放到尚未完成的前面時 FAIL。

## 6. 知識

—

## 7. 日誌

### 2026-11-20

#### 當天摘要

- 提出
  - 使用者要「尚未完成的」也列出近兩天完成的 task；分兩輪問了 6 個問題。
  - 等 [[Task 154]] 改完 task-rules.md 與 `check_tasks.py`。
- Step 1 到 Step 4
  - [[Task 154]] 完成之後開始；收集的資料寫在「收集的資料」。
  - `check_tasks.py`、摘要表、task-rules.md 與中文版照規劃改好，中文版照 chinese run 261120.12 改。
  - chinese 的 `diff_md.py` 判 FULL，因為中文版先改了才跑；以 `git diff` 確認中英兩份改的位置相同。
- 結案
  - 驗證寫在「驗證」；本 task 完成，它的列照新的規則留在表 2.5 的最後。

#### 當天成果

- 狀態：完成——表 2 保留完成或取消的 task 兩天，放在主題子表的最後；check_tasks.py 接受這些列，超過兩天給 WARN
- 表 2 列出近兩天完成的 17 個 task 與本 task；規則、檢查與 CHANGES.md 都寫好。
- commit `d28a4b5` 與結案的 commit，只在本地。
