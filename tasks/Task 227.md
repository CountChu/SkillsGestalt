# Task 227 - 更新 task 的「知識」格式：依 topic 分 section、sub item、steps 與 code block

**Status**：
- 完成——task-rules.md 寫了「6. 知識」的新格式，check_tasks.py 的規則 31 擋未完成 task 的舊格式，Task 54 已搬，CHANGES.md 一則讓 Forge 搬自己的；write-topic 的實際驗證，使用者決定不做。

**Goal**：
- task 的「6. 知識」照新的格式寫，規則、template、檢查與 write-topic 都一致。
  - 每個新 topic 一個 `#### <題名>` section，不再寫「- 題名：」那行；「適合併進現有 topic」也依 topic 分 section。
  - section 裡依主題分組，用 sub item：「；」連接的子句拆成 sub item，「來源」一個來源一個 sub item。
  - 操作的 step 寫成編號 steps，指令放在 code block，結果與注意是 block 後面的 sub item；不用表格寫 step。
  - 事實用表格，解釋用文字。
  - SkillsGestalt 的 `tasks/` 裡未完成的 task 搬成新格式；每個 Forge 由 follow-gestalt 搬它自己的（CHANGES.md 一則）。

**Raised**：
- 2026-12-10，一個 Forge 的 Task 49.1 照這個格式改了「6. 知識」，使用者要把它變成規則

**Depends on**：
- —

**Related**：
- —

## 1. 背景

- task-rules.md 的「`6. 知識`」一節只說用三個 `###` section，在「適合寫成新 topic」給新 topic 的題名、內容與來源；沒有說每個 topic 怎麼分、內容怎麼排。
  - template Task-tmp.md 與 forge/Task-1-tmp.md 的「6. 知識」只有三個 `###` 與 `—`。
  - 現有的 task 用「- 題名：<題名>。」開頭，內容是它底下的子項，一個 topic 常有很多平行的長句。
- 一個 Forge 的 Task 49.1 在 2026-12-10 照使用者的要求一步一步改成新格式，這幾個 commit 是範例：
  - `d0874c0941d`：每個新 topic 一個 `####` section，拿掉「- 題名：」，子項移到最外層。
  - `180552107bc`：section 裡依主題分組，用 sub item；「來源」一個來源一個 sub item。
  - `994a68a4834`：step 的表格改成有 sub item 的編號 steps。
  - `8329d9be655`：steps 的指令改成 code block；BMC 的標 `sh`，RM CLI 不標，Windows 的標 `powershell`。
- 「事實用表格、解釋用文字」目前只是使用者對那個 Forge 的一個偏好，沒有寫進 task-rules.md。
- 遇到的限制：commit 的 hook 依 md-style.md 不允許行尾 2 個空格，連 code block 裡也不行；要保留行尾空格的內容，只能在 block 下面說明。

### 白話說明

每個 task 的最後有一章「知識」，記下之後值得寫成筆記的東西。
現在的寫法是一個筆記主題一個項目，底下堆很多長句，主題一多就很難找，也看不出結構。
一個 Forge 的一個 task 試了新寫法：每個主題一個小標題，內容依主題分組，操作的 step 編號，指令放在可以直接複製的區塊裡。
這個 task 要把這個寫法變成所有 task 的規則，讓 template、檢查程式與把知識寫成筆記的 skill 都跟著改，也把還沒完成的 task 搬過去。
一句話：把「知識」一章改成依主題分小標題、分組、step 編號的寫法，並讓所有 task 都照著寫。

## 2. 結論

- task-rules.md 與中文版的「`6. 知識`」：每個 topic 一個 `#### <Title>` section，依主題分組用 sub item，程序寫成編號的 steps 與 code block，寫進 topic 之後第一項標 ✅（Step 1）。
- check_tasks.py 的規則 31：尚未開始、進行中或等待中的 task，項目不在 `####` section 裡就 FAIL；test_check_tasks.py 64 / 64（Step 3）。
- 不改的：兩個 template（`—` 在新格式裡也對）與 write-topic（不讀 task 檔）（Step 2、Step 4）。
- SkillsGestalt 的 Task 54 搬成新格式；那個 Forge 的 Task 47、49、49.6 由它的 follow-gestalt 照 CHANGES.md 2026-12-10 那一則搬（Step 5）。
- 留下的問題：write-topic 的 `test_gate.py` 有 1 個 case 在 HEAD 就 FAIL，它的 README 的依賴紀錄沒有重記。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ write-topic skill 怎麼讀「6. 知識」：有沒有依賴「- 題名：」那行。
- ✅ check_tasks.py 與 check_tasks.md 有哪些檢查碰到「6. 知識」，例如 rule 29 的 ✅ 與連結、rule 17 的 keep-English。
- ✅ 「6. 知識」裡的 `####` 會不會和「7. 日誌」的 `####` topic 檢查衝突。
- ✅ SkillsGestalt 與那個 Forge 未完成的 task 中，「6. 知識」不是 `—` 的有幾個。
- ✅ task-rules-tw.md 與 chinese skill 的 SKILL-tw.md 裡提到「題名」的地方。

### 收集的資料

- write-topic 不讀 task 檔：題名與內容都從 prompt 來，`gate.py` 只檢查題名的字元，所以 Step 4 不必改它。
- check_tasks.py 碰到「6. 知識」的只有 rule 29：`- ✅` 開頭的項目要有連結；rule 16 只管章名。
- rule 21 只看 `## 7. 日誌` 之後的 day section，rule 27 只擋 `####` 標題裡的日期：「6. 知識」裡的 `####` 不會被它們誤判。
- 未完成、而且「6. 知識」不是 `—` 的 task（表 1）。
- task-rules-tw.md、Task-tmp.md 與 forge/Task-1-tmp.md 都沒有「題名」兩個字；task-rules.md 的「`6. 知識`」一節寫的是 title。

**表 1：未完成、有「6. 知識」內容的 task**

| Repository | 未完成的 task | 有內容的 | 哪幾個 |
| --- | --- | --- | --- |
| SkillsGestalt | 14 | 1 | Task 54 |
| 那個 Forge | 17 | 6 | Task 32、34、47、49、49.1（已是新格式）、49.6 |

### 要問使用者的問題

- ✅ 已寫進 topic、標 ✅ 的項目，在新格式裡 ✅ 與連結放在哪：`####` 標題，還是 section 裡的一項。
- ✅ check_tasks.py 對舊格式報 FAIL 還是 warning。
- ✅ 「事實用表格、解釋用文字」寫成 MUST，還是建議。
- ✅ 「適合併進現有 topic」的 section 怎麼寫。
- ✅ 那個 Forge 未完成的 task 由誰搬。
- ✅ steps 的形狀要不要寫成規則。
- ✅ code block 要不要標語言。
- ✅ 每個 Step 各 commit 一次，還是全部做完才 commit。

### 使用者的回答

- ✅ 與連結：放在 `#### <題名>` section 的第一項，`- ✅ 已寫進 [[<題名>]]`；rule 29 不必改。
- 舊格式：未完成的 task 報 FAIL，已完成的不查。
- 「事實用表格、解釋用文字」：寫成建議。
- 「適合併進現有 topic」：`#### <現有題名>`，第一項 `- 併進 [[<題名>]]`，寫進去之後改成 `- ✅ 已併進 [[<題名>]]`。
- 那個 Forge：本 task 只搬 SkillsGestalt 的；CHANGES.md 寫一則，每個 Forge 由 follow-gestalt 搬自己的，用自己的 task 編號 commit。
- steps：照 Task 49.1 寫成規則，粗體的 steps 標題行、`N. 動作：在哪裡。`、code block、`結果：` 與 `注意：` 的 sub item，不加檢查。
- code block：知道 shell 就標語言，例如 `sh`、`powershell`；沒有語言的 CLI 不標。
- commit：每個 Step commit 一次；做的時候照這些答案，不再問。

## 4. 要做的

- ✅ Step 1 - 改 task-rules.md 的「`6. 知識`」一節，並用 chinese skill 改 task-rules-tw.md。
  - 加了 8 條：新 topic 與併進的 `####` section、項目都在 `####` 裡（check_tasks.md 規則 31）、分組與 sub item、steps、code block 的行尾空格、事實用表格的建議、寫進 topic 後的第一項；✅ 的規則改成第一項。
  - 中文版經 chinese 的 run 261210.1，parity 與 `--verify` 0 failure。
- ✅ Step 2 - 改 Task-tmp.md 與 forge/Task-1-tmp.md 的「6. 知識」：不改。
  - 兩個 template 的三個 `###` section 都只有 `—`，在新格式裡也對；加說明的 comment 會留在每個新的 task 裡，格式只寫在 task-rules.md。
- ✅ Step 3 - check_tasks.py 加新格式的檢查：未完成的 task，「適合寫成新 topic」與「適合併進現有 topic」裡在第一個 `####` 之前有項目就 FAIL；更新 check_tasks.md 與中文版、test_check_tasks.py。
  - 規則 31：也擋 `## 6. 知識` 在三個 `###` section 之前的項目，因為 SkillsGestalt 的 Task 54 就是這樣寫的；每個 section 只報一則。
  - test_check_tasks.py 加 4 個 case；規則 29 的 2 個 case 改成新格式，因為它們把 `- ✅` 直接放在 `## 6. 知識` 下；64 / 64 通過。
  - check_tasks-tw.md 經 chinese 的 run 261210.2，parity 與 `--verify` 0 failure。
  - 在那個 Forge 試跑：規則 31 報 Task 47、49、49.6。
  - Task 54 的搬移（Step 5）和這個 Step 一起 commit：規則 31 進了 working tree 之後，hook 的規則 10 會用它檢查 index，Task 54 沒搬就 commit 不了。
- ✅ Step 4 - write-topic：它不讀 task 檔，不必改程式；確認它的 README 與 SKILL.md 沒有提到舊格式。
  - README 只引用 task-rules.md 的「新 topic 的標題不用的字元」，這條沒變；clean-checkpoints 的 README 以 `depends_on.py record --target` 重記 task-rules.md。
  - write-topic 的 README 沒有重記：改它會讓 hook 的規則 12 跑 write-topic 的 test，而 `test_gate.py` 的「rule 2 correct: a title with spaces」在 HEAD 就 FAIL，和本 task 無關；它的依賴紀錄 stale 只是規則 8 的 WARN。
- ✅ Step 5 - 把 SkillsGestalt 的 Task 54 搬成新格式；CHANGES.md 寫一則「Forge 要做」。
  - ✅ Task 54：三個 `###` section，`#### 閒置時自動跑用得到的工具`，項目分成範圍、工具與來源。
  - ✅ CHANGES.md：2026-12-10 一則，和規則 31 一起 commit，因為 hook 的規則 3 要求會讓 Forge 做事的改動在同一個 commit 寫 CHANGES.md。

## 5. 驗證

- SkillsGestalt 的 check_tasks 是 PASS，test_check_tasks.py 全部通過。
- 用 write-topic 把一個新格式的 topic 寫成筆記，題名、內容與來源都對：使用者決定不做，直接標完成。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-10

#### 當天摘要

- 開 task
  - 一個 Forge 的 Task 49.1 改了「6. 知識」的格式，使用者要把它寫成所有 task 的規則。
- 收集資料與問題
  - 讀了 write-topic、check_tasks 的規則 21、27、29 與 Task 49.1，數了兩個 repo 未完成、有知識的 task（表 1）。
  - 問了使用者 8 個問題；那個 Forge 的 task 改由它的 follow-gestalt 搬。
- 做 Step 1–5
  - task-rules.md 與中文版寫新格式（chinese 的 run 261210.1）。
  - check_tasks.py 加規則 31，check_tasks.md 與中文版（chinese 的 run 261210.2）、test_check_tasks.py 跟著改。
  - Task 54 搬成新格式；CHANGES.md 寫一則；clean-checkpoints 的 README 重記 task-rules.md。
- 標完成
  - 使用者決定不做 write-topic 的實際驗證，直接標完成。

#### 當天成果

- 狀態：完成——task-rules.md 寫了「6. 知識」的新格式，check_tasks.py 的規則 31 擋未完成 task 的舊格式，Task 54 已搬，CHANGES.md 一則讓 Forge 搬自己的；write-topic 的實際驗證，使用者決定不做。
- commit：`5025808`（開 task）、`7215331`（Step 1）、`e1bb26a`（Step 3–5）。
- 留下的問題：write-topic 的 `test_gate.py` 在 HEAD 有 1 個 case FAIL。