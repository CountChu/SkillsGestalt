# Task 188 - 每個 task 都要有白話說明：把一個 Forge 的規則改成所有 agency 共用

**Status**：
- 完成——task-rules.md、Task-tmp.md 與 check_tasks.py 的規則 30 要求未完成的 task 有 `### 白話說明`；SkillsGestalt 的 19 個未完成 task 都補上了，CHANGES.md 請各 Forge 照著補。

**Goal**：
- 將來每個 agency 的每個 task 都有 `### 白話說明`，由 SkillsGestalt 的共用檔訂這條規則。
  - 規則寫進共用的 task 規則與 task template，不再只是那個 Forge 的 `AGENTS.shared.md` 的一條。
  - `check_tasks.py` 檢查得出缺少白話說明的 task。
  - 各 Forge 經由 CHANGES.md 與 follow-gestalt 跟上，那個 Forge 拿掉自己那條規則。

**Raised**：
- 2026-11-30，一個 Forge 的使用者要求：將來所有的 task 都要有白話說明，交由 SkillsGestalt 處理。

**Depends on**：
- —

**Related**：

- —

## 1. 背景

- 那個 Forge 的 `AGENTS.shared.md` 的「Tasks of This Agency」有這條規則（2026-10-31 它的 commit `1a799439c85` 加的，它的 Task 9）：
  - task 可以在 `1. 背景` 的最後加一節 `### 白話說明`，寫給不懂這個領域的讀者。
  - 用白話說發生了什麼、進行得怎樣、接下來做什麼，最後用一句話總結。
  - 每個 term 第一次出現時解釋（例如：BMC 是主機板上管開關機、監控的小電腦）。
  - 只加在複雜的 task，或要交給別人接手的 task；使用者要求解釋一個 task 時，寫在這裡。
- 使用者在 2026-11-30 改成：將來所有的 task 都要有白話說明，而且由 SkillsGestalt 處理，所以這條規則要從那個 Forge 搬到 common。
- 現況：
  - SkillsGestalt 的 `task-rules.md`、`Task-tmp.md`、`AGENTS-tmp.md` 與 `check_tasks.py` 都沒有提到白話說明。
  - SkillsGestalt 的 270 個 task 都沒有 `### 白話說明`。
  - 那個 Forge 的 61 個 task 裡，21 個有 `### 白話說明`；另有 Task 9 與 Task 29 只提到這個詞。

### 白話說明

每個 task（一件要做的工作的記錄檔）都會寫很多專門的詞，不懂這個領域的人很難看懂。
有一個 Forge（使用 SkillsGestalt 共用檔的另一個工作區）已經有一條規則：複雜的 task 在背景最後加一段白話說明。
使用者要把它改成所有工作區共用，而且每個還沒完成的 task 都要有。
規則、新 task 的 template（開新 task 時照著填的空白格式）和檢查程式都已經改好，檢查程式會擋下沒有白話說明的未完成 task。
SkillsGestalt 19 個未完成的 task 也都補上了白話說明；其他工作區會從共用的更新清單知道要照著補。
一句話：每個還沒完成的 task 都有一段外行人也看得懂的說明，檢查程式確保不會漏掉。

## 2. 結論

- `task-rules.md` 與 twin：`1. 背景` 的最後一節是 `### 白話說明`，最後一行以 `一句話：` 開頭；開 task 時寫，`2. 結論` 改變時也改它。
- `Task-tmp.md` 多了這一節與 `{PLAIN_EXPLANATION}`、`{ONE_SENTENCE}`，新的 task 沒填時規則 25 報 FAIL。
- `check_tasks.py` 的規則 30：尚未開始或進行中的 task 沒有這一節、這一節是空的，或最後一行不以 `一句話：` 開頭，就 FAIL；`check_tasks.md` 與 twin 寫了它。
- SkillsGestalt 的 19 個未完成 task 都補上白話說明；18 個由三個 subagent 寫，每個 6 個，各自以規則 17 與 30 檢查過。
- CHANGES.md 的 2026-11-30 一則：Forge 補上未完成 task 的白話說明；那個 Forge 拿掉自己那條規則，還要補 8 個。

**表 1：測試與檢查的結果**

| 檢查 | 結果 |
| --- | --- |
| `test_check_tasks.py` | 52 / 52，多了規則 30 的 4 個 case |
| `test_new_task.py` | 7 / 7 |
| 規則 30 對 SkillsGestalt | 補之前列出 19 個，補之後 0 個 |
| 規則 30 對那個 Forge | 列出還沒有白話說明的 8 個，已有的 9 個都通過 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 其他 agency（`agencies` 裡的每一個）有沒有類似白話說明的規則或段落。
- ✅ 那個 Forge 那 21 個白話說明的寫法：放在哪裡、多長、怎麼解釋 term，可以當範例。
- ✅ `Task-tmp.md` 與 `new_task.py` 要怎麼加一節 `### 白話說明` 的 placeholder，rule 25 會不會因此要求填它。
- ✅ `check_tasks.py` 能檢查到什麼程度：只檢查有沒有這一節，還是也檢查最後一句總結。

### 收集的資料

- 其他 agency：SkillsGestalt 的文件提到好幾個 Forge，這台電腦只有那個 Forge，其他的看不到。
  SkillsGestalt 只有 check-skill 的 review page 有類似的「白話解釋」（[[Task 151]]），是 entry 的 `plain` 欄位，固定四段，和 task 無關。
- 那個 Forge 的 21 個白話說明都是 `## 1. 背景` 最後的 `### 白話說明`，見表 2。
  - 短的 4 到 7 行，一行一句，依序說發生了什麼、結果、下一步，最後一行以「一句話：」開頭。
  - 長的有粗體小標，例如「背景」「當年的 bug」「這個 task」「我查到的事」，再用清單說明。
  - term 第一次出現時在括號裡解釋，例如「PSB（Platform Secure Boot，開機時檢查 BIOS 有沒有正確簽章的安全功能）」。

**表 2：那個 Forge 的白話說明的長度**

| 長度 | Task | 數量 |
| --- | --- | --- |
| 1 到 7 行 | 11、14、21、21.1、28、32、34、35 | 8 |
| 10 到 24 行 | 6.3、15、22、22.1、22.2、22.3、29.1 | 7 |
| 36 到 69 行 | 26、29.2、29.3、29.4、29.5、29.6 | 6 |

- `Task-tmp.md` 的 `## 1. 背景` 只有 `{BACKGROUND}`；在它下面加 `### 白話說明` 與一個新的 placeholder，例如 `{PLAIN_EXPLANATION}`，`new_task.py` 就照樣寫進新的 task。
  rule 25 讀 `Task-tmp.md` 裡每個大括號的文字當 placeholder，所以新的 task 沒填白話說明時，rule 25 會 FAIL，不必另外改 rule 25。
- `check_tasks.py`：rule 16 只看 `##` 的七章，`###` 不影響它；要檢查每個 task 都有 `### 白話說明`，要加一條新規則。
  檢查「最後一行以『一句話：』開頭」也做得到，但不能檢查內容是不是白話。

### 要問使用者的問題

- ✅ 「將來所有的 task」是只管新開的 task，還是也要補上已經有的 task（SkillsGestalt 270 個、那個 Forge 39 個）。
- ✅ 已經完成（✅）的 task 要不要補。
- ✅ 白話說明還是放在 `1. 背景` 的最後，還是改成一個獨立的段落。
- ✅ 白話說明要隨 task 進展更新（例如每天、或 Status 改變時），還是開 task 時寫一次就好。
- ✅ `check_tasks.py` 缺少白話說明時要 FAIL，還是只提醒。

### 使用者的回答

- 範圍：新開的 task 與還沒完成的 task（⬜、🔄）；完成（✅）與取消（⊘）的不補。
  SkillsGestalt 有 19 個未完成的 task；那個 Forge 有 17 個，其中 8 個還沒有白話說明。
- 位置：照那個 Forge 的寫法，放在 `1. 背景` 最後的 `### 白話說明`。
- 時機：開 task 時寫；`2. 結論` 改變時更新。
- 檢查：`check_tasks.py` 對未完成而缺少白話說明的 task 報 FAIL。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」，再寫之後的 step。
- ✅ Step 2 - `task-rules.md` 的 `1. 背景` 一節加上白話說明的規則，twin 經 chinese 跟著改。
- ✅ Step 3 - `Task-tmp.md` 的 `1. 背景` 最後加 `### 白話說明` 與 `{PLAIN_EXPLANATION}`；跑 `test_new_task.py`。
- ✅ Step 4 - `check_tasks.py` 加一條規則：未完成的 task 在 `1. 背景` 有內容不空的 `### 白話說明`；`check_tasks.md` 與 twin、`test_check_tasks.py` 跟著改。
- ✅ Step 5 - 補 SkillsGestalt 19 個未完成的 task 的白話說明。
- ✅ Step 6 - CHANGES.md 加一則：Forge 補上未完成的 task 的白話說明，那個 Forge 拿掉 `AGENTS.shared.md` 自己那條規則。
- ✅ Step 7 - 跑 `check_tasks.py` 與各 test，以 `task 188: ` commit。

## 5. 驗證

- 用 `new_task.py` 開的新 task 有 `### 白話說明` 一節。
- `task-rules.md` 寫了這條規則，`check_tasks.py` 對缺少白話說明的 task 照使用者決定的方式報告。
- CHANGES.md 有一個 entry；那個 Forge 做完 follow-gestalt 後，`AGENTS.shared.md` 沒有自己那條規則，`check_tasks.py` PASS。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-30

#### 當天摘要

- 開 task
  - 一個 Forge 的使用者要求每個 task 都要有白話說明，並交由 SkillsGestalt 處理。
- Step 1 收集資料與問使用者
  - 收集了那個 Forge 的 21 個白話說明與 SkillsGestalt 的 template、規則 25 與 `check_tasks.py`；使用者答了 4 題。
- Step 2 到 4 規則、template 與檢查
  - 改了 `task-rules.md`、`Task-tmp.md`、`check_tasks.py` 與兩份 rule doc；twin 經 chinese 的 run 261130.2 與 261130.3。
- Step 5 到 7 補寫、CHANGES.md 與 commit
  - 三個 subagent 補了 18 個白話說明，本 task 的自己寫；CHANGES.md 加一則。

#### 當天成果

- 狀態：完成——task-rules.md、Task-tmp.md 與 check_tasks.py 的規則 30 要求未完成的 task 有 `### 白話說明`；SkillsGestalt 的 19 個未完成 task 都補上了，CHANGES.md 請各 Forge 照著補。
