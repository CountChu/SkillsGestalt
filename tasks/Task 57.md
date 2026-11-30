# Task 57 - 擴充 Chore 1：列出已是核准詞的技術用字，並在拼法清單改了之後重查

**Status**：
- 尚未開始——兩件例行的後續併進 [[rerecord-ste-custom]]，不另立 chore；做法還沒決定。

**Goal**：
- [[rerecord-ste-custom]] 列出已經是核准詞、卻仍列在 Technical words 的字：
  - `draft.py recheck` 列出它們，asd-ste 照它的 README 改並通過檢查。
- us-spelling.json 改了之後，[[rerecord-ste-custom]] 看得出要重查哪些 STE 檔。
- [[rerecord-ste-custom]] 的「何時要做」、「怎麼做」與摘要表跟著改。

**Raised**：
- 2026-10-18，檢視哪些 task 適合做成 chore 時提出：Technical words 的清理與拼法清單改了之後的重查，都跟著 STE 檔的重檢一起做最順。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 52]] - ste-custom 一天改好幾次時，集中一次重記 | 寫了 `draft.py recheck`。 |
| [[Task 44]] - 把 rule 收進專案核准詞，STE 檔不再把它列為技術用字 | 四次 Technical words 的清理之一。 |
| [[Task 47]] - 把 phrase 收進專案核准詞，STE 檔不再把它列為技術用字 | 四次 Technical words 的清理之一。 |
| [[Task 49]] - 把 false 與 false alarm 收進專案核准詞 | 四次 Technical words 的清理之一。 |
| [[Task 51]] - 把 update 收進專案核准詞，STE 檔不再把它列為技術用字 | 四次 Technical words 的清理之一。 |
| [[Task 38]] - 為英文文件訂下美式拼法的規則與檢查 | us-spelling.json 與美式拼法的檢查。 |
| [[Task 161.6]] - 整理各 STE 檔的 Technical words 與 ste-custom | 第五次 Technical words 的清理，又是人工做的；它的 recheck 也看不到這行 INFO。 |
| [[Task 168]] - check_parity.py 比對中文版的技術用字與英文版的 Technical words | 中文版的同一類問題，另開 task。 |

## 1. 背景

- Technical words 的清理：[[Task 44]]、[[Task 47]]、[[Task 49]]、[[Task 51]] 都是「某個字收進專案核准詞，再把它從每份 STE 檔與草稿的 Technical words 拿掉」，在三天內做了四次。
  `check_ste.py` 其實會以 `[INFO] technical words the dictionary approves anyway` 說出清單裡已經核准的字，但 `draft.py recheck` 只印 FAIL 與 WARN，所以 [[rerecord-ste-custom]] 跑完也看不到。
- 拼法清單：asd-ste 的 README 寫著 [us-spelling.json](../skill-groups/common/references/us-spelling.json) 加了字，就要重查每份 STE 檔；但 STE 檔的檔頭沒有記錄它的指紋，改了不會報 CHANGED，也就沒有人知道該重查。
- 2026-11-26，[[Task 161.6]] 是第五次這樣的清理：ste-custom.md 收了 66 個字，21 份 STE 檔的 Technical words 以人工拿掉已核准的字；查到時已有約 340 處重複，recheck 跑完照樣看不到。
- 本 task 擴充 [[rerecord-ste-custom]]。

### 白話說明

這裡的英文文件照 STE（一種只用核准詞彙、句子簡短的技術英文）寫，每份 STE 檔會列出它用到、但不在核准詞裡的 Technical words（技術用字）。
本 task 要擴充 Chore 1，它是一個 chore（每次條件成立就要再做一次的例行工作），負責在核准詞改了之後重查所有 STE 檔。
問題一：某個字後來收進核准詞，卻還留在各檔的技術用字裡，檢查程式只印一行提示，重查時看不到，已經靠人工清了五次。
問題二：美式拼法的對照清單改了之後，沒有任何記號提醒要重查哪些 STE 檔。
目前尚未開始，只決定把這兩件事併進 Chore 1、不另開新的 chore，具體做法的三個問題還沒有回答。
下一步請使用者回答這三個問題，再改重查用的 script（自動做檢查的小程式）與 Chore 1 的說明。
一句話：讓例行重查自動指出多餘的技術用字與該重查的檔，不再每次靠人工清理。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

- 2026-11-26，[[Task 161.6]]：`check_ste.py` 對已核准的技術用字只印 `[INFO] technical words the dictionary approves anyway`，不是 WARN 或 FAIL，`draft.py recheck` 也不印 INFO。
  - 161.6 之前，20 份 STE 檔的 Technical words 有約 340 處是字典或 ste-custom.md 已核准的字。
  - 也查到 ste-rules.md 的 House Rule 6 不許「只為了停掉警告而列 technical word」，但沒有檢查看得出這種情形。
- 中文版 `技術用字：` 行的同一類問題，由 [[Task 168]] 處理，不在本 task。

### 要問使用者的問題

- ⬜ `recheck` 怎麼列出已經核准的技術用字：照樣印成 `[INFO]`，或當成要處理的一項；列出之後由 Chore 1 直接從清單拿掉，或另開 task。
- ⬜ us-spelling.json 改了怎麼讓 Chore 1 知道：每份 STE 檔的檔頭加上它的紀錄，像 ste-custom.md 一樣；或由 `recheck` 記下上次用的指紋，另外比對。
- ⬜ 改了之後，Chore 1 的標題與「何時要做」要不要跟著調整。

### 使用者的回答

- 兩件都併進 [[rerecord-ste-custom]]，不另立 chore。
- commit：本 task 的修改前綴 `task 57`。

## 4. 要做的

- ⬜ Step 1 - 決定「要問使用者的問題」三項。
- ⬜ Step 2 - 改 `draft.py recheck`；先讀 asd-ste 的 [README.md](../skill-groups/common/skills/asd-ste/README.md) 的 When the Skill Is Changed，照它改並跑它列出的檢查。
- ⬜ Step 3 - 改 [[rerecord-ste-custom]] 的「何時要做」與「怎麼做」，摘要表跟著改。

## 5. 驗證

- 在 workspace 以外的副本上把一個技術用字收進 ste-custom.md：`recheck` 列出每一份還把它列為技術用字的檔。
- 在副本上改 us-spelling.json：Chore 1「看出該做了」的方法會列出要重查的檔。
- `check_chores.py` 與 `check_tasks.py` 都 PASS。

## 6. 知識

—

## 7. 日誌

### 2026-10-18

#### 當天摘要

- 提出
  - 建立。

#### 當天成果

- 狀態：尚未開始——兩件例行的後續併進 [[rerecord-ste-custom]]，不另立 chore；做法還沒決定。

### 2026-11-26

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 補上 Task 161.6 的發現

- 「收集的資料」記下 [[Task 161.6]] 查到的情形：已核准的技術用字約 340 處，`check_ste.py` 只印 INFO，recheck 看不到。
- 中文版的同一類問題另開 [[Task 168]]。
