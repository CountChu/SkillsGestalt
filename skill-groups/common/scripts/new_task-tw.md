# New Task Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：fetch、placeholder、rule doc、rule script。

這些規則說明 `new_task.py` 怎麼做出新 task 或新 sub task 的檔。
`new_task.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在改規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_new_task.py`：它照本檔的例子檢查 script。
`task-rules.md` 叫你用 `new_task.py` 開每個新 task。

agency 的每個 clone 都會加 task，別的 session 也會在同一個 working tree 加 task。
所以新 task 的號碼，必須是沒有 clone、也沒有 session 用過的號碼。
script 把號碼、標題、狀態尚未開始、日期，以及 `--why` 給的原因，填進 `Task-tmp.md`。
其他的 placeholder 由你填，`check_tasks.md` 的規則 25 會找出每個留下的 placeholder。
在摘要加上這個 task 的列，也由你做。

每條規則寫出編號、規則、原因、例外、結果與例子。
script 停下時，寫出規則的編號，以及接下來怎麼做。
每個結果都是 FAIL：script 不做出檔。

## 1. The Title Has No |

- **規則**：`--title` 給的標題不是空的，也沒有 `|` 與換行。
- **原因**：標題會放進檔的標題，也會放進摘要的一格。
  `|` 會把表格的一格分成兩格。
- **例外**：無。
- **結果**：FAIL。
- **對**：`--title "new_task.py 做出新 task 的檔"`。
- **錯**：`--title "做檔 | 取號"`。
- **訊息**：`[FAIL] rule 1: the title "做檔 | 取號" is empty or has "|": write a title with no "|"`。

## 2. The Script Fetches origin First

- **規則**：script 找號碼之前，先 fetch `origin`。
- **原因**：別的 clone 可能在 `origin/main` 的 snapshot 裡發佈了一個 task。
  沒有 fetch 時，本地的 `origin/main` 沒有那個號碼，新 task 可能又拿到它。
- **例外**：`--no-fetch` 不做 fetch。
  只在 fetch 沒辦法做，而且你確定沒有別的 clone 加了 task 時才用。
- **結果**：fetch 沒有完成時，FAIL。
- **對**：fetch 完成，script 繼續做。
- **錯**：電腦沒有網路，你也沒有給 `--no-fetch`。
- **訊息**：`[FAIL] rule 2: git fetch origin did not complete - <the message of git>: try again, or give --no-fetch if you know that no other clone added a task`。

## 3. The Number Comes after the Largest Number

- **規則**：新 task 的號碼是 task 的最大號加 1。
  script 在 task 檔的目錄、`origin/main` 與摘要的 `空號：` 行找號碼。
  給 `--parent N` 時，新 task 是 Task N 的 sub task，號碼是 N.M。
  M 是 Task N 的 sub task 在這三處的最大號加 1。
- **原因**：`task-rules.md` 說號碼不再用。
  `origin/main` 或 `空號：` 行上的號碼，在這個目錄沒有檔，但已經有 task 用它。
- **例外**：無。
- **結果**：`--parent N` 的 Task N 在目錄裡沒有檔時，FAIL。
- **對**：目錄有 Task 1 到 Task 3，`origin/main` 還有 Task 4，那一行是 `空號：5。`，新 task 是 Task 6。
- **錯**：`--parent 9`，目錄裡沒有 `Task 9.md`。
- **訊息**：`[FAIL] rule 3: Task 9 has no file in tasks: give the number of a task that is there`。

## 4. The Script Does Not Write over a File

- **規則**：只有那個路徑沒有檔時，script 才做出檔，跟 `cp -n` 一樣。
  然後它再讀一次檔，與它寫的文字比對。
- **原因**：script 找到號碼之後，別的 session 可能用同一個號碼做了一個 task。
  script 蓋過那個檔時，別的 session 的工作就不見了。
- **例外**：`--dry-run` 不寫檔，只給出號碼與路徑。
- **結果**：FAIL。
  再執行一次 script：它會找到下一個號碼。
- **對**：沒有檔的路徑是 `tasks/Task 6.md`，script 做出它。
- **錯**：script 找到號碼 6 之後，別的 session 做了 `tasks/Task 6.md`。
- **訊息**：`[FAIL] rule 4: tasks/Task 6.md is there already: a different session made it - run the script again`。
