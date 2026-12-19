# Task 132.1 - RSDC 的 2.3 改用 System Context 與讀寫表，第 3 章用 Containers、Components 與 dynamic view

**Status**：
- 完成——RSDC-Standard.md 換成 261116 版，兩個 RSDC template 照著改，tw-keep-english.md 換成 261116 版並做了 keep-english 稽核。

**Goal**：
- RSDC-Standard.md 換成新版本：Dataflow 用 System Context 圖與讀寫表取代 DFD，第 3 章照表 1 加上 Containers 與 Components 並重新編號，Execution Flow 連到 dynamic view。
  - 讀寫表的欄是 Data、Type、Written by、Made from、Read by。
- 兩個 RSDC template 照新的 RSDC-Standard.md 改。
- C4 的 container 與 view 加進 keep-English list，換成新版本，同一次做 keep-english chore。
- 每個改過的檔的 twin 跟著改，CHANGES.md 加 entry。

**Raised**：
- 2026-11-16，[[Task 132]] 決定採用「目前的方案」。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 132.2]] - check-rsdc 檢查讀寫表、System Context 與第 3 章的 view | 照這裡的格式改 check_rsdc.py，也重記 check-rsdc `README.md` 與 twin 的指紋；[[Task 132.4]] 照這裡的格式寫 RSDC。 |
| [[Task 132.5]] - 舊格式的 RSDC 改成新格式 | 把舊格式的 RSDC 改成新格式。 |

## 1. 背景

- [[Task 132]] 決定 RSDC 的 2.3 Dataflow 用 C4 的 System Context 圖與讀寫表取代 DFD，第 3 章開頭放 Containers 圖與各 container 的 Component 圖，Execution Flow 連到 dynamic view。
- 試做的草稿是 `InvestForge/InvFinSight/docs/trial/Dataflow-c4-trial.md`，可以當寫法的範例。

其他關係：

- 4 份舊格式的 RSDC 記錄的 RSDC-Standard.md 與 template 指紋現在是 CHANGED，留到 [[Task 132.5]] 重寫時再記。

## 2. 結論

使用者決定第 3 章的節（2026-11-16）：

**表 1：第 3 章的新編號**

| 節 | 內容 | 原來的節 |
| --- | --- | --- |
| 3.1 Containers | Containers 圖 | 新加 |
| 3.2 Components | 每個有 component 的 container 一個 `###`，各嵌它的 Component 圖；資料檔這類沒有 component 的 container 不畫 | 新加 |
| 3.3 Core Component Responsibilities | 每個 component 寫出畫它的 Component view | 3.1 |
| 3.4 Execution Flow | 連到 dynamic view | 3.2 |
| 3.5 Directory Structure | 不變 | 3.3 |
| 3.6 Presentation Form | 不變 | 3.4 |

- RSDC-Skill-System-tmp.md 也一樣加 3.1 Containers 與 3.2 Components。
- Component 圖再大也照樣嵌；太大時在 dsl 裡把它拆成幾個 view，每個都嵌。
- 讀寫表與 C4 各用自己的名字；3.3 寫出 view 的名字只是方便讀者找圖，check-rsdc 還是用檔案路徑對應。

使用者在動手前決定（2026-11-16）：
- RSDC-Standard.md 換成新版本 261116，「Changes in This Version」加一節寫改了什麼與原因；兩個 template 也標 261116，重記指紋。
- RSDC-Standard.md 用 STE 寫，再用 asd-ste 的 `check_ste.py` 檢查。
- template 裡的圖用 placeholder 加一行說明，不放範例圖；檔頭那一塊寫明每張圖都照 `structurizr export -w c4/workspace.dsl -f mermaid` 原封不動嵌入。
- Execution Flow 只用表連到 dynamic view，不再畫任何圖。
- check_rsdc.py 在 [[Task 132.2]] 之前仍要求 DFD，接受這段空窗，寫進 CHANGES.md。
- 舊格式的 RSDC 開 [[Task 132.5]]，在 [[Task 132.4]] 之後改。
- C4 的 container 與 view 加進 keep-English list，換成 261116 版，同一次做 keep-english chore。

做出的結果：

**表 2：改了的檔**

| 檔 | 改了什麼 |
| --- | --- |
| [RSDC-Standard.md](../skill-groups/common/references/RSDC-Standard.md) | 261116 版：Dataflow 的 Required content 變成 System Context、讀寫表與它的四欄說明、Data Read/Write Rules、Order、Exception Paths；Naming 加上 C4 的名稱與表的名稱以檔案路徑對應；第 3 章加 Containers 與 Components，Core Component Responsibilities 要寫出 Component view，Execution Flow 改成 step 清單與 dynamic view 的表 |
| [RSDC-App-tmp.md](../skill-groups/common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md) | 2.3 的 `### DFD` 換成 `### System Context` 與 `### Read/Write Table`；第 3 章是 3.1 Containers 到 3.6 Presentation Form |
| [RSDC-Skill-System-tmp.md](../skill-groups/archived/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md) | 2.3 同上；第 3 章是 3.1 Containers 到 3.4 Execution Flow，它本來就沒有 Directory Structure 與 Presentation Form；dynamic view 的表以 2.8 的命令為列 |
| [tw-keep-english.md](../skill-groups/common/references/tw-keep-english.md) | 261116 版：加 container 與 view |
| 四個檔的 twin | 照 chinese 只譯改動的行 |
| [CHANGES.md](../skill-groups/common/CHANGES.md) | 一筆 entry，寫明 check-rsdc 的空窗與 Forge 要做的 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

—

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - [RSDC-Standard.md](../skill-groups/common/references/RSDC-Standard.md) 的 Dataflow：
  - Required content 的 DFD 改成 System Context 圖與讀寫表；讀寫表是唯一說明每份資料的類型、writer 與 reader 的地方。
  - 讀寫表的欄是 Data、Type、Written by、Made from、Read by；Made from 只用於 record，取代 DFD 的藍線。
  - 資料的三種類型與兩種缺陷引用 [DFD.md](../skill-groups/common/references/DFD.md) 的 "Types of Data" 與 "What Counts as a Defect"。
  - 讀寫表用資料的名字，C4 用程式的名字，兩邊不必一樣；check-rsdc 用檔案路徑對應。
  - Data Read/Write Rules 的「圖畫不出來的」改成「表寫不出來的」；Order Imposed by the Data 拿掉講虛線的句子。
- ✅ Step 2 - RSDC-Standard.md 的第 3 章照表 1 重新編號：
  - 3.1 Containers 放 Containers 圖。
  - 3.2 Components 每個有 component 的 container 一個 `###`，嵌它的 Component 圖。
  - 3.3 Core Component Responsibilities 的每個 component 寫出畫它的 Component view。
  - 3.4 Execution Flow 連到 `docs/c4/workspace.dsl` 的 dynamic view，拿掉「以 DFD 的記法繪製」。
- ✅ Step 3 - 找出整個 workspace 引用第 3 章舊編號（3.1–3.4）的地方，例如 check_rsdc.py、gen-rsdc-app、gen-rsdc-skill、imp-app、c4 與它們的 twin，列成清單；這個 sub task 改 RSDC-Standard.md 與 template 裡的，其他的交給 [[Task 132.2]]、[[Task 132.3]]、[[Task 132.4]]。
  清單：
  - c4 的 `SKILL.md` 第 181–193 行與 `references/c4-modeling-rules.md` 第 41–56 行，連同 twin：它們從 RSDC 的 3.1–3.4 讀 model；[[Task 132.3]] 讓 c4 只讀 app，這些句子會整段拿掉。
  - check_rsdc.py、gen-rsdc-app、gen-rsdc-skill 與 imp-app 的 `SKILL.md` 沒有寫死第 3 章的節號；[[Task 132.2]] 與 [[Task 132.4]] 改它們時，照新的 template 對節名。
  - 用舊格式寫的 RSDC 有 4 份，連同 twin：MermaidView-RSDC、ReviewPage-RSDC、SkillCompiler-RSDC、Home-RSDC；另外 InvestForge 有 InvFinSight-RSDC。
    它們交給 [[Task 132.5]]。
- ✅ Step 4 - 圖由 `structurizr export -f mermaid` 產生，說明與動詞片語用英文；twin 裡的圖和英文的完全一樣，不翻譯。
  template 的圖是 fenced 的 placeholder，chinese 把 fenced block 原樣複製，所以 twin 的圖和英文相同。
- ✅ Step 5 - DFD.md 保留給 skill README 用；看它有沒有句子說 RSDC 用它，有的話改掉。
  DFD.md 沒有提到 RSDC、Dataflow 或 Execution Flow，不用改。
- ✅ Step 6 - [RSDC-App-tmp.md](../skill-groups/common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md) 與 [RSDC-Skill-System-tmp.md](../skill-groups/archived/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md) 照新的 RSDC-Standard.md 改。
- ✅ Step 7 - 每個改過的檔，twin 用 chinese skill 一起改；改 common 的檔要在 CHANGES.md 加 entry。

## 5. 驗證

- RSDC-Standard.md 與兩個 template 的 2.3 沒有 DFD，有 System Context 與讀寫表。
  結果：通過；兩個 template 只剩 `[[DFD]]` 的連結與 Type 欄引用 DFD.md。
- RSDC-Standard.md 與兩個 template 的第 3 章是表 1 的六節。
  結果：App template 是六節；Skill template 是 3.1 到 3.4 四節，因為它本來就沒有 Directory Structure 與 Presentation Form；RSDC-Standard.md 的第 3 章不編號，Containers 與 Components 排在 Core Component Responsibilities 之前。
- 每個 twin 的 `check_parity.py` 通過。
  結果：RSDC-Standard、兩個 template 與 tw-keep-english 的 twin 都 0 failure；三份照 change set 改的 twin，`diff_md.py --verify` 也 0 failure。
- STE：`check_ste.py` 對 RSDC-Standard.md 與 tw-keep-english.md 沒有新的警告；剩下的 FAIL 只是拿改之前的檔當來源比對造成的標題與檔頭差異，被動句與 op 的警告和之前相同。
- 兩個 template 的 `depends_on.py check` 是 UNCHANGED。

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
  - 建立 sub task，內容來自 [[Task 132]] 的「目前的方案」。
- 第 3 章重新編號
  - 使用者說第 3 章放 Containers 後也要放 Components；決定照表 1 重新編號，Skill template 也一樣，3.3 寫出每個 component 的 view。
- 開工前提問
  - 開工前問了使用者 8 個問題，決定記在「結論」。
- 結案
  - 做完：RSDC-Standard.md 與 tw-keep-english.md 換成 261116 版，兩個 template 照著改，四份 twin 照 chinese 改，CHANGES.md 加 entry；keep-english 稽核 261116 版，0 筆新出現。
- 照 tw-keep-english.md 改詞
  - 照 [tw-keep-english.md](../skill-groups/common/references/tw-keep-english.md)，「模板」改成 template（[[Task 132]]）。

#### 當天成果

- 狀態：完成——RSDC-Standard.md 換成 261116 版，兩個 RSDC template 照著改，tw-keep-english.md 換成 261116 版並做了 keep-english 稽核。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；2 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——RSDC-Standard.md 換成 261116 版，兩個 RSDC template 照著改，tw-keep-english.md 換成 261116 版並做了 keep-english 稽核。
