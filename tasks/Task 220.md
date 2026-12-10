# Task 220 - 建立 explain-findings skill：把找到的問題白話解釋，附上有格式的原文，產生 HTML

**Status**：
- 完成——common 有 explain-findings：Task 216 的試跑與手做的頁面一樣，check-skill run 261204.6 的 4 個 entry 都已套用，CHANGES.md 有它的 entry；原文改成深色背景，語言標籤在框的上方。

**Goal**：
- common 有一個 explain-findings skill，把任何問題清單整理成一份 HTML。
  - 每件事有白話說明，原文由 script 從檔案或 git 讀出，有格式、行號與黃底的問題行。

**Raised**：
- 2026-12-04，Task 216 手做了一份 6 件事的 HTML（白話說明 + 從檔案或 git 讀出的原文，有行號與黃底），這個做法可以重複用在任何問題清單

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 216]] - 修正 check-skill run 261203.4 到 261203.6 找到的 3 個 checker 誤判與 2 個 criterion 空白 | 它的 6 件事是第一次試跑的輸入，手做的 HTML 是對照。 |

## 1. 背景

- [[Task 216]] 為了讓使用者看懂 6 件事，手做了一份 HTML。
  - 每件事有種類、現況、白話說明、出問題的原文、在哪裡與建議修法。
  - 原文由 `make216.py` 從目前的檔案讀出，舊的原文用 `git show <rev>:<path>` 讀出。
  - Markdown 渲染成格式；Python、YAML 與 Mermaid 有語法顏色；每行有行號，問題行是黃底。
- 原文由 script 讀出，所以行號移了也找得到：重讀時發現 gen-skill 的那一行已從第 248 行移到第 252 行。

### 白話說明

找到問題之後，常要給人一份看得懂的說明，並附上出問題的那幾行。
這個 skill 把這件事固定下來：LLM 寫白話說明並決定要看哪幾行，script 讀出原文並排成有格式的頁面。
一句話：把一份問題清單變成附有原文的白話 HTML。

## 2. 結論

- common 有 [explain-findings](../skill-groups/common/skills/explain-findings/SKILL.md)：LLM 寫白話說明並選行，`render_findings.py` 從檔案或 git 讀出原文並排成 HTML，Step 3 再逐行確認黃底行。
- 原文由 script 讀出，行號移了也找得到；試跑時 23 行黃底行都正確。
- check-skill 找到的 2 個 template 缺口交給 [[Task 221]]。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 手做的過程與 script。

### 收集的資料

- `make216.py`（在 session 的 scratchpad）的做法：
  - 每件事是一筆資料：n、kind、title、state、plain、src、where、fix。
  - 每段原文是 (label, kind, spec)；kind 是 md、py、yaml 或 mermaid；spec 是現在的檔案、git 的舊版，或直接給的文字，加上要標黃底的行。
  - 判斷要寫白話說明與選行，script 只讀檔、渲染與排版。
- 名字的候選：explain-findings、show-findings、cite-source、report-findings；`locate.py` 確認都沒有人用。

### 要問使用者的問題

- ✅ 名字、skill group、輸入來源、script 的位置、twin、task、流程、試跑與 commit。

### 使用者的回答

- 名字：explain-findings。
- skill group：common。
- 輸入：任何清單；第 1 步由 LLM 整理成 YAML 規格。
- script：放在 skill 自己的 `scripts/`。
- 繁體中文 twin：不要。
- 追蹤：開新 task，就是本 task。
- 流程：照 gen-skill 的 step，最後用 check-skill 檢查。
- 試跑：用 [[Task 216]] 的 6 件事，對照手做的 HTML。
- commit：每個 step 做完就 commit。
- gen-skill 的 Step 1：只有 step files，沒有 MD report；Working Dir 是 checkpoints。
- Workflow：Step 0 Warmup、Step 1 整理、Step 2 渲染、Step 3 對照黃底行，不對就回 Step 1 改，最多兩次。
- 交付：顯示 findings.html 與 run record 的可點路徑。
- check-skill run 261204.6 的 entry：4.1 apply、1.1(a)、5.1 apply、5.2 apply；dashboard 標 needs check，一起 commit。
- 2 個 template 缺口開新 task：[[Task 221]]。

## 4. 要做的

- ✅ Step 1 - 照 gen-skill 建 explain-findings 的 SKILL.md 與 README.md，沒有 twin。
- ✅ Step 2 - 由 `make216.py` 改寫 `scripts/render_findings.py` 與它的說明檔，讀 YAML 規格，寫 HTML。
- ✅ Step 3 - 用 [[Task 216]] 的 6 件事試跑，對照手做的 HTML，修正找到的問題。
- ✅ Step 4 - 對 explain-findings 跑 check-skill，修正 FAIL。
- ✅ Step 5 - 在 CHANGES.md 加 entry，確認 `locate.py` 找得到它。
- ✅ Step 6 - 原文的背景改成深色，用 GitHub Dark 的顏色；問題行改成暗黃底加黃色左邊線。
- ✅ Step 7 - 語言標籤從框的右上角移到框的上方，跟原文標題同一行、靠右。

## 5. 驗證

- `locate.py explain-findings` 印出 `skill common …`。
- 試跑產生的 HTML 有 [[Task 216]] 的 6 件事，原文、行號與黃底跟手做的一樣。
- check-skill 對 explain-findings 沒有 FAIL。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-04

#### 當天摘要

- 開 task 與問問題
  - 由 [[Task 216]] 手做 HTML 的過程開本 task；問了 8 題，跑 gen-skill 時又問 4 題，check-skill 之後再問 6 題。
- Step 1 與 Step 2：gen-skill 與 render_findings.py
  - gen-skill run 261204.1 建出 SKILL.md 與 README.md，沒有 twin，沒有 MD report，Working Dir 是 checkpoints。
  - `render_findings.py` 由 `make216.py` 改寫；`render_findings.md` 寫 findings.yaml 的格式；`test_render_findings.py` 在暫時的 git repository 跑 case。
- Step 3：試跑
  - explain-findings run 261204.1 以 Task 216 為 source：6 件事、21 段原文、23 行黃底行，沒有一行要改。
  - 比手做的頁面差 2 處：種類沒有上色、`[[Task 216]]` 照字面顯示；都改好。
- Step 4：check-skill run 261204.6
  - 1 個 issue、3 個 recommendation，全部套用：Step 1 改指 render_findings.md 的 `lang`、exit 2 的原因寫全、Windows 的指令、根目錄跟 save_step.py 一樣找。
  - 2 個 template 缺口開成 [[Task 221]]。
- Step 5：CHANGES.md
  - 加了 explain-findings 的 entry；`locate.py explain-findings` 印出 `skill common …`。
- Step 6：原文的深色背景
  - 使用者要原文的背景用深色：所有原文都改，用 GitHub Dark 的顏色，問題行是暗黃底加黃色左邊線，不加切換深淺的參數，不加 CHANGES.md 的 entry。
  - 只改 `render_findings.py` 的 CSS 與 `render_findings.md` 的說明；`test_render_findings.py` 10 個 case 全部 PASS，用 run 261204.1 的 findings.yaml 重畫並截圖確認。
- Step 7：語言標籤移到框的上方
  - 深底上看得出語言標籤蓋住長的第一行；使用者要把它移到框的上方：跟原文標題同一行、靠右，灰色小字，Text 也顯示，標題換行時標籤留在第一行的右邊。
  - `test_render_findings.py` 的第一個 case 加一項檢查：標籤在框外、框之前；10 個 case 全部 PASS，重畫截圖確認不再蓋字。

#### 當天成果

- 狀態：完成——common 有 explain-findings：Task 216 的試跑與手做的頁面一樣，check-skill run 261204.6 的 4 個 entry 都已套用，CHANGES.md 有它的 entry；原文改成深色背景，語言標籤在框的上方。
- commit：`81481438` 開 task，`5a05dd5a`、`99ffe66e`、`98f23a11`、`a3f67b19` 是 Step 1 到 Step 4，結案是當天最後一個 task 220 的 commit；commit 只在本機。
- test：`test_render_findings.py` 10 個 case 全部 PASS；`run_skill_checks.py explain-findings` 沒有 FAIL。
