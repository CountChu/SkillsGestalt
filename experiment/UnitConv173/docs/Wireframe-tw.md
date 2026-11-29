# UnitConv173 - Wireframe

- **App**: UnitConv173
- **Page**: `/`，由 `public/index.html` 提供，搭配 `public/app.css` 與 `public/page.js`
- **Scanned**: 2026-11-27 15:52，在 HeadlessChrome 158 中，視窗 1280 by 720
- **Authority**: 與這份清單不一致的頁面，就是要改的那一方。

# 1 Page structure

由上而下，每個元素一個項目，各自標上它的種類——`[Panel]`、`[Heading]`、`[Text]`、`[Button]`、`[Select]`、`[Input]`、`[Table]`、`[Link]`、`[Status]`——並寫出使用者實際看到的標籤，絕不寫元素的 id。
以縮排表示包含關係。

- `[Panel]` Unit converter —— 唯一的一張卡片，置中，最寬 512 px，容納整個頁面
  - `[Heading]` Unit converter —— 頁面的標題 · required: yes
  - `[Select]` Quantity —— Length、Weight、Temperature；選一個就以它的單位填入 From 與 To，並隱藏結果與訊息 · required: yes
  - `[Input]` Value —— 要換算的值，照輸入的樣子；開啟時是 `1` · required: yes
  - `[Select]` From —— 所選量的單位，每個以名稱加符號顯示，例如 `metre (m)`；開啟時選第一個單位 · required: yes
  - `[Select]` To —— 同樣的單位；開啟時選第二個單位 · required: yes
  - `[Button]` Convert —— 送出四個欄位，並在表單下方顯示回答 · required: yes
  - `[Button]` Swap —— 在 Convert 右側，白底藍框；交換 From 與 To，再像 Convert 一樣換算一次；它的工具提示是 `Swap the from unit and the to unit, and convert again` · required: yes
  - `[Text]` 結果，例如 `1 m = 3.28083989501 ft` —— 粗體，在表單下方；換算成功之前隱藏 · required: yes
  - `[Status]` 訊息，例如 `-300 °C is below absolute zero (-273.15 °C), so it is not a temperature.` —— 淡紅色底上的紅字，以 alert 宣告；換算被拒絕之前隱藏 · required: yes

# 2 Tables

The page has no table.

# 3 Visibility states

哪些部分在某件事發生之前是隱藏的，以及是什麼讓它們出現。
只記錄開啟畫面的 wireframe 只記下 app 的一小部分，所以下面每一個狀態都是先**打開**過才寫下來的。

| State | What it shows | What makes it appear | Reached in the scan by |
|-------|---------------|----------------------|------------------------|
| Opening | 表單，Length、`1`、毫米到公分；沒有結果也沒有訊息 | 打開頁面 | 打開 `/` |
| Result | 結果那一行，沒有訊息 | 以 app 會換算的值按 Convert | `1`、公尺到英尺、Convert：`1 m = 3.28083989501 ft`；接著 Temperature、`100`、攝氏到華氏：`100 °C = 212 °F` |
| Refused | 訊息，沒有結果；先前顯示的結果被隱藏 | 以 app 會拒絕的值按 Convert | 在 `100 °C = 212 °F` 的結果之後，Temperature、`-300`、攝氏到華氏、Convert；另外 `abc` 顯示了 `Type a number to convert.` |
| Swapped | From 與 To 互換，以及交換後單位的結果或訊息 | Swap | 公尺到英尺、Convert，再按 Swap：From `foot (ft)`、To `metre (m)`、`1 ft = 0.3048 m`；Temperature、`-300`、華氏到攝氏、Swap：變成攝氏到華氏，並顯示訊息 `-300 °C is below absolute zero (-273.15 °C), so it is not a temperature.`，結果隱藏 |
| Quantity changed | 帶有新的量的單位的表單；結果與訊息隱藏 | 選擇另一個 Quantity | 在公尺到英尺的結果之後選擇 Temperature |

# 4 Other pages

- `/healthz` —— 一個 JSON 物件：`ok`、`title`、`host`、`port`、`python`、`pythonVersion` 與 `assembledAt`，即 app 啟動時找到的值。
- 其他任何路徑，例如 `/nothing-here` —— 狀態 404 的 JSON 本文 `{"ok":false,"error":"not_found","message":"Not found."}`，沒有頁面。

# 5 What the page must not contain

- 不載入任何來自 app 自己 origin 以外的東西——沒有 CDN script、沒有遠端樣式表、沒有網路字型、沒有追蹤像素。
- 頁面本身不寫任何單位或係數：清單在頁面開啟時由 app 自己的單位清單填入，所以頁面提供的單位一定是 app 會換算的單位。
- 訊息區沒有數字：被拒絕的換算只顯示文字，因此不可能被當成一個值來讀。

# 6 Defects

掃描發現的、頁面不該做或做錯的事。
瀏覽器自己發出的 request，例如 `/favicon.ico`，不是頁面的缺陷；頁面自己的 script 造成的主控台錯誤才是。
顯示錯誤值的元素仍然是一個元素：它列在 1 **並且**列在這裡，同一個缺陷也寫進設計文件的 Defects。
其他缺陷只留在這張表中。

掃描沒有發現缺陷：唯一的主控台錯誤，是瀏覽器自己請求 `/favicon.ico` 得到的 404。
