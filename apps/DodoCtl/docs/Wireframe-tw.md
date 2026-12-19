# DodoCtl - Wireframe

- **App**: DodoCtl
- **Page**: `/`，由 `public/index.html` 提供
- **Scanned**: 2026-12-13，在 Chromium 中透過 `playwright-cli`，視窗 1280 by 720
- **Authority**: 任何與本清單不一致的頁面，就是要改的那一方。

掃描在 app 的一份 throwaway copy 上進行，使用它的試用 app config：`tests/fixtures/dodo.py`，offered task 為 `hello` 與 `after`，其中 `after` 需要 `hello`。
兩個 task 各有一個 action，`echo hello from doit` 與 `echo after`。
這份複本執行了兩次：先用有 doit 的 Python，取得 `Pass`、`Blocked` 與 Run anyway，再用沒有 doit 的 Python，取得 `Fail` 與一個失敗的 prerequisite。
下文中，`{title}` 是 app config 的 `title`，在這次掃描中是 `DodoCtl`。
試用的 dodo file 走不到的狀態標為未走到；2026-10-07 與 2026-12-04 的掃描，見 `git show 8c3a2e91:apps/DodoCtl/docs/Wireframe.md`，在試探用的 dodo file 上走到了它們。

# 1 Page structure

- `[Panel]` 頁面 —— 一欄，從標頭往下 · required: yes
  - `[Heading]` `{title} — dodo.py` —— app config 的標題，以及頁面的 dodo file 的基本名稱，取自位址的 `file`（若它是設定好的），否則取第一個設定好的檔案 · required: yes。
    瀏覽器標題是 `{title}`。
  - `[Panel]` tree 工具 —— tree 上方的兩個按鈕，在 tree 顯示前停用 · required: yes
    - `[Button]` `Expand all` —— 展開每個可展開的 node，不執行任何 task · required: yes
    - `[Button]` `Collapse all` —— 收起每個 node，每個狀態維持原樣 · required: yes
  - `[Panel]` tree —— 第一個回答到來前顯示 `Loading tasks...`，接著是一份最上層 node 的清單 · required: yes
    - `[Panel]` task node —— 一列，接著是它的 log 與輸入列，展開時再接它的子項 · required: yes
      - `[Button]` `▾` 或 `▸` —— 展開或收起 node；無法展開的 node 在這個位置放一個空白，讓標籤對齊 · required: yes
      - `[Text]` `dep` —— 只在 dependency 上 · required: yes
      - `[Text]` `{file} ›` —— 在不是頁面那個檔案的 dodo file 的 task 上 · required: yes
      - `[Text]` task 名稱，不含 `task_` · required: yes
      - `[Button]` `Run` —— 執行這個 task；它的 run target 執行期間停用 · required: yes
      - `[Status]` `—`、`Running`、`Pass`、`Fail` 或 `Blocked`，緊接在 Run 之後 · required: yes
      - `[Button]` `Run anyway` —— 只在 task node 上，只在它的 run target 為 `Blocked` 時顯示 · required: yes
      - `[Button]` `Log` —— 打開或關閉 node 的 log · required: yes
      - `[Panel]` log —— stdout 為文字，stderr 用不同的顏色；在執行或 `Log` 打開它之前隱藏 · required: yes
      - `[Panel]` 輸入列 —— 只在它的 run target 執行期間顯示 · required: yes
        - `[Input]` placeholder `Press Enter to send input...` —— Enter 送出這一行並清空欄位 · required: yes
        - `[Button]` `Send` —— 與 Enter 相同 · required: yes
    - `[Panel]` action node —— 在它的 task 之下、dependency 之後 · required: yes
      - `[Text]` action 從 1 起算的 index 與它的文字：照寫的命令，或 Python 函式名稱加 `()`；放不下的文字以省略號結尾，提示文字有全文 · required: yes
      - `[Button]` `Run`、`[Status]`、`[Button]` `Log`、log 與輸入列 —— 與 task node 相同，針對那一個 action · required: yes
    - `[Panel]` sole action —— 是它 task 唯一的子項且不展開的 action：只有 index 與文字，沒有 Run、狀態、log 與輸入列 · required: yes
    - `[Panel]` 不執行的葉節點 —— 不是 offered task 的 task，或也在自己之上的 task：名稱，接著 `not offered` 或 `cycle`，沒有 Run · required: yes

掃描中，`hello` 與 `after` 各展開一層，各自把它唯一的 action 顯示為 sole action：`1 echo hello from doit` 與 `1 echo after`。

# 2 Tables

頁面沒有表格。

# 3 Visibility states

| State | What it shows | What makes it appear | Reached in the scan by |
|-------|---------------|----------------------|------------------------|
| Loading | 標頭 `DodoCtl`、兩個工具停用、`Loading tasks...` | 第一個回答之前的頁面 | 未走到：它在第一個回答時結束；2026-10-07 的掃描是在不執行 script 的情況下讀頁面取得的 |
| Listed | `DodoCtl — dodo.py`、工具啟用、`hello` 與 `after` 展開一層、每個狀態為 `—` | task list 回來 | 打開 `/`（`reverse-1-load.yaml`） |
| File parameter | 第一個設定好的檔案的 tree，標頭中是它的名稱 | `?file=` 帶一個 app config 沒有指名的檔案 | 打開 `/?file=nope.py`：標頭仍是 `DodoCtl — dodo.py` |
| Blocked, no run | `after` 為 `Blocked`、顯示 `Run anyway`、log 為 `Not run - a prerequisite is not met:`、`hello has no run on record`、`Run anyway runs it regardless.` | 在帶有未滿足 prerequisite 的 task 上按 Run | run record 為空時在 `after` 上按 Run（`reverse-1-blocked.yaml`） |
| Run anyway | `after` 為 `Pass`、`Run anyway` 再度隱藏、log 為 `.  after` 與 `after` | 在 blocked 的 task 上按 Run anyway | 在 `after` 上按 Run anyway（`reverse-1-runanyway.yaml`） |
| Pass | 狀態 `Pass`、log 打開並有 `.  hello` 與 `hello from doit`、沒有輸入列 | doit 以 exit code 0 結束的執行 | 在 `hello` 上按 Run，再在 `after` 上按 Run（`reverse-1-pass.yaml`） |
| Fail | 狀態 `Fail`、log 打開並在 stderr 有 traceback | 以其他 exit code 結束的執行 | 用沒有 doit 的 Python 在 `hello` 上按 Run：`ModuleNotFoundError: No module named 'doit'`（`reverse-1-fail.yaml`） |
| Blocked, failed | `after` 為 `Blocked`、log 為 `hello failed at 2026-12-13 01:07` | 在 prerequisite 失敗的 task 上按 Run | `hello` 為 `Fail` 之後在 `after` 上按 Run（`reverse-1-blocked-failed.yaml`） |
| Log closed | node 的 log 隱藏 | 在 log 已打開的 node 上按 `Log` | 在 `hello` 上按 `Log` |
| All collapsed | 每個 toggle 為 `▸`、只有最上層的列、每個狀態維持原樣 | `Collapse all` | `Collapse all`（`reverse-1-collapsed.yaml`） |
| All expanded | 每個 toggle 為 `▾`，且沒有執行 request | `Expand all` | 未走到：試用的 task 在 sole action 之下沒有東西 |
| Running | run target 的每個 node 為 `Running`、Run 停用、顯示輸入列 | 按 Run，直到 `done` 到來 | 未走到：每個試用 task 結束所需的時間比一次 snapshot 短 |
| Dependency open | 一個 `dep` node，其下有它的 dependency 與 action | 展開一個 dependency | 未走到：試用的 task 沒有 `task_dep` |
| Nested call open | 在只是一個 doit 命令的 action 之下，它指名的 task，帶 `{file} ›` | 展開這樣的 action | 未走到：試用的 task 沒有 nested call |
| Not offered | 帶 `not offered` 的葉節點 | app config 沒有提供的 dependency 或被呼叫的 task | 未走到：試用的 task 沒有 dependency |
| Cycle | 帶 `cycle` 的葉節點 | 也在自己之上的 task | 未走到：試用的 task 沒有 dependency |
| Action run alone | action node 為 `Pass` 或 `Fail`，只有它的輸出；它的 task 維持 `—` | 在 action node 上按 Run | 未走到：每個試用 action 都是 sole action，沒有 Run |
| Followed from above | 一次執行之下的每個 run target，在執行走到時顯示 `Running`，接著 `Pass` 或 `Fail`；它顯示一行指名這次執行的文字，輸出留在這次執行的 log 中 | 帶有 dependency 或 nested call 的執行 | 未走到：試用的 task 之下沒有東西 |
| Input sent | 這一行送到 task 的 stdin，欄位清空 | 執行期間按 Enter 或 `Send` | 未走到：沒有試用 task 等待輸入 |
| Database in use | 多一行 stderr，指名 doit 的資料庫檔案 | stderr 上出現 `DatabaseException` | 未走到：每次執行都有自己的資料庫檔案 |

# 4 Other pages

- `/healthz` —— 狀態 200，JSON，內容是 app 啟動時找到的值：`"ok":true`、`title`、`port`、`root`、`configPath`、`doDoFiles`、`peerApps`，以及含 `configured`、`cmd`、`from`、`venv`、`version`、`doit` 與 `error` 的 `python`，接著是 `node`、`assembledAt` 與 `preparedAt`。
  瀏覽器把它顯示成純文字。
- `public/` 沒有的路徑，例如 `/nope` —— 狀態 404，JSON `{"error":"Not found"}`。
- `/api/tasks?file=x` —— 狀態 400，`{"error":"Invalid dodo file"}`。
- `POST /api/run/bad name` —— 狀態 400，`{"error":"Invalid task name"}`。
- 沒有執行時的 `POST /api/input/hello` —— 狀態 404，`{"error":"No running process for this task"}`。
- `/favicon.ico` —— 狀態 404，JSON `{"error":"Not found"}`；這是瀏覽器自己要的，不是頁面的 defect。

# 5 What the page must not contain

- 不載入任何來自 app 自身來源以外的東西 —— 沒有 CDN script、沒有遠端樣式表、沒有網路字型、沒有追蹤像素。
  頁面沒有 `src` 或 `href` attribute，它的 style 與 script 都在 `public/index.html` 中。
- 沒有檔案切換器，也沒有連結：頁面顯示一個 dodo file，即它位址中的那個，另一個檔案只會以 nested call 之下 node 的 `{file} ›` 出現。
- sole action 上沒有 Run：它 task 的 Run 做同樣的工作。
- 沒有能改 app config、dodo file 或 run record 的控制項。
- task 的輸出中沒有 markup：log 以文字顯示它。

# 6 Defects

| Defect | Where | Observed | Which document must change |
|--------|-------|----------|----------------------------|
| 每次執行都在它 run target 的每個 node 上顯示輸入列，即使 task 不讀輸入 | 輸入列 | 2026-10-07 在試探用的 dodo file 上看到；這次掃描未走到 | RSDC（4.6） |
| 頁面的 script 說它不讀 `file`，但它會讀 | `public/index.html` 中 `currentFile` 上方的註解 | 程式碼讀 `file` 並使用設定好的檔案 | RSDC（4.6） |
