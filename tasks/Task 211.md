# Task 211 - update_dashboard.py：只跑部分 criterion 的 run 不蓋掉整格 check 的舊結果

**Status**：
- 完成——只跑部分 criterion 的 run 不再蓋掉完整 check 的結果：那一格保留完整結果，加註小項；Checked 日期不變；沒有列的 skill 不加列。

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

- `update_dashboard.py` 遇到縮小範圍的 `--result` 時，持有完整 check 結果的那一格保留它，縮小的結果以附註接在後面，例如 `❌ 5 · 1 (4.8: ✅ 0 · 0 2026-12-04)`；之後的完整 check 拿掉附註。
- 沒有完整結果的那一格照舊寫縮小的結果，例如 `(4.8 only)`。
- 一列的 Checked 是它最新一次完整 check 的日期；只有縮小 check 的 run 不會為沒有列的 skill 加一列，只印一句說明。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ `update_dashboard.py` 怎麼合併縮小範圍的結果，`--result` 的格式在 check-skill 的 SKILL.md 與 README 哪裡寫到。

### 收集的資料

- `update_dashboard.py` 的 `main` 用 `results` 的每一格直接取代 `row.cells[n]`，Checked 取所有格子最新的日期；縮小的格子只多一個 `(4.8 only)` 註記。
- check-skill 的 SKILL.md 在 MUST FOLLOW 與 Step 5 說明 dashboard 怎麼合併；README.md 的 change tree 列了 update_dashboard.py；script 沒有 test 檔。
- dashboard 目前只有 asd-ste 的 check 5 是 `(5.6 only, 2026-11-02)`，它沒有完整結果，新規則下照舊。

### 要問使用者的問題

- ✅ 縮小範圍的結果要怎麼寫進那一格、要不要動 Checked 日期、要不要加新的列。

### 使用者的回答

- 那一格有完整結果時保留它，加註小項，寫成 `❌ 5 · 1 (2026-12-03; 4.8: ✅ 0 · 0 2026-12-04)`，只留最新一次小項；之後的完整 check 拿掉附註。
- 沒有完整結果時照舊寫小項結果；Checked 日期不改；沒有列的 skill 不加列，印一句說明。
- 改 check-skill SKILL.md 的 MUST FOLLOW 與 Step 5、dashboard 的圖例，新增 test_update_dashboard.py；twin 用 chinese skill 改。
- 一個 commit 並結案，CHANGES.md 加 entry。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
- ✅ Step 2 - 改 `update_dashboard.py`，新增 `test_update_dashboard.py`，改 check-skill 的 SKILL.md 與 README.md 及其 twin，CHANGES.md 加 entry，結案。

## 5. 驗證

- 對一個 check 4 有 issue 的 skill 只跑 criterion 4.8，dashboard 仍看得出原本的 issue。
  - 結果：在 dashboard 的副本上對 c4 只跑 4.8，那一格變成 `❌ 5 · 1 (4.8: ✅ 0 · 0 2026-12-05)`；playwright-cli 沒有加列；test_update_dashboard.py 6 個 case 全部 PASS。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

- 一份記錄最新結果的表，部分重跑的結果不能取代完整結果；要並列，並讓日期只跟完整結果走。

### 不算知識

—

## 7. 日誌

### 2026-12-03

#### 當天摘要

- 開 task
  - [[Task 139]] 的驗證讓 dashboard 的 check 4 被 4.8 的結果蓋掉，使用者決定還原，並另開本 task 修 `update_dashboard.py`。

#### 當天成果

- 狀態：尚未開始——Task 139 用舊的列還原了 dashboard；還沒收集資料，也還沒改 update_dashboard.py。

### 2026-12-04

#### 當天摘要

- 收集資料與問問題
  - 讀 `update_dashboard.py` 與 check-skill 的 SKILL.md、README.md；問了 8 題。
- 改 `update_dashboard.py`
  - 縮小的 check 不取代完整結果，以附註接在後面；Checked 只跟完整 check 走；只有縮小 check 的 run 不加列。
  - 新增 `test_update_dashboard.py` 6 個 case，全部 PASS；把 script 換回舊的時，5 個 case 會 FAIL。
  - 真實 dashboard 的副本讀回後沒有一列改變，只多了圖例的一句。
- 文件
  - check-skill 的 SKILL.md 與 README.md 跟著改，twin 由 chinese run 261204.47 與 261204.48 改，parity 0 failure。

#### 當天成果

- 狀態：完成——只跑部分 criterion 的 run 不再蓋掉完整 check 的結果：那一格保留完整結果，加註小項；Checked 日期不變；沒有列的 skill 不加列。
- commit：結案是當天唯一一個 task 211 的 commit；commit 只在本機。
- dashboard/skills.md 的圖例在下一次 check-skill run 時才會換成新的句子，因為只有 `update_dashboard.py` 寫它。
