# AppDock - Wireframe

- **App**: AppDock
- **Page**: control port 的 `/`（overview page），以及每個 dock port 的 `/`（dock 頁面）；兩者都由 `app.js` 產生，搭配 `public/app.css`
- **Scanned**: 2026-12-01 16:45，在 HeadlessChrome 158 中，視窗 1280 by 720
- **Authority**: 與這份清單不一致的頁面，就是要改的那一方。

# 1 Page structure

由上而下，每個元素一個項目，各自標上它的種類——`[Panel]`、`[Heading]`、`[Text]`、`[Button]`、`[Select]`、`[Input]`、`[Table]`、`[Link]`、`[Status]`——並寫出使用者實際看到的標籤，絕不寫元素的 id。
以縮排表示包含關係。

- `[Panel]` overview page —— 唯一的一張卡片，在灰色背景上置中，位於 control port
  - `[Heading]` AppDock —— app config 的 `title` · required: yes
  - `[Text]` `4 dock(s) from 2 Forge(s).` —— 已打開與未打開的 dock 數量，以及已註冊的 Forge 數量 · required: yes
  - `[Table]` dock 表格 —— 每個 dock 一列，依名稱排序；只有在有 Forge 註冊時才顯示 · required: yes
    - `[Link]` 每個 dock 的 port，例如 `9101` —— 打開 `http://127.0.0.1:<port>/`，即 dock 頁面 · required: yes
    - `[Status]` 綠色的 `up`，或紅色的 dock 錯誤，例如 `port 9103 is in use by a different program` · required: yes
    - `[Status]` 紅色的 `1 app(s) not mounted: /gone - no app.js in <appDir>`，在 `up` 下方自成一行——只在 dock 有 mount 未 mount 成功時 · required: yes
  - `[Text]` `No Forge is registered. A Forge registers its docks and apps with POST ./api/forges/<forge>.` —— 灰字，取代表格，只在沒有任何 Forge 註冊時 · required: yes
- `[Panel]` dock 頁面 —— 唯一的一張卡片，置中，位於每個 dock port
  - `[Heading]` dock 的標題，例如 `Home` —— 依名稱排序第一個 Forge 所給的標題 · required: yes
  - `[Text]` `Pick an app.` —— 灰字，在標題下方 · required: yes
  - `[Panel]` 按鈕區 —— dock 的每個 app 一個按鈕，先依 Forge 名稱、再依 app 名稱排序，換行排成多列 · required: yes
    - `[Button]` 每個 app 一個，是一張藍色的卡片，也是一個 link——由上而下四行：粗體的標籤，例如 `Hello A`；等寬字型的位址，例如 `/hello-a/` 或 `https://example.org/`；註記，只在 app 有註記時，例如 `the first fixture`；以及註冊它的 Forge，小字，例如 `ProbeA` · required: yes
  - `[Text]` `No app is in this dock.` —— 灰字，取代按鈕，只在 dock 沒有 app 時 · required: yes

# 2 Tables

每個表格各自列成一張表，欄位依頁面顯示的順序。

## 2.1 Docks, on the overview page

| # | Column as shown | Holds | Empty when |
|---|-----------------|-------|------------|
| 1 | Dock | dock 的名稱，例如 `home` | 從不 |
| 2 | Title | dock 的標題，例如 `Home` | 從不 |
| 3 | Port | dock 的 port，是連到 dock 頁面的 link | 從不 |
| 4 | Status | `up`，或 dock 的錯誤；其下為未 mount 成功的 mount | 從不 |
| 5 | Forges | dock 的 Forge，以 `, ` 分隔，例如 `ProbeA, ProbeB` | 從不 |
| 6 | Apps | dock 的 app 數量，link 與 mount 合計 | 從不；沒有 app 的 dock 為 `0` |

# 3 Visibility states

哪些部分在某件事發生之前是隱藏的，以及是什麼讓它們出現。
只記錄開啟畫面的 wireframe 只記下 app 的一小部分，所以下面每一個狀態都是先**打開**過才寫下來的。

| State | What it shows | What makes it appear | Reached in the scan by |
|-------|---------------|----------------------|------------------------|
| No Forge | 在 overview page 上，`0 dock(s) from 0 Forge(s).` 與灰色的一行 `No Forge is registered. …`；沒有表格 | 空的 registry，或移除最後一個 Forge | 在任何註冊之前打開 control port 的 `/` |
| Docks | 在 overview page 上，dock 的表格 | 有已註冊的 Forge | 註冊兩個測試 Forge、四個 dock：`home` 9101、`lab` 9102、`busy` 9103、`spare` 9104，再打開 control port 的 `/`：`4 dock(s) from 2 Forge(s).` |
| Dock not open | 在該 dock 的列中，以紅色錯誤取代 `up`，例如 `port 9103 is in use by a different program`；port 的 link 打不開任何東西 | dock 的 port 上有另一支程式 | 在註冊 dock `busy` 之前，讓另一支程式在 9103 上 listen |
| Mount not mounted | 在 dock 的 Status 中，`up` 下方紅色的 `1 app(s) not mounted: /gone - no app.js in <appDir>`；在 dock 頁面上，該 app 的按鈕看起來與其他按鈕一樣 | `appDir` 中沒有 `app.js`、或其 `createApp` 失敗的 mount | 以不存在的目錄在 dock `lab` 中註冊 app `gone` |
| Note on a button | 按鈕上的第三行，即註記 | 有 `note` 的 app | `home` 的 dock 頁面上帶註記 `the first fixture` 的 app `Hello A` |
| Empty dock | 在 dock 頁面上，以 `No app is in this dock.` 取代按鈕 | 沒有 app 的 dock | 不帶 app 註冊的 dock `spare`，位於 `http://127.0.0.1:9104/` |
| Mounted app opened | 被 mount 的 app 在其路徑上的頁面，位於 dock port 之下 | 選擇某個 mount 的按鈕 | 在 `lab` 的 dock 頁面上選擇 `Hello C`：`http://127.0.0.1:9102/hello-c/?x=1` 回答了 `{"app":"hello-c","mountedAt":"/hello-c","path":"/?x=1"}` |

# 4 Other pages

- 未 mount 成功之 mount 的頁面，例如其 dock port 上的 `/gone/` —— 狀態 503 的純文字：`Gone is not mounted.`、錯誤，以及 `Looked in <appDir> for app.js.`
- 不帶最後 `/` 的 mount 路徑，例如 `/hello-a?q=2` —— 狀態 308，轉到 `/hello-a/?q=2`，沒有頁面。
- dock port 的其他任何路徑，例如 `/nothing` —— 狀態 404 的純文字 `not found`。
- control port 的其他任何路徑 —— 狀態 404 的純文字 `not found`。
- control port 的 `/healthz` —— 一個 JSON 物件：`ok`、`title`、`port`、`registry`、含 `cmd` 與 `version` 的 `python`、`assembledAt`、`forges` 與 `docks`。
- dock port 的 `/healthz` —— 一個 JSON 物件：`ok`、`dock`、`title`、`port`、`forges`、`apps`（app 的數量），以及 `mounts`，每一個都有 `prefix`、`app`、`forge`、`ok` 與 `error`。
- control port 的 `/api/forges` —— registration 路由的 JSON 物件：`ok`、`forges` 與 `docks`。

# 5 What the page must not contain

- 不載入任何來自 app 自己 origin 以外的東西——沒有 CDN script、沒有遠端樣式表、沒有網路字型、沒有追蹤像素。
- 沒有 script：兩種頁面都只有標記與一個樣式表，只有再次打開時才會改變。
- 沒有註冊、修改或移除 Forge 的控制項：只有 Forge 透過 registration 路由做這件事，因為一筆 registration 會讓 app 載入程式碼。
- 沒有其他 dock 的 app 的按鈕：每個 dock 頁面只顯示自己 dock 的 app。

# 6 Defects

掃描發現的、頁面不該做或做錯的事。
瀏覽器自己發出的 request，例如 `/favicon.ico`，不是頁面的缺陷；頁面自己的 script 造成的主控台錯誤才是。
顯示錯誤值的元素仍然是一個元素：它列在 1 **並且**列在這裡，同一個缺陷也寫進設計文件的 Defects。
其他缺陷只留在這張表中。

| Defect | Where | Observed | Which document must change |
|--------|-------|----------|----------------------------|
| 未 mount 成功之 mount 的按鈕看起來與其他按鈕一樣，只會打開一個錯誤頁 | dock 頁面，按鈕 `Gone` | 按鈕以與 `Hello C` 相同的藍色樣式顯示 `Gone`、`/gone/` 與 `ProbeB`；選擇它會顯示 503 的文字 `Gone is not mounted.` | 這一份或頁面：決定 dock 頁面是否標示這種按鈕；設計文件已經寫明只有 overview page 顯示原因 |
