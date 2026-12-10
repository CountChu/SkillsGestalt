# Task 229 - common 的 6 支 skill 測試在 Windows 上 FAIL

**Status**：
- 完成——Windows 上 `run_tests.py skill-groups/common/skills` 20 支都通過；2 個 script 的 bug 也修了（make_copy.py、make_review.py）；macOS 上還沒驗證。

**Goal**：
- common 的每個 skill 的測試，在 Windows 上通過，或明確地跳過只在 macOS 與 Linux 跑的部分。
  - 一支一支確認原因：是測試只想到 macOS，還是 script 在 Windows 上真的有錯。
  - 只在 macOS 與 Linux 跑的工具（例如 structurizr），測試在 Windows 上要給 SKIP，不給 FAIL。

**Raised**：
- 2026-12-10，Task 228 用 run_tests.py 跑 common 的每個 skill，Windows 上有 6 支測試 FAIL，原因都和平台有關

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 228]] - 修 write-topic 的 test_gate.py：Windows 上路徑的斜線對不上 | 跑 run_tests.py 時找到這 6 支 |

## 1. 背景

- 2026-12-10 在 Windows 上以 `run_tests.py skill-groups/common/skills` 跑 20 支測試，6 支 FAIL（表 1）。
- 改到一個 skill 的 commit，hook 的規則 12 跑它的測試，所以在 Windows 上改到這幾個 skill 時，commit 會被擋下。
- 表 1 的原因只是從第一個 FAIL 行看到的，還沒逐支確認。

**表 1：在 Windows 上 FAIL 的測試**

| Skill | 測試 | 看到的原因 |
| --- | --- | --- |
| c4 | `test_open_viewer.py` | PATH 上沒有 `structurizr`，它只用 brew 裝在 macOS |
| check-md-deps | `test_scan_md_deps.py` | `shutil.rmtree` 刪不掉暫存的檔，像是 Windows 的檔案鎖 |
| explain-findings | `test_render_findings.py` | 子程序的輸出以 cp1252 解碼，不是 UTF-8 |
| imp-app | `test_gate.py` | gate.py 的 rule 4：c4 只在 macOS 與 Linux 跑 |
| imp-app | `test_make_copy.py` | `dataDir` 是相對的 `../shared/data`，測試要絕對路徑 |
| reduce-md | `test_reduce_md.py` | `JSONDecodeError: Extra data`，像是在 Windows 上讀輸出的方式不對 |

### 白話說明

每個 skill 都有自己的小測試，改到 skill 時，commit 前會自動跑。
這 6 支測試是在 Mac 上寫的，在 Windows 上跑就失敗，原因有的是 Windows 沒有某個工具，有的是編碼、路徑或檔案鎖。
結果是在 Windows 上改到這幾個 skill，commit 會被擋下。
這個 task 要一支一支看清楚，讓測試在 Windows 上通過，或對只能在 Mac 跑的部分明確說「跳過」。
一句話：讓 6 支只在 Mac 通過的 skill 測試，在 Windows 上也能通過或正確跳過。

## 2. 結論

- Windows 上 `run_tests.py skill-groups/common/skills`：20 支測試，0 個 FAIL（原本 6 個）。
- script 的 bug：
  - imp-app 的 `make_copy.py` 用 `posixpath.normpath`，Windows 上 app 目錄外的相對路徑也變成絕對路徑（Step 5）。
  - reduce-md 的 `make_review.py` 的 `PAGE` 沒有不合法的 escape 了，產生的 HTML 不變（Step 6）。
  - explain-findings 的 `render_findings.py` 一律用 UTF-8 印（Step 4）。
- 測試的修正：c4 在 Windows 上給 SKIP、check-md-deps 刪唯讀的 git 物件、imp-app 的 rule 1 case 給 `--platform darwin`、reduce-md 的 review_server case 用測試檔自己（Step 2–6）。
- 沒驗證的：macOS 上同一個指令的結果，因為這台是 Windows；改的部分都和平台無關，或在 macOS 上走原本的路。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 每支測試單獨跑一次，讀它全部的 FAIL 行，確認原因。
- ✅ 每支的錯在測試還是在 script。

### 收集的資料

**表 2：確認過的原因**

| Skill | 測試 | 原因 | 錯在哪裡 |
| --- | --- | --- | --- |
| c4 | `test_open_viewer.py` | PATH 上沒有 `structurizr`；c4 只在 macOS 與 Linux 跑 | 測試沒有給 Windows 的 SKIP |
| check-md-deps | `test_scan_md_deps.py` | `shutil.rmtree` 刪不掉 git 的唯讀物件檔，`WinError 5` | 測試 |
| explain-findings | `test_render_findings.py` | 子程序的輸出以 cp1252 解碼，讀的 thread 出錯，`stdout` 是 `None` | 測試 |
| imp-app | `test_gate.py` | `gate.py` 的 rule 4 在 win32 上照設計 FAIL，case 卻期待 PASS | 測試 |
| imp-app | `test_make_copy.py` | `os.path.normpath` 在 Windows 上把 `/` 換成 `\`，`startswith("../")` 不成立，相對路徑沒有變成絕對路徑 | script |
| reduce-md | `test_reduce_md.py` 的 7 個 case | `make_review.py:317` 的 JS regex 有不合法的 `\/`，Python 3.12 以後印 `SyntaxWarning`，混進 JSON 的輸出 | script |
| reduce-md | `test_reduce_md.py` 的 review_server case | `/etc/hosts` 在 Windows 上不存在，伺服器回 404，case 期待 403 | 測試 |

### 要問使用者的問題

- ✅ 只在 macOS 與 Linux 跑的部分，在 Windows 上給 SKIP，還是讓這些 skill 也支援 Windows。
- ✅ script 的 bug 修 script，還是只改測試。
- ✅ review_server 的 403：改測試，還是改伺服器。
- ✅ README 的「When the Skill Is Changed」做到哪裡。
- ✅ commit 分幾次。
- ✅ make_copy.py 的修正要不要寫進 CHANGES.md。
- ✅ explain-findings 的編碼怎麼修。

### 使用者的回答

- 只在 macOS 與 Linux 跑的部分：測試在 Windows 上給 SKIP；imp-app 的 case 在 win32 上改成期待 rule 4 的 FAIL。
- script 的 bug：修 script；make_copy.py 用 `posixpath.normpath`，make_review.py 的 regex 寫成合法的 Python 字串，產生的 HTML 不變。
- review_server：改測試，用一個一定存在、在工作區外的絕對路徑；`review_server.js` 不改。
- README：只做必要的改動與 `run_skill_checks.py`，不跑 /check-skill。
- commit：一個 skill 一次，Task 229 的進度一起 commit；做的時候不再問。
- make_copy.py：不寫 CHANGES.md，commit 寫 `No Forge change`。
- explain-findings：測試的 subprocess 指定 `encoding='utf-8'`；render_findings.py 印的不是 UTF-8 時，script 也改。

## 4. 要做的

- ✅ Step 1 - 收集資料，問使用者。
- ✅ Step 2 - c4：`test_open_viewer.py` 在 Windows 上給 SKIP。
  - 也說明了原因：假的 structurizr 是有 `#!` 行的 script，Windows 不會執行它；`run_skill_checks.py c4` 0 FAIL。
- ✅ Step 3 - check-md-deps：`test_scan_md_deps.py` 刪暫存目錄時，先去掉唯讀屬性。
  - `shutil.rmtree` 的 handler 把唯讀檔改成可寫再刪；Python 3.12 起用 `onexc`，較舊的用 `onerror`；11 / 11 通過，`run_skill_checks.py check-md-deps` 0 FAIL。
- ✅ Step 4 - explain-findings：測試的 subprocess 指定 UTF-8。
  - `render_findings.py` 的輸出原本用 console 的編碼，Windows 上是 cp1252：它也改成一律用 UTF-8 印，和 `hooks.py` 一樣。
  - 有沒有設 `PYTHONIOENCODING` 都是 10 / 10；`run_skill_checks.py explain-findings` 0 FAIL。
- ✅ Step 5 - imp-app：`make_copy.py` 用 `posixpath.normpath`；`test_gate.py` 的 case 在 win32 上期待 rule 4 的 FAIL。
  - `make_copy.py`：Windows 上 app 目錄外的相對路徑，現在也變成絕對路徑；`test_make_copy.py` 8 / 8。
  - `test_gate.py`：失敗的是 rule 1 的 case，它沒給 `--platform`，在 win32 上被 rule 4 擋下；改成 rule 1 的 3 個 case 都給 `--platform darwin`，不期待 rule 4 的 FAIL，因為 rule 4 有自己的 darwin 與 win32 兩個 case；16 / 16。
  - `run_skill_checks.py imp-app` 0 FAIL。
- ✅ Step 6 - reduce-md：`make_review.py` 的 regex；`test_reduce_md.py` 改用存在的工作區外的檔。
  - `make_review.py`：`PAGE` 裡有 4 個不合法的 escape，在第 317 行（`\/`、`\.`、`\d` 兩個）與第 374 行（`\d`）；Python 的警告一行只報第一個，所以用 script 掃了整個 `PAGE`；把它們的反斜線加倍，產生的 HTML 和改之前一樣。
  - `test_reduce_md.py`：工作區外的路徑改用測試檔自己，每個系統都有；13 / 13。
- ✅ Step 7 - 再跑 `run_tests.py skill-groups/common/skills`：20 支都通過，沒有設 `PYTHONIOENCODING`。

## 5. 驗證

- 在 Windows 上，`run_tests.py skill-groups/common/skills` 沒有 FAIL。
- 在 macOS 上，同一個指令的結果和改之前一樣：沒有驗證，這台是 Windows。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-10

#### 當天摘要

- 開 task
  - Task 228 跑 run_tests.py 時找到 6 支在 Windows 上 FAIL 的測試，照使用者的回答另開這個 task。
- 收集資料與問題
  - 6 支單獨跑一次，確認原因（表 2）：2 個是 script 的 bug，其他是測試只想到 macOS。
  - 問了使用者 7 個問題。
- 修正
  - 一個 skill 一次 commit：c4、check-md-deps、explain-findings、imp-app、reduce-md。
  - imp-app 的 `test_gate.py` 改成給 `--platform darwin`，沒有照回答期待 win32 上的 rule 4 FAIL，因為 rule 4 有自己的 case。
  - reduce-md 的 `make_review.py` 有 4 個不合法的 escape，Python 的警告一行只報第一個，用 script 掃了整個 `PAGE`。
- 驗證
  - `run_tests.py skill-groups/common/skills`：20 支都通過。

#### 當天成果

- 狀態：完成——Windows 上 `run_tests.py skill-groups/common/skills` 20 支都通過；2 個 script 的 bug 也修了（make_copy.py、make_review.py）；macOS 上還沒驗證。
- commit：`96045b5`（開 task）、`a692e87`（c4）、`e513a1d`（check-md-deps）、`dfe2a4b`（explain-findings）、`1e11d69`（imp-app）、`5494e0e`（reduce-md），以及標完成的 commit。