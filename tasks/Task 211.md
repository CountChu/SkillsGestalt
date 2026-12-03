# Task 211 - update_dashboard.py：只跑部分 criterion 的 run 不蓋掉整格 check 的舊結果

**Status**：
- 尚未開始——Task 139 用舊的列還原了 dashboard；還沒收集資料，也還沒改 update_dashboard.py。

**Goal**：
- 只跑部分 criterion 的 check-skill run，不讓 Skills Dashboard 看起來像之前完整 check 找到的問題已經不見。
  - 決定 `update_dashboard.py` 遇到縮小範圍的 `--result` 時怎麼寫那一格：例如保留舊的結果、只加註這次 criterion 的結果，或不改這一格。
  - 也決定縮小範圍的 run 要不要改 Checked 日期、要不要為沒有列的 skill 加一列。

**Raised**：
- 2026-12-03，Task 139 的驗證對 20 個 skill 只跑 criterion 4.8，update_dashboard.py 把每個 skill 的整格 check 4 換成 4.8 only，之前完整 check 4 找到的問題在 dashboard 上看不見了

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 139]] - check-skill 找出跨 skill 的 term 撞名 | 它的驗證 run 261202.6 只跑 criterion 4.8，讓這個缺陷出現。 |

## 1. 背景

- check-skill 的 Step 5 對每個被檢查的 skill 跑 `update_dashboard.py`；縮小到某些 criterion 的 check 用 `--result <check>:<issues>:<recommendations>:<criteria>`。
- 現在它用縮小範圍的結果取代整格，並在格子標上 criterion，例如 `✅ 0 · 0 (4.8 only)`；Checked 日期改成這次，其他格子因此都加上自己的舊日期。
- check-skill run 261202.6 對 20 個 skill 只跑 criterion 4.8：c4 的 check 4 從 ❌ 5 · 1 變成 ✅ 0 · 0 (4.8 only)，compile-skill 從 ❌ 4 · 2 變成 ✅ 0 · 0，external 也多了沒檢查過的 playwright-cli 一列。
- 這些改動被 [[Task 206]] 的 commit `10632f2b` 一起 commit；[[Task 139]] 用 `10632f2b` 之前的列還原了這 18 個 skill，並拿掉 playwright-cli 一列。

### 白話說明

Skills Dashboard 是一張表，記錄每個 skill 每一項檢查最新的結果。
只檢查某一小項時，寫表的程式會把那一項整格換成小項的結果，之前整項檢查找到的問題就從表上消失了，雖然問題其實還在。
這個 task 要決定只檢查小項時，表上那一格該怎麼寫，再改那支程式。
一句話：只檢查一小項時，不讓表上看起來問題都修好了。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ `update_dashboard.py` 怎麼合併縮小範圍的結果，`--result` 的格式在 check-skill 的 SKILL.md 與 README 哪裡寫到。

### 收集的資料

—

### 要問使用者的問題

- ⬜ 縮小範圍的結果要怎麼寫進那一格、要不要動 Checked 日期、要不要加新的列。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 收集資料，問完「要問使用者的問題」。

## 5. 驗證

- 對一個 check 4 有 issue 的 skill 只跑 criterion 4.8，dashboard 仍看得出原本的 issue。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-03

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 開 task

- [[Task 139]] 的驗證讓 dashboard 的 check 4 被 4.8 的結果蓋掉，使用者決定還原，並另開本 task 修 `update_dashboard.py`。
