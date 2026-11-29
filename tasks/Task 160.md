# Task 160 - 設計每天整理 LINE 聊天記錄的流程

**Status**：
- 完成——LineForge 的 LineWiki 能從 iMazing 的 LINE 備份取出一天、由使用者勾選、存成精選，11/17 到 11/20 都已存成精選；每天怎麼拿到新的備份，以及含個資的精選怎麼進 git，由 Task 2 @ LineForge 接手。

**Goal**：
- 每天從 iPhone 的 LINE 備份取出幾個固定聊天室一天的訊息與照片，由使用者勾出要保留的，存進 wiki vault，每天一份。
  - 照片由 AI 讀出內容，網址附上標題。
  - 保留的內容之後定期整理成 topic。
- 寫出每天的流程：拿到新的備份、取出、補上照片說明與網址標題、勾選、存成精選，以及隱私的規則。
- 使用者決定：
  - 要不要做成 skill，或寫成 app。
  - 功能放在哪個 repo，以及筆記放在哪個 wiki vault。

**Raised**：
- 2026-11-20，使用者想每天整理 LINE 的聊天記錄；先開 task 設計流程，手動試一天。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| Task 2 @ LineForge - 設計每天整理 LINE 聊天記錄的流程 | 本 task 複製成它，剩下的工作由它接手 |

## 1. 背景

- LINE 沒有自動匯出一般聊天的功能：
  - Mac 版 LINE 在聊天室的選單有「儲存聊天記錄」，存成 `.txt`；一次一個聊天室，存的是整個聊天室的記錄，不是只有當天。
  - 手機的「傳送聊天記錄」也一樣是一個聊天室一個 `.txt`。
  - LINE 的備份（iCloud、Google Drive）加密過，別的程式讀不到。
  - Messaging API 只收得到自己經營的官方帳號的訊息。
- 所以匯出要手動，之後的部分可以自動化。
- `.txt` 只有文字：照片、影片、貼圖與檔案只留一行佔位的文字，例如 `[照片]`；實際的字樣要看匯出的檔。
  照片要在聊天室裡另外存；群組的相簿與記事本也和聊天記錄分開。
  沒存下來的照片、影片與檔案，過一段時間可能就打不開，所以要在當天或幾天內存。
- `.txt` 的格式固定：一行日期，例如 `2026/11/20（週五）`，下面每一行是「時間、tab、名字、tab、訊息」；多行的訊息以引號包住。
- 存放的位置：wiki vault，路徑是 `config.yaml` 的 `wikiDir`（`SkillsLlmWiki`，在 iCloud）。
- 這個功能將來可能放在另一個 repo；產生的筆記可能放在另一個 wiki vault，或現有的 wiki vault。
  所以設計不寫死 vault 的路徑，也不依賴 SkillsGestalt 才有的檔。
- 聊天記錄有別人的個人資料與對話：原文不放進 git；哪些聊天室可以交給 AI 整理，要逐一決定。
- 上面是開 task 時的想法。
  後來改走「收集的資料」表 6 的路線 A：以 iMazing 把 iPhone 的 LINE 備份成 `.imazingapp`，直接讀裡面的 SQLite 與原圖；工具與筆記都改放在新的 workspace LineForge，見「結論」。

## 2. 結論

- 走路線 A：iMazing 的 LINE 備份是 ZIP，裡面的 SQLite 沒有加密，原圖以訊息 ID 對上；資料庫的要點見「收集的資料」的表 7。
- 不做成 skill，寫成一支 app：LineForge（`2-Areas-I/LineForge`）裡的 LineWiki（`apps/LineWiki/`），Node.js 加 Python，只用標準函式庫。
  LineForge 是一個 Obsidian vault，有自己的 git（分支 `m1`，只在本機）；路徑與聊天室都在 `config.yaml`。

**表 1：LineWiki 的各部分與做法**

| 部分 | 做法 |
| --- | --- |
| 資料 | `work/<日期>/messages.json` 是一天唯一的來源，照片在 `work/<日期>/photos/`；`work/` 不進 git |
| 取出 | `kernel.py extract <日期>`：讀 `groups` 每個聊天室那一天的訊息，照片從 `LINE.imazingapp` 取出，沒有原圖時取縮圖；發送人的名稱先查 `UserDataModel.sqlite` |
| 照片說明 | AI 看過每張新照片，寫進 `desc` |
| 網址標題 | `kernel.py titles <日期>`：YouTube 用 oEmbed，其他讀 `og:title` 或 `<title>`；取不到的留網址 |
| 勾選 | 使用者在 LineWiki（`node apps/LineWiki/server.js`，<http://127.0.0.1:3400/>）點選或用快速鍵勾，寫回 `kept` |
| 存成精選 | 按「存成精選」或 `kernel.py kept <日期>`：寫 `wiki/kept/<日期>.md`，照片只加不刪地複製到 `wiki/attachments/<日期>/`；`wiki/` 進 git |

- 每天的流程：
  1. 使用者以 iMazing 把 LINE 存成 `~/Downloads/LINE-backup/LINE.imazingapp`。
  2. 從備份重新解開 `Messages/` 到 `work/`，資料庫才會有新的訊息。
  3. `extract`、AI 寫照片說明、`titles`。
  4. 使用者在 LineWiki 勾選，存成精選。
  5. commit LineForge。

**表 2：試做的兩天**

| 日期 | 訊息 | 照片 | 保留 |
| --- | --- | --- | --- |
| 11/17 | 15 | 11（9 張只有縮圖） | 3 則 |
| 11/18 | 7 | 6 | 2 則 |
| 11/19 | 14 | 6 | 10 則 |
| 11/20 | 55（含 Narwal 8 則） | 24 | 30 則 |

- 留下的問題：
  - 每天怎麼拿到新的備份還沒定：一次 `.imazingapp` 要一個小時以上，見「要收集的資料」。
  - 11/20 的精選含使用者的訂單編號、姓名、地址與電話；11/17 到 11/19 的精選與重存的 11/20 還沒 commit，等使用者決定。
  - 保留的內容還沒整理成 topic。
  - 這些問題由 Task 2 @ LineForge 接手。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⊘ 目前這一版 Mac 版 LINE「儲存聊天記錄」的實際格式：日期行、訊息行、多行訊息、貼圖、照片、檔案、收回的訊息、記事本與相簿的通知各長什麼樣子。
  ——改走路線 A，不用 Mac 版 LINE 匯出。
- ⊘ 存出的 `.txt` 是整個聊天室，還是只有目前載入的部分。
  ——改走路線 A，不用 Mac 版 LINE 匯出。
- ✅ 一天的記錄大約多少行、多少字，整理時要花多少 token：11/17 到 11/20 一天 7 到 55 則；token 沒有量。
- ⊘ Mac 版 LINE 存照片的方式：在哪裡一次選取一天的照片、存出的檔名有沒有日期與時間、能不能對上 `.txt` 裡那一行 `[照片]` 是誰、何時傳的。
  ——改走路線 A，不用 Mac 版 LINE 匯出。
- ✅ 一天大約幾張照片，AI 讀圖要花多少 token：一天 6 到 24 張；token 沒有量。
- ⊘ 確認「收集的資料」表 5 的匯出與存照片的做法：選單的實際名稱與位置；目前還沒確認。
  ——改走路線 A，不用 Mac 版 LINE 匯出。
- ✅ iMazing 的試用版能不能以「Manage Apps → LINE → Back Up」匯出 `.imazingapp`：官方頁面沒說禁止或限制，但還沒實測。
  已實測，可以。
- ⊘ 由 Task 2 @ LineForge 接手。
  每天拿到新備份的做法：iMazing 整機的增量備份要多久、每次要不要在 iPhone 輸入密碼、從快照取出 LINE 要多久。

### 收集的資料

- 自動匯出：Mac 版 LINE 26.6.0 沒有 AppleScript 指令，程式不能直接叫它匯出；唯一可行的是以 macOS 的 UI 自動化（AppleScript 的 System Events）模擬點選。
  - 要使用者在系統設定的「隱私權與安全性 → 輔助使用」允許執行 script 的程式。
  - 執行時 LINE 要開著、已登入，螢幕不能鎖定；可以用 launchd 排程，但電腦睡眠時不會跑。
  - LINE 改版時選單一變，script 就要改；每次存的仍是整個聊天室，還是要切出新的部分。
  - 本機的 LINE 資料在 `~/Library/Containers/jp.naver.line.mac/`，加密過；解密可能違反使用條款，不採用。
- 網路上沒有自動匯出 Mac 版 LINE 的現成工具；解析 `.txt` 的工具見表 3，多半假設英文或日文介面，只能參考。
- 更正：把 bot 加進群組，它收得到群組裡的訊息；限制是要能把 bot 加進群組、成員都看得到它、只收得到加入之後的訊息。
- Gemini 另外提出 4 個 GitHub 專案與三條路線；專案以 `gh` 查過都存在，見表 4，路線見表 6。

**表 3：解析 `.txt` 的現成工具**

| 工具 | 做什麼 | 適不適合 |
| --- | --- | --- |
| [linelog2py](https://pypi.org/project/linelog2py/)（Python） | 解析匯出的 `.txt`，做文字分析 | 只能參考：要求匯出時 LINE 的語言是英文或日文 |
| [LineTextParser](https://pypi.org/project/linetextparser)（Python） | 把 `.txt` 轉成 Python 能讀的格式 | 文件是日文，要試能不能讀中文介面的格式 |
| [Line-Parser](https://github.com/mauhcs/Line-Parser)（Python） | 轉成 CSV 再分析，為 Pythonista 寫的 | 參考用 |
| [line-chat-parser](https://npmjs.org/package/line-chat-parser)（JavaScript） | 解析 `.txt` | 語言不合，只能參考 |

**表 4：Gemini 提出的 GitHub 專案（查詢時的實況）**

| 專案 | 做什麼 | 語言、星數、授權、最後更新 | 適不適合 |
| --- | --- | --- | --- |
| [zeuikli/line-cheater](https://github.com/zeuikli/line-cheater) | 讀 iPhone 備份的 LINE，匯出 HTML、JSON 與附件清單，圖文對應完整 | Rust、140 顆星、沒有寫授權、查詢時約 3 個月前更新 | 可以拿來用；沒有授權，不能改寫後放進 repo |
| [goodkavin/line-chat-export](https://github.com/goodkavin/line-chat-export) | 在 macOS 讀 iPhone 的 Finder 備份，輸出 CSV 與 HTML | Python、1 顆星、MIT、查詢時約 7 個月前更新 | 授權清楚，適合參考或改寫；用的人少，要自己驗證 |
| [yung13yubabie/line-summary](https://github.com/yung13yubabie/line-summary) | 從 Windows 版 LINE 的記憶體取出金鑰，解密本機資料庫，附 MCP server | Python、42 顆星、沒有寫授權、查詢時約 1 個月前更新 | 不適用：只支援 Windows，也有違反使用條款的風險 |
| [kkdai/linebot-file](https://github.com/kkdai/linebot-file) | 把 bot 拉進群組，自動把照片與檔案備份到 Google Drive | Go、27 顆星、Apache-2.0、查詢時約 3 個月前更新 | 只收得到加入之後的訊息，成員都看得到 bot |

**表 5：匯出與存照片的做法（還沒確認）**

| 工作 | 做法 |
| --- | --- |
| 匯出聊天記錄 | 聊天室右上角的選單（`≡` 或 `⋯`）→「儲存聊天記錄」→ 存到 `~/Downloads`，檔名通常是 `[LINE] 夢見財神來找我.txt`；找不到時，在聊天室列表按右鍵找，或用手機的「傳送聊天記錄」 |
| 存照片 | 同一個選單 →「照片・影片」→ 找到那一天，按住 `⌘` 多選 → 儲存到 `~/Downloads/LINE-夢見財神來找我/<日期>/`；不能多選時，一張一張點開後按右鍵儲存 |

**表 6：三條路線**

| 路線 | 做法 | 優點 | 缺點 |
| --- | --- | --- | --- |
| A：讀 iPhone 備份 | 以 Finder 在 Mac 上做 iPhone 本機備份，取出 LINE 的資料庫與照片，依訊息對上照片 | 圖文對應最準，不必每天手動匯出 | 要有 iPhone 並定期備份；備份有整支手機的資料，只能用本機工具處理 |
| B：解密電腦版資料庫 | 從執行中的 LINE 取出金鑰，解密本機資料庫 | 不動手機，可以排程 | Mac 版沒有現成工具、門檻高、有違反使用條款的風險；不採用 |
| C：時間比對 | 手動匯出 `.txt`、另存照片，再以 script 依時間把照片對回 `[照片]` 那一行 | 最簡單，不碰資料庫；是目前的計畫 | 同一分鐘連發幾張照片時，順序可能對錯 |

- 路線 A 的兩個工具都只讀 iPhone 上 LINE 的備份，讀不到 Mac 版 LINE 的資料（`~/Library/Containers/jp.naver.line.mac/`，加密過）；兩者都要 iPhone。
  - line-chat-export 讀 Finder 的加密備份，Mac 版 LINE 只用來補貼圖的圖檔；做法與限制見表 8。
  - line-cheater 讀 iMazing 匯出的 `.imazingapp`，或解開的 LINE 備份資料夾；做法與限制見表 9。
  - 兩者的對照見表 10；路線 A 會用到的 iMazing 見表 11。
- line-cheater 的主要用途是刪掉舊附件後產生新的 `.imazingapp`，再以 iMazing 還原回手機；本 task 只用讀取與匯出，不做還原。

- 以使用者的 LINE 備份試路線 A 的結果見表 7：不必解開整份備份，也不必用 line-cheater，只用 `unzip` 與 Python 的 `sqlite3` 就讀得出訊息，原圖以訊息的 ID 直接對上。

**表 7：路線 A 的試讀結果**

| 項目 | 結果 |
| --- | --- |
| 備份檔 | `~/Downloads/LINE-backup/LINE.imazingapp`，約 6.3 GB，是 ZIP，含 43,735 個檔；不是增量，每次都是 LINE 的全部資料 |
| 磁碟空間 | 只剩約 20 GB，所以只解開 `Messages/` 資料夾（`Line.sqlite` 約 87 MB），照片用 `unzip -p` 一張一張取出 |
| 找到群組 | 群組名稱不在 `Line.sqlite` 的 `ZGROUP`，而在 `UnifiedGroup.sqlite` 的 `ZUNIFIEDGROUP`；它的 `ZID` 等於 `Line.sqlite` 的 `ZCHAT.ZMID` |
| 訊息 | `ZMESSAGE`：`ZTIMESTAMP`（毫秒）、`ZSENDER`（`ZUSER` 的 Z_PK，自己傳的是空值）、`ZCONTENTTYPE`（0 文字、1 照片）、`ZTEXT`；文字都讀得到，沒有加密 |
| 發送人的名稱 | 先查 `UserDataModel.sqlite` 的 `ZUSER`（以 `ZMID` 對上），查不到才用 `Line.sqlite` 的 `ZUSER.ZNAME`；`Line.sqlite` 對不是好友的群組成員常只記「不明」（共 454 人，`ZISUNREGISTERED` 是 1），真正的名稱在 `UserDataModel.sqlite` |
| 官方帳號 | 和官方帳號的一對一聊天不是群組：名稱在 `UserDataModel.sqlite` 的 `ZUSER.ZNAME`，它的 `ZMID` 就是 `ZCHAT.ZMID`；例如 Narwal 雲鯨台灣 |
| 群組的量 | 5,382 則訊息，其中 2,756 張照片；試作的那一天有 47 則訊息、24 張照片、6 位發送人 |
| 原圖 | 在 `Container/Library/Application Support/PrivateStore/<P_id>/Message Attachments/<群組的 ZID>/<訊息的 ZID>.jpg`，以訊息的 ID 直接對上；試作那一天的 24 張全都有，2560 × 1440，共約 16 MB |
| 沒有原圖的照片 | 近半年約一到兩成的照片沒有原圖，只有縮圖（`Message Thumbnails/<群組的 ZID>/<訊息的 ZID>.thumb`，JPEG，384 × 216）；多半是手機上沒點開過的照片；`extract` 這時改存縮圖，標上 `thumbnail` |
| 產物 | 那一天的訊息存成 `work/<日期>/messages.json`，原圖存成 `work/<日期>/photos/<時分秒>_<訊息 ID>.jpg` |

**表 8：line-chat-export 的做法與限制**

| 項目 | 內容 |
| --- | --- |
| 輸出 | 每個聊天室一份 HTML 與一份 CSV，另有總目錄；CSV 一則訊息一列，有到秒的時間、發送人、訊息類型、文字與照片附件的路徑 |
| 需要 | iPhone、Finder 的「加密本機備份」，每次執行輸入備份的密碼；Python 3.11 以上 |
| 照片 | 只取出縮圖（最大約 400 px），不是原圖；原圖在備份裡，但難以對回訊息 |
| 每次的處理量 | 整個帳號的快照；作者的例子是 1.3 GB 的備份、200 萬則訊息，加縮圖要 15 到 60 分鐘 |
| 版本 | 資料庫的結構照 iOS 18、LINE 14.x 寫死，LINE 改版後可能失效 |
| 其他 | 語音訊息只有文字佔位；太舊的媒體 LINE 自己標成 EXPIRED；iOS 的 LINE 資料庫本身沒有加密，只有 Finder 備份那一層 |

**表 9：line-cheater 的做法與限制**

| 項目 | 內容 |
| --- | --- |
| 形式 | 桌面版、網頁版、Python CLI（只用標準函式庫）與 Rust CLI；CLI 有 `inspect`、`snapshot`、`index`、`search`、`timeline`、`messages` 等指令，適合自動化 |
| 輸出 | 網頁版匯出 HTML、JSON 與附件清單 |
| 照片 | 把附件和 `Line.sqlite` 的訊息比對，原圖與縮圖都能標出發送人與時間 |
| 需要 | iPhone；iMazing 匯出的 `.imazingapp`，或解開的 LINE 備份資料夾 |
| 隱私 | 網頁版不上傳備份；顯示外部圖片或連結預覽時，瀏覽器可能連到 LINE 的 CDN 或原網站 |
| 其他 | 沒有寫授權：可以拿來用，不能改寫後放進 repo；作者在 hiraku.dev 有中文教學 |

**表 10：line-cheater 與 line-chat-export 的對照**

| 項目 | line-cheater | line-chat-export |
| --- | --- | --- |
| 照片 | 原圖與縮圖都對得上訊息 | 只有縮圖 |
| 來源 | iMazing 的 `.imazingapp` 或解開的資料夾 | Finder 的加密備份，不必用 iMazing |
| 自動化 | Python CLI 與 Rust CLI | Python CLI |
| 輸出 | HTML、JSON、附件清單 | HTML、CSV |
| 授權 | 沒有寫 | MIT |
| 使用的人 | 140 顆星 | 1 顆星 |

**表 11：iMazing 的費用與試用**

| 項目 | 內容 |
| --- | --- |
| 試用版 | 免費下載、不必註冊；每類資料限制傳輸與匯出的數量，例如照片 50 張、訊息 25 則、安裝或還原 App 25 次 |
| 備份與還原 | 官方說個人使用的備份免費，還原要付費；本 task 不做還原 |
| 匯出 `.imazingapp` | 官方頁面沒說試用版禁止或限制，看起來做得到；還沒實測 |
| 付費方案 | 只有訂閱制，每年續訂；個人訂閱最多 20 支裝置，電腦不限，Mac 與 Windows 共用；價格沒有查到可靠的數字 |

### 要問使用者的問題

- ✅ 要整理的群組清單，以及每個群組可不可以交給 AI 整理。
- ✅ 原文存在哪裡：本機、不同步的資料夾，或也放在 vault 裡。
- ✅ wiki vault 在 iCloud 會同步；整理後的筆記放在那裡可不可以。
- ✅ 你的 LINE 主要帳號是不是在 iPhone 上。
- ✅ 走表 6 的路線 A 還是路線 C；選路線 A 時，先試 goodkavin 或 line-cheater。
- ✅ 要不要先用 iMazing 的試用版把 LINE 備份成 `.imazingapp`，再以 line-cheater 試讀「夢見財神來找我」，確認原圖對得上，再決定付不付費。
- ✅ 每天的筆記格式：例如每個群組一節，節裡依「重點、待辦與約定、連結與檔案」分項。
- ✅ 累積成 topic 時，是每天就寫，還是另外定期用 write-topic 整理。
- ✅ 功能放在哪個 repo：已有的 repo 或新開的 Forge。
- ⊘ 做成 skill 時放在哪個 skill group：不一定是 `common`。
  ——不做成 skill，寫成 app。
- ✅ 筆記放在哪個 wiki vault，以及 config 裡給它路徑的值叫什麼，例如 `lineWikiDir`，沒有設定時用 `wikiDir`。
- ⊘ 由 Task 2 @ LineForge 接手。
  每天拿到新備份的做法：iMazing 整機增量備份後取出 LINE，或每天走路線 C、定期走路線 A。
- ⊘ 由 Task 2 @ LineForge 接手。
  含個資的精選怎麼進 LineForge 的 git：照樣 commit、取消勾選那一則，或遮掉個資。

### 使用者的回答

- 聊天室：幾個固定的群組，清單在做的時候再定。
- 用途：回顧當天的重點、追蹤待辦與約定、累積成知識（topic）、保留分享的連結與檔案。
- 裝置：主要用 Mac 版 LINE。
- 存放：wiki vault 裡的 `LINE/` 資料夾，每天一份；原文另存在本機，不進 git。
  試作先放現有的 wiki vault（`wikiDir`）。
  後來改成 LineForge 的 `wiki/kept/`。
- 形式：先手動試一天，再決定要不要做成 skill。
- repo 與 vault：功能將來可能放在另一個 repo，筆記可能放在另一個 wiki vault；兩者都還沒定。
  - task 先留在 SkillsGestalt；決定 repo 之後再移過去，移走時照 task-rules.md 把號碼加進空號。
  - vault 的路徑不寫死，由 config 的一個值給。
  - 不依賴 SkillsGestalt 才有的檔，只用 skill group 裡的檔，搬到別的 Forge 也能跑。
  - 做成 skill 時放在哪個 skill group，也待決定。
- 試作的群組：「夢見財神來找我」，可以交給 AI 整理；其他群組之後再定。
  後來 `groups` 加上 Narwal 雲鯨台灣。
- 原文：試作時先留在 `~/Downloads`。
  後來改成 `LineForge/work/`，不進 git。
- 整理後的筆記放在 iCloud 上的 SkillsLlmWiki 可以；後來決定筆記也附上當天的原文，放在折疊區塊。
  再後來筆記改放 LineForge 的 vault。
- topic：每天的筆記只列出可以寫成 topic 的內容，之後定期用 write-topic 整理。
- LINE 的主要帳號在 iPhone 上；先以 iMazing 的試用版試路線 A：
  - 使用者自己從 imazing.com 下載並安裝 iMazing。
  - `.imazingapp` 存在 `~/Downloads/LINE-backup/`，不進 git。
  - line-cheater 用 Python CLI：AI 把它 clone 到 scratchpad，讀過程式之後才執行。
  - 只看「夢見財神來找我」；其他聊天室只列名稱來找到它，不讀內容。
  - 試讀的產物（snapshot、index）放在 `~/Downloads/LINE-backup/work/`；試完由使用者決定要不要刪。
    後來搬到 `LineForge/work/`。
- 筆記的格式（試作時的當天筆記；後來當天的 md 不再存，這些格式留給精選檔，見「勾完之後」）：
  - 先試過依序分成重點、待辦與約定、照片內容、連結與檔案、可以寫成 topic 的；看過之後改成和聊天室一樣的順序，不分節。
  - 每則訊息一個清單項：時間、發送人與內容；文字寫原文，照片寫 AI 讀出的內容，縮圖放在下一行；連續的照片也是每張一項。
  - 每兩則訊息之間空一行，同一人連續的幾則也一樣，每則都寫發送人；照片的說明和縮圖之間不空行，原文裡的空行照原樣保留。
  - 每則訊息前有一個未勾的 checkbox（`- [ ] 時間 發送人：內容`），使用者勾選表示這則保留；沒勾的之後怎麼處理，在 Step 4 決定。
  - 網址寫成 `<網址>`，在 Obsidian 裡可以點；全形冒號後面緊接的網址，不加角括號就不會變成連結。
  - 網址取得到標題的，寫成 `[標題](網址)`，只顯示標題；YouTube 用 oEmbed，其他網站讀 `og:title` 或 `<title>`；取不到的留 `<網址>`。
    由 `kernel.py titles <日期>` 寫進筆記，app 也顯示成標題。
  - 照片複製到 vault 的 `LINE/attachments/<日期>/`，筆記以縮圖的大小嵌入。
  - 寫 LINE 上的顯示名稱。
  - 試作只寫 frontmatter：日期、群組、訊息數、照片數；不套 MD report 的標準 header，做成 skill 時再套。
  - 筆記含當天的原文：先試過附在最後的折疊區塊，改成依時間順序之後，正文本身就是原文；這一項改了先前「筆記不含原文」的決定。
- checkbox 的功能寫成 app：
  - workspace 是 `2-Areas-I/LineForge`，app 叫 LineWiki，放在 `LineForge/apps/LineWiki/`。
  - 筆記的 vault 是 `LineForge/wiki/`；原本每天的筆記放在 `wiki/dates/<日期>.md`，後來移出 vault，vault 只放精選，見「勾完之後」；試作的筆記與 24 張照片曾複製進去，SkillsLlmWiki 裡的留著，等 app 能用了再決定要不要刪。
  - 先只建目錄，不照 forge-setup.md 裝成完整的 Forge；LINE 的原始資料不進 git。
  - git：LineForge 有自己的 repo，分支 `m1`，只在本機，沒有 remote；`.gitignore` 排除 `work/`、`.venv/`、`__pycache__/`、`.DS_Store` 與 `.obsidian/workspace.json`；`wiki/kept/` 進 git；`.git` 和 SkillsGestalt 一樣設 `com.apple.fileprovider.ignore#P`，Dropbox 不同步。
  - `LineForge/config.yaml` 記下路徑，key 用 camelCase、旁邊加英文註解、路徑以 `~` 開頭：`backupFile`（`~/Downloads/LINE-backup/LINE.imazingapp`）、`workDir`（`work`，在 LineForge 裡）、`wikiDir`（`wiki`）、`keptDir`（`wiki/kept`，原本是 `datesDir`）、`attachmentsDir`（`wiki/attachments`）、`groups`（清單）、`host` 與 `port`；備份留在 Dropbox 外面。
  - VS Code：`LineForge.code-workspace` 打開 LineForge 與 SkillsGestalt 兩個資料夾，`.vscode/settings.json` 讓 Python 用 `LineForge/.venv`；`.venv` 先建成空的，不裝套件；Node.js 的格式化等 app 的設計定了再設。
- LineWiki 的第一版：
  - 直接手寫，不用 imp-app，也不先寫設計文件。
  - 要 app 而不只在 Obsidian 勾，是為了勾得比較快、勾完自動處理、跨天跨群組看，以及之後接上取出與整理；第一版只做勾選的畫面，筆記仍由 AI 寫。
  - 勾選直接寫回筆記的 `[x]`，和在 Obsidian 裡勾一樣；勾完之後的處理等用過幾天再定。
  - 操作：點整則就切換勾選；鍵盤快速鍵；照片點開看大圖；可以只看已勾或未勾的。
  - 一天一個檔，每個群組是一節；app 以日期切換。
    後來改成 `work/<日期>/messages.json`，見「勾完之後」。
  - 筆記的格式跟著改：標題是 `# <日期>`，每個群組一節 `## <群組>`，節的第一行寫訊息數與照片數；frontmatter 只留 `date` 與 `groups`。
  - `node server.js`，port 3400，只聽 127.0.0.1；port 與 host 寫進 `config.yaml`。
- 勾完之後：
  - 另存精選：勾的訊息寫成 `wiki/kept/<日期>.md`，勾選的照片複製到 `wiki/attachments/<日期>/`（原本是 `wiki/kept/attachments/<日期>/`）；由 `kernel.py kept <日期>` 與 app 上方的「存成精選」按鈕產生，每次整個重寫精選檔，但照片只加不刪，因為 topic 也會用同一張照片；`config.yaml` 有 `attachmentsDir`，Obsidian 的附件位置也設成 `wiki/attachments`。
  - 精選檔：frontmatter 有 `date`、`groups`、`kept`；`# <日期>`，每個群組一節，節的第一行寫「保留 N 則，共 M 則」；訊息是一般清單，沒有 checkbox，其他照當天筆記的格式。
  - `wiki/` 不再放當天的全部訊息：`work/<日期>/messages.json` 是那一天唯一的來源，每天一個檔，每則訊息有 `group`，另加 AI 讀出的照片內容 `desc`、連結與標題 `links`、勾選 `kept`；app 直接讀寫它，照片讀 `work/<日期>/photos/`。
  - 存完，app 顯示存了幾則與幾張照片，並附一個在 Obsidian 打開精選檔的連結；勾選改過時提示要再存一次。
  - Obsidian：`.obsidian/` 放在 LineForge 根目錄，整個 LineForge 是 vault，和 InvestForge 一樣；從 InvestForge 複製 `app.json`、`appearance.json`（GitHub Theme、顯示 ribbon）、`core-plugins.json`、社群外掛 unhide 與 `themes/GitHub Theme/`；`work/`、`.venv/` 不排除；精選檔仍在 `wiki/kept/`。
  - 取出：`kernel.py extract <日期>` 從 `work/` 裡解開的資料庫讀出 `groups` 每個聊天室那一天的訊息，照片從 `LINE.imazingapp` 直接讀出，寫進 `work/<日期>/`；已經在 `messages.json` 的訊息保留 `desc`、`links` 與 `kept`；新照片的 `desc` 由 AI 看過照片後寫。
  - `groups` 有夢見財神來找我與 Narwal 雲鯨台灣。
  - 原本的 `2-Areas-I/LineWiki`（`linewiki.py`、`.obsidian/`、`output/`）保留原處，新的 app 從頭寫。
- 照片很重要，加進流程：
  - 存在 `~/Downloads`，和原文一樣，每天一個資料夾，例如 `~/Downloads/LINE-夢見財神來找我/2026-11-20/`。
    後來改成 `work/<日期>/photos/`，精選的照片在 `wiki/attachments/<日期>/`。
  - 筆記裡由 AI 讀照片，把內容寫成文字，再附上照片的連結。
  - 照片怎麼對上它在聊天裡的那一行（誰、何時傳的），看過存出的檔名與時間再決定。
    後來以訊息 ID 對上原圖。
  - 只存照片；影片與檔案只在筆記記下檔名。
  - 群組的相簿與記事本先不納入，試作只看聊天室。

## 4. 要做的

- ✅ Step 1 - 試路線 A：使用者裝好 iMazing 試用版，以「Manage Apps → LINE → Back Up」把 LINE 存成 `~/Downloads/LINE-backup/` 裡的 `.imazingapp`；AI 讀過 line-cheater 的 Python CLI 之後，以它讀出「夢見財神來找我」的訊息與照片，確認原圖對得上；不行時改走路線 C，以 Mac 版 LINE 匯出記錄並另存照片。
- ✅ Step 2 - 問完「要問使用者的問題」。
- ✅ Step 3 - 以一支 scratchpad 裡的 script 切出那一天、去掉雜訊，把照片對上聊天裡的那一行，再由 AI 讀文字與照片整理，寫出一份 `LINE/<yyyy-mm-dd>.md` 的試作，請使用者看。
- ✅ Step 4 - 依使用者的意見改格式，寫出每天的流程：匯出、存照片、只取新的部分、整理、存放，以及隱私的規則。
  - ✅ 取出、照片說明、網址標題、勾選與存成精選的流程寫在「結論」；11/17 到 11/20 都跑過。
  - ⊘ 由 Task 2 @ LineForge 接手。
    決定每天怎麼拿到新的備份：試出 iMazing 整機增量備份要多久、要不要每次輸入密碼，再和使用者決定。
  - ⊘ 由 Task 2 @ LineForge 接手。
    決定含個資的精選怎麼進 LineForge 的 git，再 commit 11/17 到 11/19 的精選與重存的 11/20。
- ✅ Step 5 - 使用者決定要不要做成 skill，以及放在哪個 repo、哪個 skill group、哪個 wiki vault；做成 skill 的話開 sub task，task 要移到別的 repo 的話照 task-rules.md 移。
  - ✅ 不做成 skill，改寫成一支 Node.js 加 Python 的 app LineWiki，放在新的 workspace LineForge；目錄已建好，見「使用者的回答」。
  - ✅ 設計 LineWiki 的第一版：只做勾選的畫面，見「使用者的回答」。
  - ✅ 寫第一版的 LineWiki，用 2026-11-20 的筆記試。
  - ✅ 決定勾完之後怎麼處理：另存精選，見「勾完之後」。

## 5. 驗證

- 使用者在 LineWiki 勾過幾天並存成精選，認可精選檔的格式：11/17 到 11/20 都已存成精選。
- 同一天重新 `extract`，已寫的 `desc`、`links` 與 `kept` 都保留：重取 11/20，原本的 47 則一則都沒變。
- 新的一天照「結論」的每天流程，從新的備份做到精選：還沒做，要先定每天的備份；由 Task 2 @ LineForge 接手。
- LINE 的原始資料沒有進 git：`work/` 在 LineForge 的 `.gitignore`；精選只在 LineForge 的 vault。
- 程式沒有寫死的路徑，也沒有用到 SkillsGestalt 才有的檔：路徑都由 `LineForge/config.yaml` 給。

## 6. 知識

### 適合寫成新 topic

- **從 iPhone 的 LINE 備份讀出聊天記錄**：iMazing 的 `.imazingapp` 是 ZIP，`Messages/` 裡的 SQLite 沒有加密；群組在 `UnifiedGroup.sqlite`，訊息在 `Line.sqlite` 的 `ZMESSAGE`，名稱先查 `UserDataModel.sqlite`，原圖在 `Message Attachments/<聊天室>/<訊息 ID>.jpg`，沒點開過的只有縮圖。
  來源：本 task「收集的資料」的表 7。

### 適合併進現有 topic

—

### 不算知識

- LineForge 與 LineWiki 的路徑、port 與檔案的分工。
- YouTube 的私人影片取不到標題：oEmbed 回 403，影片頁的狀態是 `LOGIN_REQUIRED`。

## 7. 日誌

### 2026-11-20

#### 當天摘要

- 提出
  - 使用者想每天整理 LINE 的聊天記錄；討論了匯出、整理、存放三段與隱私，問了 6 個問題。
- repo 與 vault 可能不同
  - 功能將來可能放在另一個 repo，筆記可能放在另一個 wiki vault；vault 路徑由 config 給，不依賴 SkillsGestalt 才有的檔。
- 開始試作
  - 試作的群組是「夢見財神來找我」，原文先留在 `~/Downloads`，筆記放在 SkillsLlmWiki，topic 定期以 write-topic 整理。
- 照片加進流程
  - `.txt` 只有文字；照片另外存在 `~/Downloads` 每天一個資料夾，由 AI 讀成文字並附連結。

#### 當天成果

- 狀態：進行中——試作的群組與存放方式已定，等使用者匯出第一份記錄。

### 2026-11-21

#### 當天摘要

- 自動匯出、現成工具與三條路線
  - 記下自動匯出、現成工具、匯出與存照片的做法與三條路線，見「收集的資料」的表 3 到表 6。
- line-cheater、line-chat-export 與 iMazing
  - 兩個工具都只讀 iPhone 上 LINE 的備份；iMazing 的試用版就能匯出 `.imazingapp`，見表 8 到表 11。
- 選定先試路線 A
  - LINE 的主要帳號在 iPhone 上，先以 iMazing 的試用版試路線 A。
- 試路線 A
  - 存出約 6.3 GB 的 `LINE.imazingapp`，只解開 `Messages/`，讀出試作那一天的 47 則訊息與 24 張原圖；Step 1 完成。
- 第一天的試作
  - 寫出 SkillsLlmWiki 的 `LINE/2026-11-20.md`；Step 2 與 Step 3 完成。
- 改成和聊天室一樣的順序
  - 筆記依時間排列，每則一個清單項。
- 換發送人時空一行
  - 最後改成每兩則之間都空一行。
- 網址可以點
  - 網址寫成 `<網址>`。
- 每則加上 checkbox
  - 47 則都加上未勾的 checkbox。
- LineForge 與 LineWiki
  - checkbox 的功能改寫成 Node.js 加 Python 的 app LineWiki，放在新的 workspace LineForge。
- LineForge 的 config
  - `LineForge/config.yaml` 記下備份、工作目錄、vault 與群組。
- LineForge 的 VS Code
  - 建好 `LineForge.code-workspace`、`.vscode/settings.json` 與 `.venv`。
- config 改成 groups 與 work
  - `groupName` 改成清單 `groups`，`work/` 搬進 LineForge。
- 設計 LineWiki
  - 問了 8 個問題，定下第一版的範圍，見「使用者的回答」。
- 第一版的 LineWiki
  - 寫好 `server.js`、`kernel.py` 與 `public/index.html`；在瀏覽器試過勾選、篩選、大圖與 API 的防護。
- 網址顯示標題
  - `kernel.py` 加上 `titles`；私人影片取不到標題，留原網址。
- 改用 UserDataModel.sqlite 的名稱
  - 發送人的名稱先查 `UserDataModel.sqlite`，規則記進表 7。
- 勾完之後
  - 勾的訊息另存成 `wiki/kept/<日期>.md`，`messages.json` 是一天唯一的來源，`wiki/dates/` 移到垃圾桶。
- LineForge 的 Obsidian
  - 整個 LineForge 是 vault，佈景主題用 GitHub Theme。
- LineForge 的 git
  - 分支 `m1`、只在本機，`.git` 不給 Dropbox 同步；每次建立 Forge 都建 `.obsidian` 的事，開了 [[Task 164]]。
- 照片移到 wiki/attachments
  - 照片放在 `wiki/attachments/<日期>/`，存成精選只加不刪。
- 加上 Narwal 雲鯨台灣與 2026-11-19
  - `kernel.py` 加上 `extract`；`groups` 加上官方帳號 Narwal 雲鯨台灣。
- 11/19 勾好，建立 2026-11-18
  - 含個資的精選先不 commit，等使用者決定。
- 建立 2026-11-17
  - 沒有原圖的照片改取 LINE 的縮圖。
- 更新 task 160
  - Status、Goal、結論、規劃、要做的、驗證與知識都對齊現況；Step 5 完成。

#### 當天成果

- 狀態：進行中——LineForge 的 LineWiki 能從 iMazing 的 LINE 備份取出一天、由使用者勾選、存成精選，11/17 到 11/20 都已存成精選；還要決定每天怎麼拿到新的備份，以及含個資的精選怎麼進 git。
- LineForge 的 LineWiki 能從備份取出一天、勾選、存成精選；11/17 到 11/20 都已存成精選，數量見「結論」的表。
- 不做成 skill；功能與筆記都在 LineForge。
- LineForge 的 commit `1289ccf`、`2f8d21b`、`423fce3` 與 `7f808be` 只在本機的 repository。
- 留下的問題：每天怎麼拿到新的備份，以及含個資的精選怎麼進 git。

### 2026-11-22

#### 當天摘要

- 每天的備份
  - 使用者問每天怎麼拿到新的備份：iOS 的整機備份是增量的，但不能只選 LINE；說明了以 iMazing 或 Finder 做第一次不加密的整機備份。
- 移到 LineForge
  - 使用者要把本 task 複製成 Task 2 @ LineForge，由它接手，本 task 結案；問了 8 個問題。

#### 當天成果

- 狀態：完成——LineForge 的 LineWiki 能從 iMazing 的 LINE 備份取出一天、由使用者勾選、存成精選，11/17 到 11/20 都已存成精選；每天怎麼拿到新的備份，以及含個資的精選怎麼進 git，由 Task 2 @ LineForge 接手。
- 本 task 整份複製成 Task 2 @ LineForge；剩下的每天的備份與含個資的精選進 git 都標 ⊘，由它接手。

### 2026-11-27

#### 當天摘要

- 改格式
  - 2 張表格補上 `**表 N：<name>**` 名稱行，表格的內容沒有改（[[Task 158.4]]）。
  - 表號照表格在檔案中的位置重編，內文引用的表號跟著改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——LineForge 的 LineWiki 能從 iMazing 的 LINE 備份取出一天、由使用者勾選、存成精選，11/17 到 11/20 都已存成精選；每天怎麼拿到新的備份，以及含個資的精選怎麼進 git，由 Task 2 @ LineForge 接手。
