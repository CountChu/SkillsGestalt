# TaskBoard1621 - Wireframe

- **App**: TaskBoard1621
- **Page**: `/`，由 `public/index.html` 提供，搭配 `public/page.js` 與 `public/app.css`
- **Scanned**: 2026-12-03 10:16，在 Chromium 中透過 playwright-cli 0.1.7，視窗 1280 by 720
- **Authority**: 與這份清單不一致的頁面，就是要改的那一方。

# 1 Page structure

由上而下，每個元素一個項目，各自標上它的種類——`[Panel]`、`[Heading]`、`[Text]`、`[Button]`、`[Select]`、`[Input]`、`[Table]`、`[Link]`、`[Status]`——並寫出使用者實際看到的標籤，絕不寫元素的 id。
以縮排表示包含關係。

- `[Panel]` main —— 整個頁面，單欄
  - `[Heading]` TaskBoard1621 —— app 的名稱 · required: yes
  - `[Text]` `每個 task 一列：編號、標題與狀態。` —— 說明表格顯示的內容 · required: yes
  - `[Status]` refusal 的訊息，例如「The task summary file cannot be read.」 —— 說明為什麼沒有顯示表格 · required: yes，出現 refusal 之前隱藏
  - `[Text]` 每一種 status 的數量，每種 status 一項，例如 `✅ 完成：277` —— 每一種 status 的 task 數量，不論 filter 都針對所有 task · required: yes，各列送達之前隱藏
  - `[Select]` Status —— `全部`，接著是列中每一種 status 各一個選項，例如 `⬜ 尚未開始`；選一個就只顯示那種 status 的列 · required: yes，各列送達之前隱藏
  - `[Table]` the tasks —— 所有 task 的表格中每個 task 一列 · required: yes，各列送達之前隱藏
  - `[Text]` `共 295 個 task。` —— 顯示的列數；選了一種 status 時為 `顯示 12 個，共 295 個 task。` · required: yes，各列送達之前隱藏

# 2 Tables

每一張表格都寫成一張列出它自己欄位的表，順序與頁面顯示的相同。

## 2.1 The tasks

| # | Column as shown | Holds | Empty when |
|---|-----------------|-------|------------|
| 1 | Task | task 的編號，例如 `212` 或 `162.1`，不帶樹狀符號 | 不會是空的 |
| 2 | Title | task summary 給的 task 標題 | task summary 沒有給標題時 |
| 3 | Status | status icon 及其名稱，例如 `✅ 完成` 或 `⬜ 尚未開始` | 不會是空的；未知的 icon 顯示它的文字與 `未知` |

# 3 Visibility states

哪些部分在某件事發生之前是隱藏的，以及是什麼讓它們出現。
只記錄開啟畫面的 wireframe 只記下 app 的一小部分，所以下面每一個狀態都是先**打開**過才寫下來的。

| State | What it shows | What makes it appear | Reached in the scan by |
|-------|---------------|----------------------|------------------------|
| Rows | 每一種 status 的數量、停在 `全部` 的下拉選單 Status、有 295 列的表格，以及 `共 295 個 task。` 這一行；訊息保持隱藏 | `./api/tasks` 的回答有 `ok: true` | 在 app dir 上打開 `/`；存為 `open.yaml` |
| Filtered | 只有所選 status 的列，以及 `顯示 5 個，共 295 個 task。` 這一行；各數量不變 | 在 Status 中選了一種 status | 選 `⊘ 取消`：5 列；存為 `filtered.yaml` |
| Refusal | 訊息 `The task summary file cannot be read.`；表格、下拉選單與列數保持隱藏，但顯示一份空的數量清單 | `./api/tasks` 的回答有 `ok: false`，或 request 沒有得到回答 | 在一份 `summaryFile` 指向不存在檔案的副本上打開 `/` |

# 4 Other pages

不是主頁面的每一個頁面——包括沒有人會點進去的那些：錯誤本文、空的畫面、`/healthz`。
每一個都寫出它帶有什麼。

- `/healthz` —— JSON：`ok`、`title`、`host`、`port`、`python`、`pythonVersion`、`summaryFile`、`summaryFound`、`assembledAt`。
- 其他任何路徑 —— 狀態 404 的 JSON `{"ok":false,"error":"not_found","message":"Not found."}`。
- `POST /api/tasks` —— 狀態 405 的 JSON `{"ok":false,"error":"method","message":"Use GET."}`。

# 5 What the page must not contain

- 不載入任何來自 app 自己 origin 以外的東西——沒有 CDN script、沒有遠端樣式表、沒有網路字型、沒有追蹤像素。
- 除了下拉選單 Status 之外沒有任何控制項：頁面只顯示 task，所以沒有按鈕、沒有輸入欄、沒有連結，也不修改任何 task。

# 6 Defects

掃描發現的、頁面不該做或做錯的事。
瀏覽器自己發出的 request，例如 `/favicon.ico`，不是頁面的缺陷；頁面自己的 script 造成的主控台錯誤才是。

| Defect | Where | Observed | Which document must change |
|--------|-------|----------|----------------------------|
| 在各列送達之前、以及 refusal 之後，仍顯示空的數量清單 | 每一種 status 的數量 | 在 Refusal 狀態下，清單出現在頁面上而沒有任何項目：`#statusCounts { display: flex }` 蓋過了它的 `hidden` 屬性 | RSDC 把它記在它的 Defects；要改的是頁面，不是這份清單 |
