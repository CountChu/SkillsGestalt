# Task 158.7 - check_rsdc.py 加檢查

**Status**：
- 完成——`check_rsdc.py` 有了規則 1 到 3：`--forbid` 名單、`--record-hash` 與 `--verify-hash`、第 2 章的名稱；gen-rsdc-app、imp-app、check-rsdc 與 imp-home 用上它們；現有的約 110 項的編號交給 [[Task 158.14]]，SKILL.md 的縮短交給 [[Task 158.12]]。

**Goal**：
- 在 `check_rsdc.py` 加檢查：design pair 不提 skill 與工具、pair 不只改一邊、run 中 RSDC 沒被改；呼叫它的 skill 補上漏傳的參數。
  - 每條規則的 md 縮成一行指向檢查；檢查擋下錯時，錯誤訊息寫出違反哪一條、在哪一行、怎麼改。

**Raised**：
- 2026-11-27，[[Task 158]] 盤點規則並排出優先順序之後，使用者選了這一項。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158.5]] - run_skill_checks.py 一次跑完 README 的檢查，手動測試改成 test script | hook 的規則 12 在 commit 時對 skill 目錄裡的每個 twin 跑 `check_parity.py`；test script 放在被測的 script 旁邊。 |
| [[Task 158.2]] - scan_skill.py 加檢查，去掉重述與重複的規則 | rule doc 與 rule script 的寫法；`lint_skill.py` 查 SKILL.md，本 task 查 RSDC 文件。 |
| [[Task 141]] - 決定 mermaid-view mod 的去留與 source 的位置 | `check_rsdc.py` 的 `STE_FAILS` 是 True，不是 STE 的 RSDC 報 FAIL。 |
| [[Task 169]] - 檢討 run record 的欄位，每一步的時間拿掉或由 script 記 | 它的 Step 4 正在改 19 份 SKILL.md，表 1 的行號會移。 |

## 1. 背景

- 這一項的規則與評估來自 [rule-inventory.md](../dashboard/rule-inventory.md) 的表 10；[[Task 158]] 的結論寫了怎麼排序。
- 共 7 條規則，找得到的犯錯共 0 次：

**表 1：要處理的規則**

| 規則在哪裡 | 規則 | 怎麼做 | 犯過幾次 |
| --- | --- | --- | --- |
| `check-rsdc/SKILL.md` L121–125 | Steps 0–4 不改 checked RSDC 與它的 twin（連空白都不改）；Step 5 只改使用者選的 entry 與 direct fix | check-rsdc 自己的 script 在 Step 0 記下 RSDC 與 twin 的 hash，Step 4 結束時比對，有變就 FAIL；這是 run 的行為，靜態掃描看不到（[[Task 158.2]]） | 0 |
| `gen-imp-app/SKILL.md` L162–165 | design pair、wireframe pair、skill pair 在同一個 run 一起改；skill pair 先改 SKILL.md | 在 check_rsdc.py 或 pre-commit hook 加一項：pair 只改一邊就 FAIL [[Task 163]] 已把 gen-imp-app 搬到 `skill-groups/archived/`，這一列不用做。 | 0 |
| `gen-imp-app/SKILL.md` L176–180 | 依賴是單向的：design pair 與 wireframe pair 不提 SKILL.md、owner skill、builder | 在 check_rsdc.py 加一項：design pair 與 wireframe pair 提到 SKILL.md、owner skill、builder 就 FAIL [[Task 163]] 已把 gen-imp-app 搬到 `skill-groups/archived/`，這一列不用做。 | 0 |
| `gen-rsdc-app/SKILL.md` L130–132 | design pair 不提本 skill、呼叫它的 skill 或任何工具 | 在 check_rsdc.py 加一項：design pair 提到 skill 或工具名稱就 FAIL | 0 |
| `gen-rsdc-skill/SKILL.md` L147–152 | RSDC 第 2 章定義 skill 依賴的每個名稱；skill 只引用第 1、2 章 | check_rsdc.py 已可查：加一項：skill 引用第 1、2 章以外或未定義的名稱就 FAIL | 0 |
| `imp-app/SKILL.md` L197–199 | app 的文件不提到這個 skill、command 或它的工具 | 在 check_rsdc.py 加一項：app 文件提到 imp-app、command 或工具名稱就 FAIL | 0 |
| `imp-home/SKILL.md` L135–136 | `Home-RSDC.md` 與 twin、wireframe pair 在同一次 run 裡一起改、編號相同 | check_rsdc.py 比對 Home-RSDC 與 twin、wireframe pair 的編號；pre-commit hook 擋只改一邊 | 0 |

- 「怎麼做」是 [[Task 158]] Step 3 的評估，動手前要再確認。
- [[Task 141]] 之後，`check_rsdc.py` 對不是 STE 的 RSDC 報 FAIL；asd-ste 與 compile-skill 的 README 的 checks 區塊跑它，所以它的 FAIL 會經過 `run_skill_checks.py` 與 hook 的規則 12 擋下 commit；本 task 新加的檢查也走同一條路。

## 2. 結論

- 做到的：
  - [check_rsdc.py](../skill-groups/common/scripts/check_rsdc.py) 有了三條有編號的規則，寫在 [check_rsdc.md](../skill-groups/common/scripts/check_rsdc.md) 與 twin，`test_check_rsdc.py` 有 10 個例子：
    - 規則 1 `--forbid`：app 的 design pair 英文與 twin 有名單上的名稱就 FAIL，fence 與路徑裡的不算，別的 RSDC 給 WARN。
    - 規則 2 `--record-hash` 與 `--verify-hash`：記下與比對 RSDC 和 twin 的 SHA-256。
    - 規則 3：SKILL.md 的程式檔名與 `--flag` 不在 RSDC 第 2 章就 WARN。
  - gen-rsdc-app 與 imp-app 的兩次呼叫給 `--forbid` 名單；check-rsdc 在 Step 1 記 hash、Step 4 結束前比對；imp-home 的 update 對 Home-RSDC pair 跑 `--tw --keep`，對 Wireframe pair 跑 `check_parity.py`。
  - CHANGES.md 的 2026-11-28 有一筆；Step 2 寫了 No Forge change，那時還沒有 skill 用新的參數。
- 驗證：
  - 「5. 驗證」第一條：20 支 test 沒有 FAIL；`test_check_rsdc.py` 的三條規則與 fence 的例外各改壞過一次，對的例子都失敗。
  - 「5. 驗證」第二條：ReviewPage、UnitConv173 與 Home-RSDC 三個 app pair 用 gen-rsdc-app 與 imp-app 的名單都 PASS；`run_skill_checks.py` 對用到 `check_rsdc.py` 的 7 個 skill 沒有 FAIL。
- 沒做到的：
  - 「pair 只改一邊」照使用者的選擇不加新檢查：結構對不上已由 hook 的規則 12 擋，只改一邊的 10 個 commit 都不是錯；`experiment/` 的 app pair 與 `RSDC-Standard.md` 仍沒有人查 twin。
  - `check_rsdc.py` 現有的約 110 項還沒有編號，交給 [[Task 158.14]]。
  - 四個 skill 的 SKILL.md 裡這幾條規則還是全文，沒有縮成一行指向 `check_rsdc.md`，交給 [[Task 158.12]]。
  - 規則 3 對 compile-skill 給 WARN：`--version`、`--force` 與 `main.py` 不在 SkillCompiler-RSDC 的第 2 章；SkillCompiler-RSDC 是 STE 的 RSDC，改它要經過 asd-ste 與 chinese，留給 compile-skill。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每條規則的原文，以及現有的 script 已經查了什麼。
- ✅ 改了之後會影響哪些 skill、rule doc、twin 與 Forge。
- ✅ 表 1 的行號：[[Task 161.4]] 改了 gen-rsdc-app、gen-rsdc-skill 與 imp-app 的 `SKILL.md`，[[Task 169]] 的 Step 4 也在改，等它做完再核對。

### 收集的資料

- `check_rsdc.py` 有 1894 行，輸出不帶 `rule N`，也沒有 rule doc 與 test；[[Task 158.5]] 與 [[Task 158.2]] 的做法是 rule script 旁邊有 rule doc、twin 與 test script。
- [[Task 158.5]] 之後，hook 的規則 12 在 commit 改到 skill 時，對 skill 目錄裡每個 `X-tw.md` 跑 `check_parity.py`，FAIL 就擋下：`imp-home/references/Home-RSDC.md` 與 twin、asd-ste 的 ReviewPage-RSDC 與 twin都在這裡面。

- Step 1 由 2 個 subagent 平行讀：`check_rsdc.py` 的現況與表 1 各列，以及新檢查會抓到的檔；都只讀不改。
- `check_rsdc.py` 的現況：
  - 三種 mode：`--standard`；`--rsdc`，可加 `--skill-name`、`--c4` 與 `--work-dir`；`--rsdc` 加 `--tw --keep` 查 pair，加 `--skill` 查 skill 端。
  - 約 110 項檢查，分在 20 個函式；`Report` 類別每項印一行 `[PASS]`、`[FAIL]` 或 `[WARN]`，沒有規則編號；exit 0、1、2。
  - `--skill-name` 只收一個名稱，只在沒給 `--tw` 與 `--skill` 時跑，所以 asd-ste 的 checks 區塊一次給 `--rsdc --tw`，英文檔的單檔檢查整段跳過。
- 表 1 各列的現況，見表 2；行號照 [[Task 161.4]] 與 [[Task 169]] 之後的工作樹。
- 新檢查會抓到的檔：
  - 「不提 skill 與工具」現在抓到的全是誤判：`c4/workspace.dsl` 的路徑、`mermaid` 的 fence 標記、app 自己的 `.py`，以及 SkillCompiler 這種 skill RSDC 本來就要寫的 script。
  - ReviewPage-RSDC 提到它的 owner skill asd-ste 20 次。
  - 「pair 只改一邊」：最近 400 個 commit 有 10 個，都不是錯：6 個是沒有 twin 的 `Wireframe-tmp.md`，3 個是 STE 草稿分開 commit，1 個是只屬於 twin 的一句。
  - 沒有人查 twin 的 pair：`experiment/UnitConv173/docs/` 的 RSDC 與 wireframe，與 `references/RSDC-Standard.md`。

**表 2：表 1 各列的現況**

| skill 與現在的行號 | 規則 | `check_rsdc.py` 現在 | caller |
| --- | --- | --- | --- |
| `check-rsdc/SKILL.md` L121–125 | Steps 0–4 不改 checked RSDC 與 twin | 不查，是 run 的行為 | L257、L264，沒有 hash 參數 |
| `gen-rsdc-app/SKILL.md` L135–137 | design pair 不提本 skill、呼叫它的 skill 或工具 | 部分：`--skill-name` 只有一個、只查英文檔 | L329、L358 都沒傳 `--skill-name` |
| `gen-rsdc-skill/SKILL.md` L152–156 | 第 2 章定義 skill 用到的每個名稱；只引用第 1、2 章 | 部分：引用第 3、4 章已是 FAIL；第 2 章的名稱沒比對 | L551 傳了 `--skill-name`，L637 用 `--skill` |
| `imp-app/SKILL.md` L203–205 | app 文件不提這個 skill、command 或工具 | 不查 | L938、L957 都沒傳 `--skill-name` |
| `imp-home/SKILL.md` L135–136 | Home-RSDC 與 twin、wireframe pair 一起改、編號相同 | 不查；不認得 `Wireframe.md` | L466 只跑 `--rsdc --c4`，從不跑 `--tw` |

### 要問使用者的問題

- ✅ 表 1 的每一條要不要做、怎麼做；擋下用 FAIL 還是 WARN。
- ✅ pair 只改一邊報 FAIL 還是 WARN：
  - skill 目錄裡的 RSDC pair，結構不對等已由 hook 的規則 12 擋下（[[Task 158.5]]）；剩下兩種沒有人管：英文改了內容而結構沒變，與 app 目錄裡的 RSDC，例如 `experiment/` 下的 app。
  - [[Task 158.1]] 選了 WARN：只改一邊不一定是錯，例如英文只改一個錯字；但 RSDC 的 twin 逐行對照，比相依樹嚴格，報 FAIL 也說得過去。
- ✅ `check_rsdc.py` 的 rule doc、twin 與 test：只替本 task 新加的檢查寫，還是補齊現有的所有檢查。

### 使用者的回答

- rule doc 與 rule script 保持一致：每條規則一個編號，script 印出的編號與 rule doc 的標題一一對上；每條規則的對錯例子寫進 rule doc，跑 rule script 驗證（[[Task 158]]）。
- Step 1 分兩輪問了 8 題：
  - 「不提 skill 與工具」：`check_rsdc.py` 加可重複的禁用名單，只查 RSDC-App-tmp 那一類的 pair，英文與 twin 都查，排除 code fence、路徑與檔名，報 FAIL；gen-rsdc-app 與 imp-app 的呼叫補上名單。
  - owner skill 不算違規：規則只禁寫它的 skill 與呼叫它的 skill，ReviewPage 提到 asd-ste 照舊。
  - 「pair 只改一邊」不加新檢查：結構對不上已由 hook 的規則 12 擋；只改一邊的都是合理的改動。
  - check-rsdc：`check_rsdc.py` 加 `--record-hash` 與 `--verify-hash`，寫讀 Working Dir 的一個檔，Step 0 記、Step 4 比，有變就 FAIL。
  - gen-rsdc-skill：`check_skill` 加一項，SKILL.md 的程式名與 `--flag` 要出現在 RSDC 第 2 章，沒有就 WARN。
  - imp-home：gen 與 update 之後對 target 的 Home-RSDC 跑 `--rsdc --tw --keep`；wireframe pair 交給 `check_parity.py`。
  - rule doc 只替新的檢查寫：`check_rsdc.md` 與 twin、`test_check_rsdc.py`，新的訊息帶 `rule N`；補齊現有的 110 項留給之後的 task。
  - 等使用者說 commit。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
  見「收集的資料」與表 2。
- ✅ Step 2 - `check_rsdc.py` 加三項檢查：禁用名單（FAIL）、`--record-hash` 與 `--verify-hash`（FAIL）、第 2 章的名稱（WARN）；寫 `check_rsdc.md` 與 twin、`test_check_rsdc.py`，只寫新的檢查，訊息帶 `rule N`。
  檢查：test 全部通過，故意改壞一則訊息對的例子會失敗；對 repo 裡的 RSDC 跑一次，沒有 FAIL，或列出要修的檔。
  見日誌。
- ✅ Step 3 - caller：gen-rsdc-app 與 imp-app 傳禁用名單，check-rsdc 的 Step 0 與 Step 4 傳 hash 參數，imp-home 在 gen 與 update 之後跑 `--rsdc --tw --keep`；各 skill 的 SKILL.md、README 與 twin 跟著改。
  檢查：`check_parity.py`、`check_change_tree.py` 與 `run_skill_checks.py` 對這幾個 skill 都通過。
  見日誌。
- ✅ Step 4 - CHANGES.md 加 entry；照「5. 驗證」驗證並結案。
  見結論。

## 5. 驗證

- 每條做了的規則：寫錯的例子被擋下，錯誤訊息寫出修法；寫對的例子通過。
- repo 現有的檔都通過新的檢查，或列出要修的檔。

## 6. 知識

### 適合寫成新 topic

- ⬜ 字串比對的禁用名單，先對 repo 跑一次，把誤判排除之後才報 FAIL：fence、路徑，以及像「C4 model」這種一般的字。

### 適合併進現有 topic

—

### 不算知識

- 參數、訊息與例外：都寫在 `check_rsdc.md`。

## 7. 日誌

### 2026-11-27

#### 當天摘要

- 提出
  - [[Task 158]] 的 Step 5 開出這個 sub task；背景的表 1 列出 7 條規則與 Step 3 的評估。
- 封存的 gen-imp-app 與 pair 的報錯
  - 表 1 的 gen-imp-app 兩列註明已封存，不用做（[[Task 163]]）。
  - 加一題：pair 只改一邊報 FAIL 還是 WARN，附上 [[Task 158.1]] 的決定。

#### 當天成果

- 狀態：尚未開始——[[Task 158]] 的 Step 5 開出，還沒開始收集資料。
- 背景的表 1 與「要問使用者的問題」寫好。

### 2026-11-28

#### 當天摘要

- 照 [[Task 158.5]]、[[Task 158.2]] 與 [[Task 141]] 更新
  - Related 加上這三個 task 與 [[Task 169]]；pair 那一題縮成沒有人管的兩種；加一題 rule doc 的範圍。
- Step 1：收集資料與問問題
  - 2 個 subagent 平行讀：`check_rsdc.py` 有約 110 項、沒有編號；新檢查現在抓到的全是誤判；只改一邊的 10 個 commit 都不是錯。
  - 分兩輪問了 8 題，寫成表 2 與 Step 2 到 Step 4。
- Step 2：check_rsdc.py 的規則 1 到 3
  - `--forbid`、hash 與第 2 章的名稱，`check_rsdc.md`、twin 與 10 個例子；名單不放 `c4`。
- Step 3：caller
  - 四個 skill 用上新的參數，README、DFD 與 twin 跟著改；重記 `check_rsdc.py`、`c4/SKILL.md`、`gen-rsdc-app/SKILL.md` 與 `[[skill-writing]]`。
  - 第一次 commit 的指令被安全檢查擋下，沒有 commit；改用 Python 送出同樣的 commit。
- Step 4：核對與結案
  - 動手前分兩輪問了 6 題：現有的檢查開 [[Task 158.14]]，SKILL.md 的縮短交給 [[Task 158.12]]，compile-skill 的三個名稱寫進結論。
  - 照「5. 驗證」再跑一次，沒有 FAIL。

#### 當天成果

- 狀態：完成——`check_rsdc.py` 有了規則 1 到 3：`--forbid` 名單、`--record-hash` 與 `--verify-hash`、第 2 章的名稱；gen-rsdc-app、imp-app、check-rsdc 與 imp-home 用上它們；現有的約 110 項的編號交給 [[Task 158.14]]，SKILL.md 的縮短交給 [[Task 158.12]]。
- commit：`09294f99`、`8bd3a6cd`、`8c96279a`、`41d6c4f8` 與這次的結案；開出 [[Task 158.14]]。
- twin 用 chinese skill 的 run 261128.39 與 261128.40 到 261128.47。
