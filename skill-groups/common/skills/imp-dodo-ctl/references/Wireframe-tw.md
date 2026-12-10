# DodoCtl — Wireframe

DodoCtl 頁面的元素清單，讀自瀏覽器中執行中的頁面，而不是照著標記寫出來的。

掃描於 2026-10-07，使用桌面 app 的瀏覽器窗格，讀取頁面 script 執行完畢後的 live DOM。
頁面在那天下午改為樹狀結構，並在傍晚拿掉了檔案切換器；底下每一個狀態，都是在第二次變更之後、寫下之前重新到達過的。
當晚稍後，狀態移到了 Run 的後面，成功的執行也開始把它的 `Pass` 往下帶。
為此，各列、各執行狀態與兩個新狀態（N、O）都重新到達過，用的是一個較小的探測檔。
不含狀態的那些狀態——各種展開、未提供、循環——維持傍晚那次掃描所讀到的樣子。
當晚最後，一次執行開始依 server 現在回報的進度，邊跑邊更新它底下的東西。
為此，各執行狀態、位在執行底下的 target，以及狀態 N、O 與 P 都重新到達過，用的探測檔裡的任務彼此相依、會 sleep、會中途失敗，也會對第二個檔案呼叫 `doit`。
在這些之前，對卡片清單的那次掃描，是 2026-09-16 以 headless Chromium 進行的。

2026-12-04，app 變成 DodoCtl，在每個 workspace 以各自的名稱組裝，頁面也又從自己的位址取得檔案。
標題與狀態 A、B、C 在 InvForgeCtl 上重新讀過，它掛在 AppDock 的 `/inv-forge-ctl/`：`?file=..%2FInv%2Ftask.py` 得到 `InvForgeCtl — task.py` 與那個檔案的樹。
以下的 `{title}` 是 app config 的 `title`：在那裡是 `InvForgeCtl`。
同一晚稍後，任務開始會被它的前置任務擋下；Run anyway 按鈕、`Blocked` 狀態與狀態 Q、R，是在閒置埠上的一個探測 app 讀的，它的探測檔有彼此要求的任務。

## How each state was reached

- **真實檔案上列出的樹、Expand all 與 Collapse all** — 一個跑在閒置埠上的探測宿主，設定的是 workspace 自己的 `dodo.py` 與 `task.py`。
  在它上面只列出與展開樹，什麼都沒有執行。
- **所有會執行的東西，以及 file 參數** — 同一份程式碼跑在另一個閒置埠上，只設定了為掃描而寫的探測用 dodo 檔；另有一個 Express 宿主把同一個 handler 掛在 `/ctl/` 底下。
- 沒有啟動這個 workspace 的任何任務。
  它們每一個都會做真正的事——爬取、報告、儀表板上傳——而 `task_test` 會開啟一個應用程式並跑八組 pytest suite。
- 探測用 dodo 檔帶有一些任務，它們唯一的 action 就是它們全部的工作——一道命令、一道會失敗的命令、一個 callable、一個會等待輸入的、一個會印出標記的——旁邊還有一個有兩個 action 的任務、一個有一個相依與一個 action 的任務，以及一個唯一的 action 對第二個探測檔呼叫 `doit` 的任務。
  其他任務會 sleep、混合各種 action、相依於一個設定未提供的任務、一次呼叫 `doit` 啟動兩個任務並對一個未設定的檔案呼叫 `doit`，以及彼此相依。
  每個 verdict 都由真正的執行產生，而不是被斷言出來。
- 各執行狀態是由頁面中的一段 script 等狀態穩定後才讀取的，因為立刻 dump 會與串流競速。
- 被拒絕的 request 無法從頁面自己的控制項到達，因為它們只會組出合法的 request。
  它是以一個 server 會拒絕的 index 呼叫頁面的執行路徑而到達的。

## 1 Page frame

- **[Page]** `body` — 單欄，沒有外層包裹元素，內容從標題往下流。
- **[Text]** `h1` — 標題。
  在 script 改寫它之前是靜態文字 `DodoCtl`。
  見 2。
- **[Panel]** `div.tree-tools#treeTools` — 樹上方的兩個按鈕，在樹繪出之前都是 `disabled`：
  - **[Button]** `button#expandAll` — `Expand all`。
  - **[Button]** `button#collapseAll` — `Collapse all`。
- **[Panel]** `div.task-tree#taskTree` — 樹。
  在第一個回應之前持有文字 `Loading tasks...`，之後是一個裝著最上層節點的 `ul.tree`。
  見 3。

## 2 Heading

- **[Text]** `h1` — 依位址指名的設定中的檔案，否則依第一個設定中的檔案，改寫為 `{title} — {basename}`：是 `InvForgeCtl — day.py`，不是 `InvForgeCtl — ../Inv/day.py`。
  頁面的 `title` 同時變成 `{title}`。
- 頁面沒有檔案切換器，也完全沒有連結。
  其他設定中的檔案，只在樹包含了它的某個任務之處顯示，作為該節點的檔案前綴（3）。

## 3 Tree node

- **[List]** `ul.tree` — 樹的一層。
  巢狀的 `ul.tree` 會縮排，並在左緣帶一條導引線。
  於執行期建出；標記本身一個也沒宣告。
- **[Panel]** `li.tree-node` — 一個節點，class 為 `node-task` 或 `node-action`；不能執行的任務葉節點另帶 `node-muted`，是其任務唯一子節點且不能展開的 action 另帶 `node-sole`。
  它的子元素依序為：`div.node-row`；接著，在能執行的節點上，`div.output-area` 與 `div.input-row`；再接著，在能展開的節點上，`ul.tree`，節點收合時為 `hidden`。
- **[Button]** `button.toggle` — 收合時為 `▸`，展開時為 `▾`，帶 `aria-expanded`。
  只出現在能展開的節點上；其他節點在同一位置放 `span.toggle-spacer`，讓標籤對齊。
- **[Text]** `span.node-label` — 這個節點是什麼：
  - **[Text]** `span.node-badge` — `dep`，在相依上。
  - **[Text]** `span.node-file` — `{basename} ›`，在來自頁面檔案以外之檔案的任務上，例如 `sub.py ›`。
  - **[Text]** `span.node-name` — 去掉 `task_` 前綴後的任務名稱。
  - **[Text]** `span.action-index` — action 在其任務中的位置，從 1 起算。
  - **[Text]** `span.action-text` — action：帶 `action-cmd` 時是原樣的命令；帶 `action-python` 時是 callable 的名稱加上 `()`。
    放不下時以刪節號截短；它的 `title` 帶有完整文字。
  - **[Text]** `span.node-note` — `not offered` 或 `cycle`，在不能執行的葉節點上。
- **[Button]** `button.btn-run` — `Run`。
  其 run target 執行期間為 `disabled`。
- **[Text]** `div.task-status` — verdict，緊接在 Run 之後。
  見 5。
- **[Button]** `button.btn-force` — `Run anyway`，只在任務節點上，緊接在狀態之後。
  除了其 run target 是 `Blocked` 的期間之外都是 `hidden`；它啟動被前置任務擋下的那次執行。
- **[Button]** `button.output-toggle` — `Log`。
  切換該節點日誌的展開與收合。
- **[Panel]** `div.output-area` — 日誌，帶有 `visible` 之前隱藏。
  見 4。
- **[Panel]** `div.input-row` — 帶有 `visible` 之前隱藏。
  在整個執行期間顯示，在啟動它的 run target 的每個節點上，而不只是在任務要求輸入時。
  位在某次執行底下的 target 從不顯示它，其輸入經由那次執行起始的節點送出。
- **[Input]** 輸入列的 `input` — placeholder 為 `Press Enter to send input...`。
  按 Enter 送出，並清空欄位。
- **[Button]** 輸入列自己的按鈕 — `Send`。
  效果與 Enter 相同。

每一種節點，逐元素拆開：

| Node | Row | Opens to | Run starts |
|---|---|---|---|
| 最上層任務 | 切換鈕、名稱、Run、狀態、`Blocked` 時的 Run anyway、Log | 它的相依，然後是它的 actions | 整個任務 |
| 相依 | 切換鈕、`dep`、來自其他檔案時的檔案前綴、名稱、Run、狀態、`Blocked` 時的 Run anyway、Log | 同上 | 整個任務，在它自己的檔案裡 |
| 被呼叫的任務 | 切換鈕、來自其他檔案時的檔案前綴、名稱、Run、狀態、`Blocked` 時的 Run anyway、Log | 同上 | 整個任務，在它自己的檔案裡 |
| action | 是 `doit` 呼叫時為切換鈕，否則為 spacer；index、文字、Run、狀態、Log | 該呼叫所指名的任務 | 那一個 action |
| sole action | spacer、index、文字——別無其他 | — | —（由其任務的 Run 啟動它） |
| 未提供 | spacer、`dep` 或檔案前綴、名稱、`not offered` | — | — |
| 循環 | spacer、`dep` 或檔案前綴、名稱、`cycle` | — | — |

一列由左到右是：切換鈕或 spacer、標籤，然後是 Run、狀態與 Log。
標籤佔去剩下的寬度，所以 Run、狀態與 Log 在每一層都站在同樣的三個欄位。
既沒有相依也沒有 actions 的任務，以 spacer 取代切換鈕。
*sole action* 是其任務唯一的子節點、且不能展開的 action：`li.node-sole` 只持有 `div.node-row`，沒有日誌也沒有輸入列。
與相依並列的 action，或能展開的 action，都是一般的 action 列。

## 4 Log panel

- 標準輸出以逸出後的純文字附加。
- 標準錯誤附加在 `span.stderr` 之內，因此可與標準輸出區分。
- 遇到 `DatabaseException` 時附加一段加註，指名發生衝突的資料庫檔案。
- 被拒絕的 request、或沒有 `done` 就結束的串流，把它的原因附加在 `span.stderr` 之內。
- 因前置任務被拒絕的執行，在 `span.stderr` 之內附加 `Not run - a prerequisite is not met:`、每個前置任務一行——不是節點自己的檔案時加上它的檔案、它的任務與原因，例如 `  slow did not finish - the app stopped while it ran, from 2026-12-04 22:09`——以及 `Run anyway runs it regardless.`
- 面板在每次執行開始時被清空，並在執行結束後維持原樣。
- 同一個 run target 的每個節點帶著同一份日誌。
  Run 只展開被點擊那個節點的日誌。
- 位在某次執行底下的 run target，在那次執行開始時被清空。
  從那時起，它帶著一行指名那次執行的文字，隨執行到它而改變：`Running as part of {run}; …`、`Pass — ran as part of {run}; …` 或 `Fail — failed as part of {run}; …`，每一行都以 `its log holds the output.` 結尾；其中 `{run}` 是任務名稱，action 另加 ` action {n}`，任務來自其他檔案時另加檔案前綴——例如 `failed as part of solo action 1`。

## 5 Status states

| Status | Class | Text | Reached when |
|---|---|---|---|
| idle | `status-idle` | `—` | 節點已繪出，且其 run target 從未執行過；或它上方的某次執行已經開始而尚未到達它——或在失敗之前從未到達它 |
| running | `status-running` | `Running` | 在該 run target 的任一節點上點了 Run，且尚未收到 `done` frame；或它上方的某次執行已經到達它 |
| pass | `status-pass` | `Pass` | `done` 到達且結束碼為 0；或它上方的某次執行回報它成功了，或那次執行本身成功了 |
| fail | `status-fail` | `Fail` | `done` 到達且結束碼非零、request 被拒絕，或串流在沒有 `done` 的情況下結束；或它上方的某次執行回報它失敗了 |
| blocked | `status-blocked` | `Blocked` | 整個任務的執行因某個前置任務不滿足而被拒絕（`409`） |

狀態屬於 run target，而不是節點：同一個 target 的每個節點都顯示同一個狀態。
sole action 沒有狀態；會變動的是它所屬任務的狀態。

## 6 Page states

| State | `h1` | `#treeTools` | `#taskTree` |
|---|---|---|---|
| A 載入中 | `DodoCtl` | 兩者皆 `disabled` | 文字 `Loading tasks...` |
| B 已列出 | `{title} — dodo.py` | 啟用 | 21 個最上層任務節點，各展開一層，狀態全為 idle；`init`、`d_0`、`d_9` 與 `d_10_2` 的 action 繪成 sole action |
| C file 參數 | `?file=..%2FInv%2Ftask.py` 時為 `{title} — task.py`；`nope.py` 時為 `{title} — {first}` | 啟用 | `?file=` 指名的檔案有設定時是它的樹，否則是第一個檔案的樹；只請求那個檔案的清單 |
| D 相依展開 | 不變 | 不變 | 某個 `dep` 節點的切換鈕為 `▾`，底下是它自己的相依與 actions——`dep ok` 的那一個 action 是 sole action |
| E 被呼叫的任務展開 | 不變 | 不變 | 某個 action 的切換鈕為 `▾`；底下是它的 `doit` 呼叫所指名的任務，例如 `task.py › crawl_1`，或 `doit -f sub.py child child2` 的兩個任務；該檔案的清單直到此時才被請求 |
| F 未提供 | 不變 | 不變 | 一個灰色葉節點：`dep` `hidden` `not offered`，或 `unlisted.py ›` `ghost` `not offered`，而 `unlisted.py` 從未被請求 |
| G 循環 | 不變 | 不變 | `cyc_a` › `dep` `cyc_b` › `dep` `cyc_a` `cycle` |
| H 全部展開 | 不變 | 不變 | 每個切換鈕皆為 `▾`——探測檔上 52 個節點、真實的 `dodo.py` 上 203 個，其中 14 個是 sole action——且沒有發出任何執行 request |
| I 全部收合 | 不變 | 不變 | 每個切換鈕皆為 `▸`，只看得到最上層的列；每個狀態維持原樣 |
| J 日誌展開 | 不變 | 不變 | 某一個節點的 `output-area` 帶有 `visible` |
| K 執行中 | 不變 | 不變 | 該 run target 的每個節點皆為 `Running`，其 Run 為 `disabled`、輸入列為 `visible`；只有被點擊那個節點的日誌是展開的 |
| L 已結束 | 不變 | 不變 | 那些節點為 `Pass` 或 `Fail`，Run 重新啟用，輸入列已隱藏，每個日誌維持原樣；action 為 sole action 的任務在它自己的列上結束，而 sole action 那一列維持繪出時的樣子 |
| M 單獨執行 action | 不變 | 不變 | 某個 action 節點為 `Pass` 或 `Fail`，其日誌只帶有那一個 action 的輸出；它所屬任務的節點仍為 idle |
| N 隨上方進行 | 不變 | 不變 | 一次進行中的執行底下的每個 run target，在執行到它時顯示 `Running`、結束時顯示 `Pass` 或 `Fail`；執行中 Run 為 `disabled`，且沒有輸入列。執行 `b` 時：600 ms 時它的 `dep a` 與最上層的 `a` 為 `Running`，`a` 的第一個 action 為 `Pass`、它的 `sleep 1` 為 `Running`、第三個為 `—`；結束時 `a` 及其 actions 為 `Pass`，`b` 的第一個 action 為 `Pass`，第二個為 `Fail — failed as part of b; …`。單獨執行的 action 上方的節點維持原樣 |
| O 底下重設 | 不變 | 不變 | 一次執行開始時，它底下的每個 run target 都顯示 `—`、日誌清空，只有正在各自執行的那個維持 `Running`。以 `Fail` 結束的執行保留它所回報的狀態，從未到達的維持 `—` |
| P 被呼叫的任務跟隨 | 不變 | 不變 | action 經巢狀 `doit` 呼叫的任務，在那個 action 執行時顯示 `Running`，在 action 成功後連同它底下的一切顯示 `Pass`：在 `c` 的第二個 action 執行時才繪出的 `sub.py › child`，一出現就是 `Running`，它自己的 actions 為 `—`，之後全部變成 `Pass`。action 失敗時，它單獨呼叫的任務顯示 `Fail`（`solo` › `boom`），呼叫好幾個時則回到 `—`（`multi` › `child`、`boom`） |
| Q 被擋下 | 不變 | 不變 | 該 run target 的每個節點 `Blocked`、Run 啟用、顯示 `Run anyway`、輸入列隱藏；被點擊節點的日誌展開並列出原因：`after_slow` 得到 `slow did not finish - the app stopped while it ran, from 2026-12-04 22:09` |
| R 仍要執行 | 不變 | 不變 | 從 Q 按 Run anyway 會得到 K、再得到 L，`Run anyway` 再次隱藏：`after_slow` 以 `Pass` 出現，日誌中有 `.  after_slow` |

- 狀態 J 到 R 是逐 run target 適用的：一個 target 執行中，其餘每個節點維持 idle 且不受影響，只有它底下的 target 例外（N、O、P）。
- B 的數量是設定所提供的數量，不是 dodo 檔所定義的數量。
- 由 Express 宿主服務在 `/ctl/` 底下時，頁面繪出同樣的樹，在那裡 `file` 參數同樣不改變任何東西，而每個 request 都經過該前綴：`/ctl/api/dodo-files`、`/ctl/api/tasks?…`、`/ctl/api/run/…`。
- 狀態 A 是把服務出來的頁面在不執行其 script 的情況下解析而讀到的，因為它只持續到第一個回應為止。

## 7 What the scan found

- 頁面上已經沒有任何連結。
  檔案切換器不見了，而未設定的 `file` query 參數照樣繪出第一個檔案的樹，所以標題再也無法寫出一個被拒絕的檔案。
  從 2026-12-04 起，設定中的檔案繪出它自己的樹。
  設計文件 2.10 記錄該缺陷已經不在。
- 在真實檔案上，全部展開後有 14 列是 sole action：`init`、`d_0`、`d_9` 與 `d_10_2` 的，以及 `task.py` 的 `crawl_1`、`crawl_3`、`crawl_4`、`crawl_5` 與 `upload_dashboard` 的。
  `d_3_2` 唯一的 action 展開成 `task.py › trade_hist`，所以它保留它的 Run。
- **缺陷——每一次執行都會顯示輸入列**，在其 run target 的每個節點上。
  沒有任何東西能分辨會讀 stdin 的任務與不會讀的任務，所以每次執行都顯示一個多數任務永遠不會讀的欄位。
  設計文件 2.10 記錄了它。
- 2026-09-16 那次掃描找到的死掉的 `EventSource` 已經不在了；執行路徑只發出串流該次執行的那個 `POST`。
- 在 run target 執行期間才由展開繪出的節點，一出現就是 `Running`，其 Run 為 `disabled`、輸入列可見。
  這是在最上層的 `slow` 執行時，看到 `slow` 繪在 `parent › doit -f sub.py child child2 › sub.py › child2 › doit -f dodo.py slow` 底下。
  它的日誌沒有被展開，但帶著同樣的內容。
- 任務輸出以逸出後的形式抵達日誌。
  一個印出 `<b>bold</b> & <img src=x onerror=alert(1)>` 的探測 action 就顯示為這段文字：日誌裡、供之後繪出的節點使用的那份儲存副本裡、以及 action 自己的文字裡，都沒有任何 `b` 或 `img` 元素，也沒有觸發 alert。
- 執行中 target 的 Run 按鈕是唯一會被停用的控制項。
  其餘每個節點都完全可以操作，Expand all 與 Collapse all 也是，而展開不會改變任何狀態。
- 一次執行一開始就會取得它底下那些檔案的任務清單，以推算它涵蓋了什麼。
  執行 `calls` 時，`sub.py` 的清單在任何東西展開之前就被請求了。
  這是列出，與展開時發出的是同一個 request。
- 往下帶的 `Pass` 會取代 target 自己的日誌。
  `slow` 的第一個 action 在 `slow` 本身執行時被單獨執行，維持在 `Running`。
  它先結束，所以 `slow` 的 `Pass` 隨後給了它那一行說明，取代了它自己的輸出。
- 進度隨執行到達。
  在 `b` 的執行中，`a` 的 `sleep 1` 從開始的那一刻起，直到大約一秒後成功為止，在 `a` 的兩個節點上都顯示 `Running`，而唯一的輸入列在 `b` 自己的那一列上。
- 經巢狀 `doit` 呼叫到達的任務，只顯示 `Running`，然後是它那個 action 的 verdict。
  它自己的 actions 在那個 action 成功之前維持 `—`，因為巢狀的行程什麼都不回報。
