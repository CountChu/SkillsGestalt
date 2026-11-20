# Task 132.8 - check-rsdc 以檔案路徑比對 RSDC 與 workspace.dsl

**Status**：
- 完成——check_rsdc.py 以檔案路徑比對 RSDC 與 `c4/workspace.dsl` 的 component、view 與 dynamic view，三項小修也完成；關係、record 的 writer 與嵌入的圖移到 [[Task 132.10]]。

**Goal**：
- check_rsdc.py 以檔案路徑為鍵，比對 RSDC 3.3 的 component 與 `workspace.dsl` 的 component（關係與 record 的 writer 移到 [[Task 132.10]]）。
  - 3.3 每個 component 寫出的 Component view 在 `workspace.dsl` 裡，而且畫了這個 component。
  - 和使用者討論是否也比對 dynamic view 與嵌入的圖。
- check_rsdc.py 的三項小修：從 workspace 根目錄解析相對路徑、stdout 與 stderr 設成 UTF-8、印出造成每個結果的每一行。
- check-rsdc 的 SKILL.md、README 與 twin 跟著改，CHANGES.md 加 entry。

**Raised**：
- 2026-11-16，做 [[Task 132.2]] 時，使用者決定把以檔案路徑比對 `workspace.dsl` 拆出來，等 c4 的路徑格式。

**Depends on**：
- [[Task 132.2]]
- [[Task 132.3]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 132.5]] - 舊格式的 RSDC 改成新格式 | 把舊格式的 RSDC 改成新格式時，可以用這項比對檢查結果。 |
| [[Task 132.10]] - check-rsdc 比對 workspace.dsl 的關係、record 的 writer 與嵌入的圖 | 接手關係、record 的 writer 與嵌入的圖。 |

## 1. 背景

- [[Task 132]] 決定讀寫表用資料的名字、C4 model 用程式的名字，兩邊不必一樣；check-rsdc 以檔案路徑對應兩邊。
- 檔案路徑要從 c4 寫的 `workspace.dsl` 讀，但格式還沒定：
  - InvFinSight 的 `docs/c4/workspace.dsl` 把 component 的路徑寫在 technology 欄，例如 `public/index.html, public/report.js`。
  - 資料檔 container 的 technology 欄寫法不一，例如「JSON（app.config.json）」與「data/{key}.raw、data/{key}.yaml」。
  - [[Task 132.3]] 要讓 c4 為每個元素註明程式碼的檔案路徑。
- [[Task 132.2]] 已在 RSDC 內檢查：System Context、Containers 與 Components 的圖是 `structurizr export -f mermaid` 的輸出，3.3 每個 component 寫出的 view 是 3.2 嵌入的 view。
- c4 的 [check_dsl.py](../skill-groups/common/skills/c4/scripts/check_dsl.py) 以 `structurizr export -format json` 讀 model。

## 2. 結論

- check_rsdc.py 的三項小修已完成，見「收集的資料」的「三項小修」一節：印出造成每個結果的每一行、相對路徑從 workspace 根目錄讀（新的 `--workspace`）、輸出設成 UTF-8；CHANGES.md 加一則。
- 主體已完成，見「收集的資料」的「比對 workspace.dsl」一節：check_rsdc.py 的 `--rsdc` 經由 `structurizr export -format json` 讀 RSDC 旁的 `c4/workspace.dsl`（或 `--c4`），以四項檢查比對 component 的檔、view 與 dynamic view，不符時 [FAIL]，讀不到 model 時 [WARN] 並略過。
- 關係與 record 的 writer、嵌入的圖是否和現在的 export 一樣，照使用者的決定移到 [[Task 132.10]]。
- InvFinSight 的 `workspace.dsl` 是 c4 寫 source 之前畫的，所以它只得到「run /c4 again」的 [WARN]；比對要等 InvestForge 重跑 c4。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 決定

- 動手前問了兩輪 8 個問題，使用者都照建議選：
  - 先做三項小修並 commit，主體另一個 commit。
  - 以 `structurizr export -format json` 讀 model；沒有 structurizr 時，這一組檢查給 [WARN] 並略過。
  - 找 RSDC 旁的 `c4/workspace.dsl`，另有參數可指定；找不到時給 [WARN] 並略過。
  - 比對不符給 [FAIL]。
  - 這次比對 component 的檔（兩邊互相）、Components 與 Core Component Responsibilities 寫出的 view 在 `workspace.dsl` 裡並畫了該 component、Execution Flow 的 dynamic view 存在；關係與 record 的 writer、嵌入的圖是否和現在的 export 一樣，留給新 task。
  - 以 scratchpad 的測試 RSDC 與 c4 run 261117.7 的 `workspace.dsl` 驗證，不 commit 測試檔。
  - 改完重跑 InvFinSight 與這裡的 4 份 RSDC，讀 gen-rsdc-app 與 gen-rsdc-skill 用到輸出的 step。
  - SKILL.md、README 與 twin 只改用到的句子，twin 用 HEAD 的暫時 worktree。

#### 三項小修

- `Report.fail` 與 `Report.warn` 不再截到 12 行；`main()` 加上 `--workspace`，相對路徑由 `from_root` 從 workspace 根目錄解析，找不到根目錄時照舊從目前目錄讀；`__main__` 先把 stdout 與 stderr 設成 UTF-8。
- 用改之前的版本與改之後的版本跑同樣的指令：InvFinSight-RSDC 的英文檔輸出完全一樣，twin 那一項原本的「... and 156 more」換成 156 行；MermaidView、SkillCompiler、Home 與 ReviewPage 四份 RSDC 的 verdict 與 exit status 都沒變，只有 MermaidView 的 twin 多印了原本截掉的 146 行。
- `--standard` 對兩個 template 都 PASS；在 `skill-groups/common` 下、以及在 workspace 外加 `--workspace` 執行，從根目錄起算的路徑都讀得到；`PYTHONIOENCODING=cp1252` 時印 twin 的中文不再出錯。
- gen-rsdc-app 與 gen-rsdc-skill 的 step 沒有提到 12 行的上限，check-rsdc 的 Step 2 第 8 項本來就寫「附上造成它的各行」，所以 SKILL.md 不必改。
- check-rsdc 的 `README.md` 與 `README-tw.md` 重記 check_rsdc.py；它們記錄的 chinese/SKILL.md 因 [[Task 70]] 改了共用句而變成 CHANGED，只是措辭，沒有重記，等使用者決定。

#### 比對 workspace.dsl

- `check_c4` 接在 `check_views` 之後：model 由 `structurizr export -format json` 匯出到暫存目錄再讀；Core Component Responsibilities 每個 bullet 在「—」之前的反引號是它的檔，和 model 的 property `source`（以「, 」分隔）當成集合比對。
- 四項檢查：Core Component Responsibilities 的每個 component 在 model 裡有同樣的檔；model 的每個有 source 的 component 都在 Core Component Responsibilities 裡；Components 與每個 component 寫出的 view 是 model 的 Component view 並畫了它；Execution Flow 表最後一欄的 dynamic view 在 model 裡。
- 驗證：在 scratchpad 照 c4 run 261117.7 的 InvFinSight 複本 model 寫一份只有第 3 章的測試 RSDC，4 項都 PASS；改一個檔、拿掉一個 component、寫錯 view、指到沒畫它的 view、寫錯 dynamic view、寫錯 Components 的 view，各只讓對應的那一項 FAIL，並指出行號。
- 沒有 `c4/` 時、`PATH` 裡沒有 structurizr 時，以及 InvFinSight 舊的 model（沒有 source），各給一個 [WARN] 並略過；`--c4` 指定 model 時照樣比對；InvestForge 裡今天沒有任何檔被改動或新增。
- 4 份 RSDC 與 InvFinSight 的 verdict 與 exit status 都沒變。
- check-rsdc 的 SKILL.md Step 2 第 6 項加兩句、README 的 Dataflow 加 external input「C4 model」進 Step 2 與 Step 5（藍色）、legend 與 Files Each Step Uses 跟著改；STE 的句子太長與 beside、dynamic 兩個字改寫後，兩個英文檔的 WARN 和改之前一樣。
- twin：chinese run 261117.26 直接改 SKILL-tw.md；README-tw.md 在 HEAD 的暫時 worktree 裡改（chinese run 261117.27），保留 [[Task 135]] 的第 7–8 行；兩對檔的 parity 都是 0 failure，md-style 不變，README 重記 check_rsdc.py。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 決定 check_rsdc.py 怎麼讀 model：`structurizr export -format json`，或解析 DSL 的文字；也決定它怎麼找到 `workspace.dsl`：RSDC 旁的 `c4/`，或一個新的參數。
- ✅ Step 2 - 以檔案路徑為鍵，比對 RSDC 3.3 的 component 與 `workspace.dsl` 的 component；再比對關係與 record 的 writer（關係與 writer 移到 [[Task 132.10]]）。
  3.3 每個 component 寫了它的檔與它做的 stage，用這個把讀寫表的 stage 對到檔。
- ✅ Step 3 - 3.3 每個 component 寫出的 Component view，要在 `workspace.dsl` 裡，而且這個 view 畫了這個 component。
- ✅ Step 4 - 和使用者討論是否也檢查：3.4 Execution Flow 表中的每個 dynamic view 都在 `workspace.dsl` 裡；嵌入的圖和 `structurizr export -f mermaid` 現在的輸出一樣。
- ✅ Step 5 - check_rsdc.py 從 workspace 根目錄解析相對路徑：加 `--workspace`，相對的 `--rsdc`、`--tw`、`--template`、`--tw-template` 與 `--keep` 從根目錄解析；沒給時，從目前目錄往上找第一個 config.yaml 有 skillGroups 的目錄，和 check-rsdc 的 make_review.py 一樣。
  現在它從目前目錄讀這些路徑，從別的目錄執行時以 exit 2 結束；這是 check-skill run 261117.6 的 5.1，使用者選 (a)，記到這裡。
- ✅ Step 6 - check_rsdc.py 在 `main()` 之前把 stdout 與 stderr 設成 UTF-8，和 [depends_on.py](../skill-groups/common/scripts/depends_on.py) 一樣。
  現在只有載入 depends_on.py 時才設；在 stdout 是 cp1252 的 Windows 上，它印 twin 的中文時會以 UnicodeEncodeError 結束（check-skill run 261117.6 的 checker defect）。
- ✅ Step 7 - check_rsdc.py 印出造成每個結果的每一行：拿掉 `Report.fail` 與 `Report.warn` 的 `[:12]` 與「... and N more」。
  現在每個條件最多印 12 行，check-rsdc 的 Step 3 要的第 13 行以後，沒有任何 step 或 script 寫出來；這是 check-skill run 261117.8 的 6.3，使用者選 (b)，記到這裡。
  改的時候看 gen-rsdc-app 與 gen-rsdc-skill 的 step，它們的輸出也會變長。
- ✅ Step 8 - check-rsdc 的 SKILL.md、README 與 twin 跟著改；CHANGES.md 加 entry。

## 5. 驗證

- 對一個 RSDC 與它的 `docs/c4/workspace.dsl`，比對結果是 0 個差異，或每個差異都是真的。
  結果：通過，用 scratchpad 的測試 RSDC 與 InvFinSight 複本的 model，見「比對 workspace.dsl」一節。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-16

#### 當天摘要

- 提出
  - 建立 sub task：[[Task 132.2]] 的「以檔案路徑比對 `workspace.dsl`」與「3.3 的 Component view 在 `workspace.dsl` 裡」兩項移到這裡，等 [[Task 132.3]]。

#### 當天成果

- 狀態：尚未開始——等 [[Task 132.3]] 定好 c4 為每個元素註明的檔案路徑格式，再以檔案路徑比對 RSDC 3.3 的 component、讀寫表與 `docs/c4/workspace.dsl`。

### 2026-11-17

#### 當天摘要

- 跟上 Task 132.3
  - [[Task 132.3]] 定出出處的格式：每個元素有 `properties { "source" "<路徑>" }`，路徑從 app 根目錄起算，兩個以上以 `, ` 分隔，設定檔給的位址或路徑寫成 `app.config.json#<key>`；`structurizr export -format json` 讀得到。
- 加上小修的項目
  - [[Task 132.2]]：加上兩項：check_rsdc.py 從 workspace 根目錄解析相對路徑，以及把輸出設成 UTF-8；都來自 check-skill run 261117.6。
  - [[Task 132.2]]：加上一項：check_rsdc.py 印出造成每個結果的每一行，來自 check-skill run 261117.8 的 6.3(b)。
- 完成三項小修
  - 開始：check_rsdc.py 的三項小修完成，CHANGES.md 加一則；狀態改成進行中。
- 結案
  - 完成：check_rsdc.py 以檔案路徑比對 RSDC 與 `c4/workspace.dsl`；關係、record 的 writer 與嵌入的圖拆成 [[Task 132.10]]；CHANGES.md 加一則。

#### 當天成果

- 狀態：完成——check_rsdc.py 以檔案路徑比對 RSDC 與 `c4/workspace.dsl` 的 component、view 與 dynamic view，三項小修也完成；關係、record 的 writer 與嵌入的圖移到 [[Task 132.10]]。
