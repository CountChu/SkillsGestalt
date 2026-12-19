# Task 226 - publish 的掃描加 secrets：用現成工具擋住明文密碼，不存密碼本身

**Status**：
- 完成——publish 多了 `secrets` scan：detect-secrets 加自訂 plugin 找 note 裡的明文密碼，finding 不印值，允許清單只存 SHA-1；本 repo 的 `check` 沒有 finding。

**Goal**：
- `publish_snapshot.py` 多一種 scan `secrets`：快照的檔案樹裡有明文密碼，`check` 與 `publish` 就報 finding 並停下。
  - 用現成的工具偵測，先定 detect-secrets；spike 證明它不合用時，改用 gitleaks。
  - 偵測不需要知道秘密本身：不把任何密碼寫進 keyword 檔、設定檔或任何檔；允許清單（baseline）只存 hash。
  - 只擋發佈：本機的 commit 與工作分支的歷史不在這個 task 的範圍。
  - SkillsGestalt 在自己的 `scans:` 打開它；CHANGES.md 寫一則，讓每個 Forge 自己決定要不要在 `scans:` 加上它。

**Raised**：
- 2026-12-07，一個 Forge 的每日 note 有明文密碼，而 publish 只掃 email 與 token

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 102]] - publish_snapshot.py 改成可以設定，讓 Forge 也能照 publish-gestalt、pull-gestalt 發佈快照 | 它訂了 `publish:` 的 `scans:`，新的 scan 加在同一套機制 |

## 1. 背景

- 一個 Forge 的兩篇每日 note 寫了明文密碼：一篇是網路 share 的帳密與含密碼的 `cmdkey` 指令，另一篇是 Administrator 帳號的密碼。
  - 那個 Forge 已把兩個密碼換成佔位字 `(removed; ask the team)`，目前的檔案樹沒有它們。
  - 它們仍在那個 Forge 本機的 git 歷史裡；使用者決定不改寫歷史，因為工作分支不推，publish 只推快照的檔案樹。
- `publish_snapshot.py` 的 `SCANS` 有 `email`、`privateIP`、`ado`、`home`、`token`、`keyword`，沒有一種會抓 `Password: <值>` 這種寫在文字裡的密碼。
  - 那個 Forge 的 `scans:` 只開 `email` 與 `token`。
- 曾經考慮把密碼放進 `keyword` 掃描的 keyword 檔，被使用者否決：為了擋密碼而多存一份明文，等於多一個洩漏點。
  - 原則：偵測秘密時不需要知道秘密本身；用格式與熵值偵測，允許清單只存 hash。
- 候選工具：
  - detect-secrets（Yelp）：Python，裝進 `.venv`；有關鍵字外掛（`password: xxx`、`pass=`）、高熵字串與各家 key 的格式；baseline 檔只存 hash。
  - gitleaks：單一 Go 執行檔，regex 加熵值；內建的 generic 規則偏向 key 與 token，低熵的密碼可能要自訂規則。

### 白話說明

發佈（把工作區的內容推到大家看得到的地方）之前，有一支程式會先檢查內容，例如有沒有 email 或存取用的 token（像鑰匙一樣的長字串）。
但它不會檢查一般的密碼，所以有一個工作區的筆記寫了密碼，差一點就跟著發佈出去。
這個 task 要讓那支程式多檢查一種東西：明文密碼，而且用別人做好、專門找密碼的工具。
這個工具靠「長得像密碼」的格式來找，不需要先知道密碼是什麼，所以不必為了找密碼又把密碼寫在別的檔案裡。
一句話：發佈前自動找出寫在檔案裡的密碼並停下來，而且全程不用另外存密碼。

## 2. 結論

- `publish_snapshot.py` 的 `check`、`publish` 與 `incoming` 會擋明文密碼：`secrets` scan 在預設的 `SCANS` 裡，用的 plugin 見表 1。
  - detect-secrets 內建的規則幾乎抓不到 note 裡的密碼，真正抓到的是自訂的 `NotePasswordDetector`：它看密碼前面的字，不需要知道密碼本身。
  - finding 只寫檔、行號與種類；`check --allow-secrets` 把看過、確定不是密碼的命中的 SHA-1 寫進 `secrets-allow.shared.json`，現在有 8 個，都是程式碼與例子。
  - detect-secrets 1.5.0 寫進 common 的 `requirements.txt`；CHANGES.md 有一則給 Forge。
- 留下的問題：
  - 掃一次本 repo 約 32 秒，是單一 process；慢到不能接受時再改成多個 process。
  - 只擋發佈：本機的 commit 與工作分支的歷史不在範圍，那個 Forge 歷史裡的兩個密碼沒有掃過，這是開 task 時就決定的。
  - 自訂 plugin 只認 password、passwd、pwd、「密碼」與「口令」等字，以及 `/pass:` 選項；寫成其他說法的密碼抓不到。

**表 1：`secrets` scan 的 plugin**

| Plugin | 用不用 | 原因 |
| --- | --- | --- |
| `NotePasswordDetector`（`secret_plugins.py`） | 用 | note 把密碼寫在字後面、沒有引號；spike 的 9 個假密碼全部抓到，佔位字都不報 |
| KeywordDetector | 用 | 程式碼與設定檔裡有引號的值 |
| PrivateKeyDetector、AWSKeyDetector、GitHubTokenDetector、BasicAuthDetector、JwtTokenDetector、SlackDetector、StripeDetector | 用 | 依形式找 key 與 token，誤報少 |
| HexHighEntropyString、Base64HighEntropyString | 不用 | 本 repo 有 58 個誤報，都是 hash、base64 與壓縮過的 JS；key 與 token 已由 `token` scan 擋 |
| 其他內建 plugin | 不用 | 對應的服務本 repo 沒有用到 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ detect-secrets 的安裝方式、版本，以及它能不能只掃一個 git tree（例如用 `git archive` 展開到暫存目錄，或逐檔掃描）。
- ✅ spike：用含明文密碼的舊版檔案當測試材料（從 git 歷史用 `git show` 取出，不另存），確認 detect-secrets 抓得到；再掃目前的檔案樹，數誤報。
- ✅ 佔位字（例如 `(removed; ask the team)`）會不會被當成密碼；要不要靠 baseline 或外掛設定放過。
- ✅ 各 agency 的 baseline 放哪裡、在不在 git、publish 要不要把它當 private path。

### 收集的資料

- detect-secrets 1.5.0，以 pip 裝進 `.venv`；以 Python library 逐行分析 git tree 的 blob，不必把檔展開到磁碟。
- [[261213#261213.1 - detect-secrets 抓不抓得到 note 裡的低熵密碼|spike 261213.1]]：
  - 測試材料改用造假的 note：真的舊版 note 在那個 Forge 的 git 歷史裡，不在本 repo；使用者選了不碰真的密碼。
  - 內建的規則在 `.md` 只抓到有引號的值；中文的關鍵字、`cmdkey /pass:` 與 Markdown 清單裡的值都抓不到。
  - 自訂 plugin `NotePasswordDetector` 抓到全部 9 個假密碼；佔位字以 `(`、`<`、`{` 開頭，都沒被報出。
  - 兩個熵值 plugin 在本 repo 的檔案樹有 58 個誤報，都是 hash、base64 與壓縮過的 JS，所以不用；key 與 token 已由 `token` scan 擋。
- 允許清單：根目錄的 `secrets-allow.shared.json`，在 git，只存 SHA-1；它在 EXCLUDED，不進快照。

### 要問使用者的問題

- ✅ spike 之後，detect-secrets 的誤報量能不能接受；不能時要不要改用 gitleaks。

### 使用者的回答

- 開始做時：同意從 PyPI 裝 detect-secrets 1.5.0 進 `.venv`；spike 用造假的密碼檔。
- spike 之後問了兩輪 8 題，都選建議：
  - 工具：detect-secrets 加自訂 plugin；允許清單放根目錄的 `secrets-allow.shared.json`，在 git；detect-secrets 寫進 common 的 `requirements.txt`。
  - finding 只印檔、行號與種類；加選項 `check --allow-secrets` 把目前的命中加進清單；本 task 背景的例子加進允許清單。
  - 掃樹上每個文字檔，接受約 30 秒；`secrets` 加進 `SCANS` 的預設清單。
  - Step 2 到 Step 4 一個 commit；做完先回報，結案另外問。

## 4. 要做的

- ✅ Step 1 - 做 spike，決定工具與設定。
- ✅ Step 2 - 在 `publish_snapshot.py` 加 `secrets` scan，更新它的 docstring、rule doc 與 test；plugin 在 `secret_plugins.py`；`publish_snapshot.py` 沒有另外的 rule doc，說明都在 docstring。
- ✅ Step 3 - SkillsGestalt 的 `scans:` 打開它，跑 `check` 沒有 finding；SkillsGestalt 沒有 `publish:`，所以加進 `SCANS` 的預設清單。
- ✅ Step 4 - CHANGES.md 寫一則：Forge 可以在 `scans:` 加 `secrets`，並建自己的 baseline。

## 5. 驗證

- 含明文密碼的測試材料放進一個暫存的 tree，`check` 報 finding，而 finding 不印出密碼的值。
- SkillsGestalt 目前的檔案樹跑 `check` 沒有 finding。
- 用 `git grep` 確認 repo 裡沒有任何檔存了測試用的密碼。
  - 結果：`test_publish_snapshot.py` 的 secrets case 在暫時的 repo 裡 commit 假 note，`scan` 報出 3 個 finding，每個都只有種類、沒有值；佔位字不報；加進允許清單後再掃是 0 個；21 個 case 都 PASS。
  - 結果：commit 21e73ba5 之後，本 repo 跑 `check` 是 `scan: nothing found`，exit 0。
  - 結果：`git grep` spike 用的 8 個假密碼：只有 spike 紀錄寫了 1 個，結案時改成佔位字，並從允許清單拿掉它的 hash；之後一個都沒有。

## 6. 知識

### 適合寫成新 topic

#### 用 detect-secrets 找 note 裡的密碼

- 做法：
  - 寫一個 `RegexBasedDetector` 的 plugin，以密碼前面的字找它，例如 password 或「密碼」加冒號，以及 `/pass:` 選項；值以 `(`、`<`、`{` 開頭的是佔位字，不算。
  - 以 Python library 呼叫，用 `transient_settings` 明列要用的 plugin，逐行分析文字；不用 CLI。
  - 不用兩個熵值 plugin；誤報的值由人看過後，把 SHA-1 放進允許清單，清單不存值。
- 注意：
  - 內建的 KeywordDetector 依副檔名決定規則：`.md` 與 `.txt` 的值要有引號，關鍵字只有英文，所以 note 裡的密碼幾乎都抓不到。
  - CLI 的 `--plugin` 與 `--disable-plugin` 一起用時，熵值 plugin 沒關掉，自訂 plugin 反而沒跑。
  - 文件與程式裡的例子自己也會被報出：例子寫成佔位字；名字含 secret 的變數也會被 KeywordDetector 報出。
  - 測試用的假密碼在執行時拼出來，測試檔本身才不會被掃到。
- 來源：
  - [[Task 226]] 與 spike 261213.1。

### 適合併進現有 topic

—

### 不算知識

- `publish_snapshot.py` 的 `secrets` scan 與 `--allow-secrets` 的寫法，見它的 docstring。

## 7. 日誌

### 2026-12-07

#### 當天摘要

- 開 task
  - 一個 Forge 的使用者要求把 publish 的密碼掃描交給 SkillsGestalt。
  - 範圍只到 publish，工具先定 detect-secrets 並由 spike 驗證；不存明文密碼的原則寫進 Goal。

#### 當天成果

- 狀態：尚未開始——工具先定 detect-secrets，要先做 spike 驗證它抓得到低熵的密碼、誤報不多。

### 2026-12-13

#### 當天摘要

- spike
  - 使用者同意裝 detect-secrets 1.5.0，spike 用造假的密碼檔。
  - 內建的規則幾乎抓不到 note 裡的密碼，自訂 plugin 全部抓到；改用 Python library 指定 plugin。
- 實作
  - 問了兩輪 8 題，都選建議。
  - `publish_snapshot.py` 多了 `secrets` scan 與 `check --allow-secrets`，plugin 在 `secret_plugins.py`；測試加 7 個 case，21 個都 PASS。
  - 文件與程式裡的例子也被報出：改成佔位字，或看過後加進允許清單；commit 21e73ba5，之後 `check` 沒有 finding。
- 結案
  - 問了兩輪 6 題，都選建議：結論加表 1，留下的問題只寫在結論，寫一個新 topic，先不寫進 write-topic。
  - 驗證時 `git grep` 找到 spike 紀錄寫了 1 個假密碼：改成佔位字，並從允許清單拿掉它的 hash。

#### 當天成果

- 狀態：完成——publish 多了 `secrets` scan：detect-secrets 加自訂 plugin 找 note 裡的明文密碼，finding 不印值，允許清單只存 SHA-1；本 repo 的 `check` 沒有 finding。
- commit：21e73ba5，與結案的 commit。
