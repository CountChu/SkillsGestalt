# Task 226 - publish 的掃描加 secrets：用現成工具擋住明文密碼，不存密碼本身

**Status**：
- 尚未開始——工具先定 detect-secrets，要先做 spike 驗證它抓得到低熵的密碼、誤報不多。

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

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ detect-secrets 的安裝方式、版本，以及它能不能只掃一個 git tree（例如用 `git archive` 展開到暫存目錄，或逐檔掃描）。
- ⬜ spike：用含明文密碼的舊版檔案當測試材料（從 git 歷史用 `git show` 取出，不另存），確認 detect-secrets 抓得到；再掃目前的檔案樹，數誤報。
- ⬜ 佔位字（例如 `(removed; ask the team)`）會不會被當成密碼；要不要靠 baseline 或外掛設定放過。
- ⬜ 各 agency 的 baseline 放哪裡、在不在 git、publish 要不要把它當 private path。

### 收集的資料

—

### 要問使用者的問題

- ⬜ spike 之後，detect-secrets 的誤報量能不能接受；不能時要不要改用 gitleaks。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 做 spike，決定工具與設定。
- ⬜ Step 2 - 在 `publish_snapshot.py` 加 `secrets` scan，更新它的 docstring、rule doc 與 test。
- ⬜ Step 3 - SkillsGestalt 的 `scans:` 打開它，跑 `check` 沒有 finding。
- ⬜ Step 4 - CHANGES.md 寫一則：Forge 可以在 `scans:` 加 `secrets`，並建自己的 baseline。

## 5. 驗證

- 含明文密碼的測試材料放進一個暫存的 tree，`check` 報 finding，而 finding 不印出密碼的值。
- SkillsGestalt 目前的檔案樹跑 `check` 沒有 finding。
- 用 `git grep` 確認 repo 裡沒有任何檔存了測試用的密碼。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-07

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 開 task

- 一個 Forge 的使用者要求把 publish 的密碼掃描交給 SkillsGestalt。
- 範圍只到 publish，工具先定 detect-secrets 並由 spike 驗證；不存明文密碼的原則寫進 Goal。
