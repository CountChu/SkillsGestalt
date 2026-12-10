# AppDock - Wireframe

- **App**: AppDock
- **Page**: control port 的 `/`（overview page），有兩個 mode，Docks 為 `/`、All apps 為 `/?mode=apps`，以及每個 dock port 的 `/`（dock 頁面）；兩者都由 `app.js` 產生，搭配 `public/app.css`
- **Scanned**: 2026-12-01 16:45，以及 2026-12-03 15:16 掃描 overview page 的兩個 mode、2026-12-06 22:10 掃描每個 app 按鈕的分頁，都在備用 port 上的一份 app 拋棄式副本中，在 HeadlessChrome 158 中，視窗 1280 by 720
- **Authority**: 與這份清單不一致的頁面，就是要改的那一方。

# 1 Page structure

由上而下，每個元素一個項目，各自標上它的種類——`[Panel]`、`[Heading]`、`[Text]`、`[Button]`、`[Select]`、`[Input]`、`[Table]`、`[Link]`、`[Status]`——並寫出使用者實際看到的標籤，絕不寫元素的 id。
以縮排表示包含關係。

- `[Panel]` overview page —— 唯一的一張卡片，在灰色背景上置中，位於 control port
  - `[Heading]` AppDock —— app config 的 `title` · required: yes
  - `[Text]` `4 dock(s) from 2 Forge(s).` —— 已打開與未打開的 dock 數量，以及已註冊的 Forge 數量 · required: yes
  - `[Text]` `Docks · All apps` —— mode 切換列，在數量那一行下方，兩個 mode 中都有，沒有任何 Forge 註冊時也有 · required: yes
    - `[Text]` 粗體的目前 mode，`Docks` 或 `All apps`，不是 link · required: yes
    - `[Link]` 另一個 mode —— `Docks` 打開 `./`，`All apps` 打開 `./?mode=apps` · required: yes
  - `[Table]` dock 表格 —— 每個 dock 一列，依名稱排序；只在 mode Docks 中，且只有在有 Forge 註冊時才顯示 · required: yes
    - `[Link]` 每個 dock 的 port，例如 `9101` —— 打開 `http://127.0.0.1:<port>/`，即 dock 頁面 · required: yes
    - `[Status]` 綠色的 `up`，或紅色的 dock 錯誤，例如 `port 9103 is in use by a different program` · required: yes
    - `[Status]` 紅色的 `1 app(s) not mounted: /gone - no app.js in <appDir>`，在 `up` 下方自成一行——只在 dock 有 mount 未 mount 成功時 · required: yes
  - `[Panel]` 每個 dock 一個區段，依名稱排序，在一條細線下方——只在 mode All apps 中，且只有在有 Forge 註冊時才顯示 · required: yes
    - `[Heading]` dock 的標題，例如 `Home` · required: yes
    - `[Link]` dock 的 port，例如 `53244` —— 打開 `http://127.0.0.1:<port>/`，即 dock 頁面；灰色小字，後接 ` · ` 與狀態 · required: yes
    - `[Status]` 綠色的 `up`，或紅色的 dock 錯誤，例如 `port 53246 is in use by a different program` · required: yes
    - `[Status]` 紅色的 `1 app(s) not mounted: /gone - no app.js in <appDir>`，在 port 下方自成一行——只在 dock 有 mount 未 mount 成功時 · required: yes
    - `[Panel]` 按鈕區 —— dock 的每個 app 一個按鈕，順序與 dock 頁面相同 · required: yes
      - `[Button]` 每個 app 一個，是 dock 頁面的那種藍色卡片——粗體的標籤、等寬字型的位址、app 有註記時的註記，以及 Forge；mount 的位址是其 dock 的 port 上的完整位址，例如 `http://127.0.0.1:53244/hello-a/`，link 的位址是它自己的位址，例如 `https://example.org/`；選擇它會在該 app 的分頁中開啟 app，與從 dock 頁面開啟時是同一個分頁 · required: yes
      - `[Button]` 同樣的卡片，但變淡且不是 link，用於未打開之 dock 的每個 app；它的位址是 Forge 給的位址，例如 `/hello-b/`，選擇它不會有任何作用 · required: yes
    - `[Text]` `No app is in this dock.` —— 灰字，取代按鈕，只在 dock 沒有 app 時 · required: yes
  - `[Text]` `No Forge is registered. A Forge registers its docks and apps with POST ./api/forges/<forge>.` —— 灰字，取代表格或區段，兩個 mode 中都一樣，只在沒有任何 Forge 註冊時 · required: yes
- `[Panel]` dock 頁面 —— 唯一的一張卡片，置中，位於每個 dock port
  - `[Heading]` dock 的標題，例如 `Home` —— 依名稱排序第一個 Forge 所給的標題 · required: yes
  - `[Text]` `Pick an app.` —— 灰字，在標題下方 · required: yes
  - `[Panel]` 按鈕區 —— dock 的每個 app 一個按鈕，先依 Forge 名稱、再依 app 名稱排序，換行排成多列 · required: yes
    - `[Button]` 每個 app 一個，是一張藍色的卡片，也是一個 link——由上而下四行：粗體的標籤，例如 `Hello A`；等寬字型的位址，例如 `/hello-a/` 或 `https://example.org/`；註記，只在 app 有註記時，例如 `the first fixture`；以及註冊它的 Forge，小字，例如 `ProbeA`；選擇它會在該 app 的分頁中開啟 app，第一次是新分頁，之後是同一個分頁，dock 頁面留在它的分頁中 · required: yes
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
| No Forge | 在 overview page 上，`0 dock(s) from 0 Forge(s).`、mode 切換列，以及灰色的一行 `No Forge is registered. …`；沒有表格也沒有區段 | 空的 registry，或移除最後一個 Forge | 在任何註冊之前打開 control port 的 `/`；在副本上，於任何註冊之前打開 `/?mode=apps` |
| Docks | 在 overview page 上，dock 的表格，`Docks` 為粗體，`All apps` 為 link | 在 mode Docks 中有已註冊的 Forge：位址 `/`、`/?mode=` 帶 `apps` 以外的任何值，或先前版本的 `/?view=apps` | 註冊兩個測試 Forge、四個 dock：`home` 9101、`lab` 9102、`busy` 9103、`spare` 9104，再打開 control port 的 `/`：`4 dock(s) from 2 Forge(s).`；在副本上，選擇 link `Docks`，以及打開 `/?mode=x` 與 `/?view=apps` |
| All apps | 在 overview page 上，每個 dock 一個區段及其按鈕，`All apps` 為粗體，`Docks` 為 link；沒有表格 | 選擇 link `All apps`，或打開 `/?mode=apps` | 在副本上，有兩個測試 Forge、四個 dock：`busy` 53246、`home` 53244、`lab` 53245、`spare` 53247，選擇 link `All apps`：位址變成 `/?mode=apps` |
| Buttons of a dock not open | 在 mode All apps 中，該 dock 的按鈕變淡且不是 link，例如帶 `/hello-b/` 的 `Hello B` | 另一支程式占用其 port 的 dock | 在副本上，於註冊 dock `busy` 之前，讓另一支程式在 53246 上 listen；選擇 `Hello B` 後頁面停在原處 |
| Dock not open | 在該 dock 的列中，以紅色錯誤取代 `up`，例如 `port 9103 is in use by a different program`；port 的 link 打不開任何東西 | dock 的 port 上有另一支程式 | 在註冊 dock `busy` 之前，讓另一支程式在 9103 上 listen |
| Mount not mounted | 在 dock 的 Status 中，`up` 下方紅色的 `1 app(s) not mounted: /gone - no app.js in <appDir>`；在 dock 頁面上，該 app 的按鈕看起來與其他按鈕一樣 | `appDir` 中沒有 `app.js`、或其 `createApp` 失敗的 mount | 以不存在的目錄在 dock `lab` 中註冊 app `gone` |
| Note on a button | 按鈕上的第三行，即註記 | 有 `note` 的 app | `home` 的 dock 頁面上帶註記 `the first fixture` 的 app `Hello A` |
| Empty dock | 在 dock 頁面上，以及 mode All apps 中該 dock 的區段裡，以 `No app is in this dock.` 取代按鈕 | 沒有 app 的 dock | 不帶 app 註冊的 dock `spare`，位於 `http://127.0.0.1:9104/`；在副本上，mode All apps 中的區段 `Spare` |
| Mounted app opened | 被 mount 的 app 在其路徑上的頁面，位於 dock port 之下，在該 app 的分頁中；按鈕頁面留在它自己的分頁中 | 選擇某個 mount 的按鈕，在 dock 頁面上或在 mode All apps 中 | 在 `lab` 的 dock 頁面上選擇 `Hello C`：`http://127.0.0.1:9102/hello-c/?x=1` 回答了 `{"app":"hello-c","mountedAt":"/hello-c","path":"/?x=1"}`；在副本上，於 mode All apps 中選擇 `Hello A`：`http://127.0.0.1:53244/hello-a/` 回答了 `{"app":"hello-a","mountedAt":"/hello-a","path":"/"}`；2026-12-06 在副本上，於 mode All apps 中選擇 `Hello A` 開啟了分頁 1，再選擇一次仍是 2 個分頁，在 `home` 的 dock 頁面上選擇它則再次使用分頁 1 |

# 4 Other pages

- 未 mount 成功之 mount 的頁面，例如其 dock port 上的 `/gone/` —— 狀態 503 的純文字：`Gone is not mounted.`、錯誤，以及 `Looked in <appDir> for app.js.`
- 不帶最後 `/` 的 mount 路徑，例如 `/hello-a?q=2` —— 狀態 308，轉到 `/hello-a/?q=2`，沒有頁面。
- dock port 的其他任何路徑，例如 `/nothing` —— 狀態 404 的純文字 `not found`。
- control port 上 `/?mode=` 帶 `apps` 以外的任何值，以及先前版本的 `/?view=apps` —— mode Docks，與 `/` 給出的相同。
- control port 的其他任何路徑 —— 狀態 404 的純文字 `not found`。
- control port 的 `/healthz` —— 一個 JSON 物件：`ok`、`title`、`port`、`registry`、含 `cmd` 與 `version` 的 `python`、`assembledAt`、`forges` 與 `docks`。
- dock port 的 `/healthz` —— 一個 JSON 物件：`ok`、`dock`、`title`、`port`、`forges`、`apps`（app 的數量），以及 `mounts`，每一個都有 `prefix`、`app`、`forge`、`ok` 與 `error`。
- control port 的 `/api/forges` —— registration 路由的 JSON 物件：`ok`、`forges` 與 `docks`。

# 5 What the page must not contain

- 不載入任何來自 app 自己 origin 以外的東西——沒有 CDN script、沒有遠端樣式表、沒有網路字型、沒有追蹤像素。
- 沒有 script：兩種頁面都只有標記與一個樣式表，只有再次打開時才會改變；mode 切換列是一對 link，mode 存在位址中。
- 沒有註冊、修改或移除 Forge 的控制項：只有 Forge 透過 registration 路由做這件事，因為一筆 registration 會讓 app 載入程式碼。
- 沒有其他 dock 的 app 的按鈕：每個 dock 頁面只顯示自己 dock 的 app；只有 overview page 的 mode All apps 顯示每個 dock 的 app，各自在自己的 dock 之下。
- 未打開之 dock 的按鈕上沒有 link：它的 port 上沒有任何東西回答。

# 6 Defects

掃描發現的、頁面不該做或做錯的事。
瀏覽器自己發出的 request，例如 `/favicon.ico`，不是頁面的缺陷；頁面自己的 script 造成的主控台錯誤才是。
顯示錯誤值的元素仍然是一個元素：它列在 1 **並且**列在這裡，同一個缺陷也寫進設計文件的 Defects。
其他缺陷只留在這張表中。

| Defect | Where | Observed | Which document must change |
|--------|-------|----------|----------------------------|
| 未 mount 成功之 mount 的按鈕看起來與其他按鈕一樣，只會打開一個錯誤頁 | dock 頁面，以及 overview page 的 mode All apps，按鈕 `Gone` | 按鈕以與 `Hello C` 相同的藍色樣式顯示 `Gone`、`/gone/` 與 `ProbeB`；選擇它會顯示 503 的文字 `Gone is not mounted.`；在副本的 mode All apps 中，按鈕以與 `Hello C` 相同的樣式顯示 `http://127.0.0.1:53245/gone/`，位於未 mount 成功之 mount 的紅色那一行下方 | 這一份或頁面：決定這兩種頁面是否標示這種按鈕；設計文件已經寫明 overview page 顯示原因 |
