# Task 158.1 - check_change_tree.py 比對 README 的相依樹

**Status**：
- 完成——2026-11-27 `check_change_tree.py` 與它的 rule doc 寫好，現有的 19 份 change tree 0 個 FAIL；接 hook 交給 [[Task 158.6]]。

**Goal**：
- 另寫 `check_change_tree.py`：讀 README 的「When the Skill Is Changed」，比對這次改的檔與要一起改的檔，漏改就報出來。
  - 錯誤訊息寫出違反哪一條、在哪一行、怎麼改。

**Raised**：
- 2026-11-27，[[Task 158]] 盤點規則並排出優先順序之後，使用者選了這一項。

**Depends on**：
- —

**Related**：

- —

## 1. 背景

- 這一項的規則與評估來自 [rule-inventory.md](../dashboard/rule-inventory.md) 的表 10；[[Task 158]] 的結論寫了怎麼排序。
- 共 20 條規則，找得到的犯錯共 5 次：

**表 1：要處理的規則**

| 規則在哪裡 | 規則 | 怎麼做 | 犯過幾次 |
| --- | --- | --- | --- |
| `asd-ste/README.md` L351–473 | 依相依樹一起改：SKILL 與 README 的 twin、6 個 script 與講到它們的 step、ste-rules 與 ste-custom、ReviewPage-RSDC 與它的 C4，以及要重做的既有輸出（draft、review 頁、STE 檔） | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 1 |
| `ask-note/README.md` L138–165 | 依相依樹一起改：README 的 Dataflow 等三節、`search_notes.py` 與 JSON 的 key、write-note 的 note 格式 | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |
| `c4/README.md` L223–270 | 依相依樹一起改：twin、c4-modeling-rules 的兩節名稱、`check_dsl.py`／`open_viewer.py` 的參數與 key、structurizr 版本、各 app 既有的 `docs/c4`，以及讀 view files 的 skill | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |
| `check-md-deps/README.md` L144–178 | 依相依樹一起改：twin、`scan_md_deps.py` 的 verdict 與 key、`depends_on.py`、`diff_md.py`、check-wiki-doc 的 report 格式 | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |
| `check-rsdc/README.md` L314–366 | 依相依樹一起改：twin、`check_rsdc.py`（gen-rsdc-app 與 gen-rsdc-skill 也用）、`check_ste.py`、RSDC-Standard、data-types、兩個 RSDC template、`make_review.py` 與 `review_server.js` 的對應關係 | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |
| `check-skill/README.md` L259–311 | 依相依樹一起改：twin、checking-criteria、`scan_skill.py`、`update_dashboard.py`、review 的 script 組、template、skill-writing、DFD、data-types、`depends_on.py` 的函式，以及 gen-skill | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 2 |
| `check-wiki-doc/README.md` L171–205 | 依相依樹一起改：checking-criteria 的條次、dependency-graph 規則、`build_dependency_graph.py` 與 HTML asset、`scan_md_deps.py`、`depends_on.py record`；既有的狀態表與圖會留在舊格式 | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |
| `chinese/README.md` L179–218 | 依變更樹同步更新相關檔（twin、README 三段的 step 名稱、三個 script、tw-keep-english.md、depends_on.py 等） | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |
| `clean-checkpoints/README.md` L139–171 | 依變更樹同步更新（script 的用語、預設值與 exit code、config.shared.yaml、CHANGES.md、chore、rule doc） | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |
| `compile-skill/README.md` L176–229 | 依變更樹同步更新；compile SOP 跟隨 design document 列出的 14 個段落 | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |
| `gen-imp-app/README.md` L193–229 | 依變更樹同步更新（兩個 script 的參數與輸出、templates、gen-rsdc-app、rule doc） | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |
| `gen-rsdc-app/README.md` L232–276 | 依變更樹同步更新（design template pair、check_rsdc.py、depends_on.py、c4、chinese、rule doc） | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |
| `gen-rsdc-skill/README.md` L328–375 | 依變更樹同步更新（RSDC template pair、check_rsdc.py、scan_source.py、README-tmp.md、rule doc） | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 1 |
| `gen-skill/README.md` L219–264 | 依變更樹同步更新（SKILL-tmp 與 README-tmp 的 placeholder、段落與 note、DFD.md、data-types.md、depends_on.py、gen_config.py） | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |
| `imp-app/README.md` L349–390 | 改 SKILL.md 時，相依樹上的檔案一起改：twin、README 的 Dataflow／Step Purposes／Files、四個 script、Wireframe-tmp.md、config.yaml；也要處理依賴的 gen-rsdc-app、c4、check_rsdc、RSDC-Standard、chinese、playwright-cli、imp-home 與 rule doc | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |
| `imp-home/README.md` L241–278 | 改 SKILL.md 時，相依樹上的檔案一起改：twin、README 三節、setup_target.py、config.yaml、server/ 與 references/、test_hub.js；也要處理依賴的 c4、check_rsdc、imp-app 與 rule doc | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 1 |
| `reformat-md/README.md` L140–168 | 改 SKILL.md 時一起改 README 三節、reformat_md.py、check_reformat.py、test_reformat.py、md-style.md；script 的參數或輸出改了，會影響其他用到它的 skill | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |
| `write-note/README.md` L115–142 | 改 SKILL.md 時一起改 README 三節；daily note 的格式改了，write-note-new-files 也要改；舊的 daily note 保持舊格式 | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |
| `write-note-new-files/README.md` L125–153 | 改 SKILL.md 時一起改 README 三節；依賴 write-note 的 header 與 section 格式，以及 Obsidian plugin 的 `data.json` 結構 | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |
| `write-topic/README.md` L113–139 | 改 SKILL.md 時一起改 README 三節；title 的禁用字元跟著 task-rules.md；舊的 topic 檔保持舊格式 | 在 depends_on.py check 加一項：讀 README 的 When the Skill Is Changed 的 ⇄ 清單，SKILL.md 變了而清單上的檔沒變時列出；由 git pre-commit hook 執行。 | 0 |

- 「怎麼做」是 [[Task 158]] Step 3 的評估，動手前要再確認。

## 2. 結論

- [check_change_tree.py](../skill-groups/common/scripts/check_change_tree.py) 拿 `skillGroups` 的 19 份 change tree 檢查一個 commit；規則、原因、例外與例子在旁邊的 rule doc [check_change_tree.md](../skill-groups/common/scripts/check_change_tree.md) 與 twin。
  - 根改了、`⇄` 的檔沒改報 WARN；`⇄` 那一行讀不懂、檔不在 repository 裡報 FAIL；commit message 的 `No change: <path> - <cause>` 取消一個 WARN。
- `depends_on.py check` 照舊檢查 fingerprint，兩個 script 分開。
- 為了讓樹讀得懂，改了兩份 README：c4 的「the model file」改成沒有箭頭的補充；check-wiki-doc 的 `assets/dependency-graph.html` 寫成完整的路徑。
- 接上 `commit-msg` hook 由 [[Task 158.6]] 做；省的 token 接近 0，在 [[Task 158]] 的 Step 6 更新盤點表。
- 留下的問題：一次改很多份 `SKILL.md` 的 commit 有 9 到 20 個 WARN，例如 [[Task 158.11]] 的 b61cb216 有 14 個。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每條規則的原文，以及現有的 script 已經查了什麼。
- ✅ 改了之後會影響哪些 skill、rule doc、twin 與 Forge。

### 收集的資料

- 2026-11-27 讀 README 與 `depends_on.py` 時看到的：
  - 20 份 README 的 When the Skill Is Changed 都有相依樹，`⇄` 表示兩個檔一起改；每份有 2 到 19 個 `⇄`，asd-ste 最多。
  - `⇄` 那一行的寫法不一，script 不好讀：一行列好幾個檔，例如 chinese 的「`chinese/scripts/scan_md.py, diff_md.py and check_parity.py`」；也有說明文字，例如「`chinese/README-tw.md: line for line, through the chinese skill`」。
  - `depends_on.py` 現在比對 header quote 引用的段落的 fingerprint（`citations`、`fingerprint`），不看 commit 改了哪些檔。
- 2026-11-27 用暫用 script 分類 20 個相依樹的每一行：

**表 2：相依樹每一行的寫法**

| 寫法 | 行數 | 例子 |
| --- | --- | --- |
| 根，是一個檔 | 50 | `asd-ste/SKILL.md` |
| 根，是一段文字 | 39 | 「the templates and the tools」、「outputs already written …」 |
| `⇄`，一個檔 | 75 | `asd-ste/SKILL-tw.md`；其中 32 行後面接「: 說明」 |
| `⇄`，一行好幾個檔 | 27 | `c4/README.md and README-tw.md`、`chinese/scripts/scan_md.py, diff_md.py and check_parity.py` |
| `⇄`，不是檔 | 1 | c4 的「the model file」 |
| `─▶` | 177 | 依賴規則或格式，不必一起改 |
| `└─` 沒有箭頭 | 77 | 補充，例如「checked by reformat_md.py …」 |
| 說明的續行 | 223 | 縮排在箭頭那一行下面 |

  - 一行好幾個檔都用 `, ` 與 ` and ` 分開，後面的短名稱跟第一個檔在同一個目錄；「: 」之後是說明。
  - 所以 103 行 `⇄` 中有 102 行，用一個小的解析器就讀得懂，不必改格式；只有 c4 的「the model file」要寫成檔名。
  - 39 個文字的根（template 與工具、已寫好的輸出、記錄這個 SKILL.md 的 skill）不是檔，檢查要跳過。
- 會受影響的：
  - `README-tmp.md` L143 起與 `README-tmp-tw.md` 有同一棵樹，用 `{SKILL_NAME}`；gen-skill 用它做新 skill 的 README。
  - 沒有 script 讀樹的內容：`check_owner_skill.py` 只查 README 有「# When the Skill Is Changed」這個 heading；check-skill 的準則沒有讀 `⇄`。
  - Forge：InvestForge 的 16 個 dedi skill 的 README 都沒有這一節；InvestFeed 與 LineForge 沒有 dedi skill。
    檢查要跳過沒有這一節的 README；放在 common 而 Forge 也會跑時，要加 CHANGES.md 的 entry。

### 要問使用者的問題

- ✅ 表 1 的每一條要不要做、怎麼做；擋下用 FAIL 還是 WARN。
  建議：照 [[Task 158.2]] 與 [[Task 56]] 的原則，判斷得準的才報 FAIL。
  - 漏改報 WARN：A 改了、B 沒改不一定是錯，這次的改動可能不影響 B，例如只改 A 的一個錯字，script 分不出來。
    訊息照 rule script 的定義寫出 README 的哪一行、漏了哪個檔、怎麼處理：改 B，或確認 B 不用改。
  - 報 FAIL：相依樹寫的檔在 repo 裡找不到，或某一行讀不懂。
- ✅ 相依樹的格式：要讓 script 讀得懂，要不要先定一個格式（每行一個檔、說明另起），再改 20 份 README 與 `README-tmp.md`。
  建議：不必改格式，解析器就讀得懂 102 行；只把 c4 的「the model file」寫成檔名（見表 2）。
- ✅ 檢查放在哪裡：加進 `depends_on.py check`，或另寫一個 script。
  建議：另寫，例如 `check_change_tree.py`；`depends_on.py` 管的是 fingerprint，不看 commit 改了哪些檔。
- ✅ Goal 的「md 縮成一行」與省的 token：相依樹是檢查要讀的資料，不能縮成一行。
  建議：Goal 拿掉這一項，省的 token 重算成接近 0。
- ✅ pre-commit hook 由誰接：表 1 的做法寫「由 git pre-commit hook 執行」，那是 [[Task 158.6]] 的 hook。
  建議：這裡只寫檢查，由 158.6 接上 hook，兩邊不改同一個檔。
- ✅ 確認 B 不用改要記在哪裡：寫進 commit message 的一行，寫出哪個檔不用改與原因，script 讀到就不再報；或不用記，WARN 只是提醒。

### 使用者的回答

- rule doc 與 rule script 保持一致：每條規則一個編號，script 印出的編號與 rule doc 的標題一一對上；每條規則的對錯例子寫進 rule doc，跑 rule script 驗證（[[Task 158]]）。
- 1：表 1 的 20 條都做，照建議：漏改報 WARN，訊息寫出 README 的哪一行、漏了哪個檔、怎麼處理（改 B，或確認 B 不用改）；相依樹寫的檔找不到，或某一行讀不懂，才報 FAIL。
- 2：不改相依樹的格式；39 個文字的根檢查時跳過。
  - c4 的「the model file」原本要寫成檔名；做 Step 2 時發現 `model.yaml` 是執行時才在 Working Dir 產生的檔，不在 repo 裡，寫成檔名會被報成找不到的 FAIL，使用者選改成沒有箭頭的補充。
- 3：另寫 `check_change_tree.py`，不加進 `depends_on.py`。
- 4：Goal 拿掉「md 縮成一行」；省的 token 重算成接近 0，盤點表與 [[Task 158]] 的分數在 [[Task 158]] 的 Step 6 更新。
- 5：這裡只寫檢查，pre-commit hook 由 [[Task 158.6]] 接上。
- 6：確認 B 不用改寫進 commit message 的一行，寫出哪個檔不用改與原因；script 讀到這一行，就不再報那個檔。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
- ✅ Step 2 - c4 的 README 與 twin 把「the model file」那一行的 `⇄` 拿掉，改成沒有箭頭的補充，寫出它是 Working Dir 裡的 `model.yaml`。
- ✅ Step 3 - 定 commit message 裡「B 不用改」那一行的格式，寫進 `check_change_tree.py` 的 rule doc，放在 script 旁邊。
- ✅ Step 4 - 寫 `check_change_tree.py`：解析 20 份 README 的相依樹，比對 commit 改的檔，照第 1 題報 WARN 與 FAIL，讀到第 6 題那一行就不報。
- ✅ Step 5 - 用 rule doc 的對錯例子與 repo 現有的 README 驗證；告訴 [[Task 158.6]] 怎麼從 hook 呼叫它。

## 5. 驗證

- 每條做了的規則：寫錯的例子被擋下，錯誤訊息寫出修法；寫對的例子通過。
- repo 現有的檔都通過新的檢查，或列出要修的檔。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-27

#### 當天摘要

- 提出
  - [[Task 158]] 的 Step 5 開出這一項，背景的表 1 列出 20 條規則與 Step 3 的評估。
- 收集資料與問題
  - 查了 README 的相依樹與 `depends_on.py`，加了 4 題；資料寫成表 2，Status 改成資料收完。
  - 第 1 題照 [[Task 158.2]] 與 [[Task 56]] 的報錯原則加上建議，加第 6 題。
  - 使用者回答 6 題：另寫 `check_change_tree.py`，漏改報 WARN，`No change:` 寫進 commit message；標題跟著改。
- Step 2 到 Step 4
  - c4 的「the model file」是執行時才有的 `model.yaml`，改成沒有箭頭的補充。
  - 寫了 rule doc `check_change_tree.md` 與 twin，5 條規則；寫了 `check_change_tree.py`。
- Step 5 驗證
  - 規則 2 加上括號裡的說明；check-wiki-doc 的路徑寫完整；現有的 19 份 change tree 0 個 FAIL。
  - rule doc 的每個對錯例子，在 scratchpad 的假 workspace 都得到 rule doc 寫的訊息。
  - 最近 60 個 commit 有 45 個沒有 WARN；接 hook 的方法寫進 [[Task 158.6]]。

#### 當天成果

- 狀態：完成——2026-11-27 `check_change_tree.py` 與它的 rule doc 寫好，現有的 19 份 change tree 0 個 FAIL；接 hook 交給 [[Task 158.6]]。
- `check_change_tree.py` 與 rule doc 寫好；c4 與 check-wiki-doc 的 README 各改一行；commit 只在本機。
