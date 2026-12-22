# Task 258 - publish_snapshot 的 secrets scan 在 Windows 上讀不到 plugin 而當掉

**Status**：
- 完成——plugin 的路徑改用 `file://` 加檔案路徑，secrets scan 在 Windows 上能跑；這台的 7 筆誤報放進允許清單

**Goal**：
- `publish_snapshot.py` 的 secrets scan 在 Windows 上能跑完，publish-gestalt 才能從這台電腦發佈。

**Raised**：
- 2026-12-22，publish-gestalt 在 Windows 上第一次跑 secrets scan，check 當掉

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 226]] - publish 的掃描加 secrets：用現成工具擋住明文密碼，不存密碼本身 | 它加了 secrets scan 與允許清單；本 task 修它在 Windows 上的缺陷 |

## 1. 背景

- secrets scan 用 detect-secrets，加上自己的 plugin `secret_plugins.py`；plugin 的位置以 `file://` 的網址給它。
- 這個 scan 在 `m1` 那台電腦上做好；這台是 Windows，第一次跑就停在 `FileNotFoundError`。

### 白話說明

發佈前會掃描有沒有明文密碼，這個掃描在 Windows 上找不到自己的檔案，所以整個停下。
原因是檔案位置的寫法只適合 macOS 與 Linux。
一句話：換一種寫法，讓掃描在 Windows 上也找得到檔案。

## 2. 結論

- 原因：`Path.as_uri()` 在 Windows 上給 `file:///C:/...`，detect-secrets 只拿掉前面的 `file://`，剩下的 `/C:/...` 不是有效的路徑。
- 修法：用 `file://` 直接接檔案的路徑；macOS 與 Linux 上的結果不變，路徑裡有空格時也對。
- 允許清單 `secrets-allow.shared.json` 不進快照，所以每台電腦第一次發佈時要自己看過誤報再建立；publish-gestalt 的第 2 步寫了這件事。
- 這個 scan 需要 detect-secrets，要用 `.venv` 的 Python 跑 `publish_snapshot.py`。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 錯的路徑從哪裡來，修好後 `check` 與測試的結果。

### 收集的資料

- 不改檔，先在記憶體裡換掉路徑再跑：`check` 跑得完，`test_publish_snapshot.py` 都 PASS。
- 修好後有 7 筆 finding，在 `publish_snapshot.py`、`secret_plugins.py`、`261213.md` 與 [[Task 226]]；逐行看過，都是變數名稱、種類名稱或文件裡的例子。

### 要問使用者的問題

- ✅ 怎麼修、7 筆誤報怎麼處理、記在哪個 task。
- ✅ 要不要補 chore 文件、要不要加 CHANGES.md 的條目、怎麼 commit。

### 使用者的回答

- 用 `file://` 接路徑；誤報加進允許清單；開新的 task。
- chore 文件補兩句；不加 CHANGES.md 的條目，因為 Forge 不必做什麼；一個 commit。

## 4. 要做的

- ✅ Step 1 - 改 `publish_snapshot.py`，建立允許清單，補 publish-gestalt 的第 2 步。

## 5. 驗證

- ✅ `test_publish_snapshot.py` 在 Windows 上全部 PASS；修之前，它的 secrets case 也當掉。
- ✅ `check` 對 7 筆誤報用過 `--allow-secrets` 之後，沒有 secrets 的 finding。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-22

#### 當天摘要

- 建立並完成
  - publish-gestalt 的 `check` 先因為沒有 detect-secrets 停下；使用者同意後，把它裝進 `.venv`。
  - 再跑時當在 plugin 的路徑；改了一行，問了兩輪 6 題，都選建議。

#### 當天成果

- 狀態：完成——plugin 的路徑改用 `file://` 加檔案路徑，secrets scan 在 Windows 上能跑；這台的 7 筆誤報放進允許清單
