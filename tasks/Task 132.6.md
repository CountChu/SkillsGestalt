# Task 132.6 - System Context 自成 2.3，第 2 章從 Dataflow 起重新編號

**Status**：
- 完成——System Context 成為 2.3，Dataflow 起各節往後移一號；新的 renumber_rsdc.py 改節號，在兩個 template 與兩組複本上驗過。

**Goal**：
- RSDC-Standard.md 的 System Context 自成第 2 章的一節，排在 Artifact Types 後、Dataflow 前；新版本取代 [[Task 132.1]] 的版本，新的文字用 STE 寫。
- 兩個 template 的第 2 章照表 1 改號，gen-rsdc-skill 的範例照新節號改，twin 跟著改。
- 一支改號 script `renumber_rsdc.py`：照節名對應舊號與新號，改一份 RSDC 與引用它的檔；[[Task 132.5]] 與 Forge 都用它。
- 重記依賴 RSDC-Standard 的指紋；CHANGES.md 告訴 Forge 第 2 章改號與怎麼用改號 script。

**Raised**：
- 2026-11-16，[[Task 132]] 決定 System Context 自成第 2 章的一節，放在 Artifact Types 後、Dataflow 前，Dataflow 不改名。

**Depends on**：
- [[Task 132.1]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 132.2]] - check-rsdc 檢查讀寫表、System Context 與第 3 章的 view | 等這個 task；[[Task 132.5]] 用這裡的改號 script 改舊 RSDC。 |
| [[Task 132.4]] - gen-rsdc-app、gen-rsdc-skill 與 imp-app 呼叫 /c4 {app} | 等這個 task；[[Task 132.5]] 用這裡的改號 script 改舊 RSDC。 |

## 1. 背景

- [[Task 132.1]] 把 System Context 放在 2.3 Dataflow 的第一個小節：RSDC-Standard 261116，commit cec0f4f，只在本機，不在 server 上。
- [[Task 132]] 決定 System Context 自成 2.3，Dataflow 變成 2.4，之後各節往後移一號；理由與要改的引用數量，見 [[Task 132]] 的「System Context 自成 2.3」一節與表 7。
- 261116 還沒發布：main 上最後一份快照是 2026-11-13，裡面的 RSDC-Standard 是 261016。
- template 裡標 Optional 的節，系統用不到就不寫，後面的節號往前補，所以每份 RSDC 的節號不一定一樣。

**表 1：改完後第 2 章的節**

| 節 | App template | Skill-System template |
| --- | --- | --- |
| 2.1 | Terminology | Terminology |
| 2.2 | Artifact Types | Artifact Types |
| 2.3 | System Context | System Context |
| 2.4 | Dataflow：stage 的清單、Read/Write Table、Data Read/Write Rules、Order Imposed by the Data、Exception Paths | Dataflow：同左 |
| 2.5 | Naming and Data Structures | Naming and Data Structures |
| 2.6 | Config Schemas | Config Schemas（Optional） |
| 2.7 | Derivation Rules（Optional） | Derivation Rules（Optional） |
| 2.8 | Presentation Contract | Presentation Contract |
| 2.9 | HTTP API | CLI |
| 2.10 | Mountable Handler | Rule Constants（Optional） |
| 2.11 | Invariants | Invariants |

其他關係：

- 可以和 [[Task 132.3]] 同時做。
- [c4 的 SKILL.md](../skill-groups/common/skills/c4/SKILL.md) 第 192 行寫「the Dataflow of 2.3」，不在這裡改：[[Task 132.3]] 讓 c4 不再讀 RSDC，這一行會拿掉。

## 2. 結論

- 標準與兩個 template 照表 1 改好；版本仍是 261116，Changes in This Version 的 261116 一節寫入兩次的變更。
- 使用者在這個 task 決定：System Context 圖的每個人與每個外部 system，都用 Terminology 或 Artifact Types 的名稱；C4 model 的名稱不同時，由使用者選一個，再改 C4 model，或改 Terminology、Artifact Types。
  和使用者一起對名稱的 step，記在 [[Task 132.4]]。
- 新的 [renumber_rsdc.py](../skill-groups/common/scripts/renumber_rsdc.py) 照節名對應舊號與新號，做法見「renumber_rsdc.py 的做法」一節。
- 四個 twin 由 chinese run 261116.9 到 261116.12 跟著改，parity 都是 0 failure，見表 3。

**表 2：改了的檔**

| 檔 | 改了什麼 |
| --- | --- |
| [RSDC-Standard.md](../skill-groups/common/references/RSDC-Standard.md) 與 twin | 新增 System Context 一項，含 Naming 與 Placement；Dataflow 只用讀寫表，Required content 從 5 項減成 4 項；Dataflow 的 Naming 改說 container 與 component 的名稱來自程式碼；261116 一節加上 System Context 自成一項的原因 |
| [RSDC-App-tmp.md](../skill-groups/common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md) 與 twin | 新的 2.3 System Context，加一行名稱要和 2.1、2.2 一致的指示；檔頭第 16 行；標題改成 2.4 到 2.11；script 改 14 處節號 |
| [RSDC-Skill-System-tmp.md](../skill-groups/archived/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md) 與 twin | 同上；script 改 16 處節號 |
| [gen-rsdc-skill 的 SKILL.md](../skill-groups/archived/skills/gen-rsdc-skill/SKILL.md) 與 twin | 第 503、631、636、643 行的範例節號 |
| [renumber_rsdc.py](../skill-groups/common/scripts/renumber_rsdc.py) | 新增 |
| [CHANGES.md](../skill-groups/common/CHANGES.md) | [[Task 132.1]] 那則併進來，加上 System Context、改號與 script 的用法 |

兩個 template 與 twin 記錄的 `[[RSDC-Standard]]` 重記成 `1c0475fb0020`；舊 RSDC 與 check-rsdc 的 README 照計畫留著 CHANGED。

還沒解決的問題：
- check_rsdc.py 載入新的 template 時就停下，因為 template 從 [[Task 132.1]] 起沒有 DFD 的圖例 `How to read the diagram:`；[[Task 132.2]] 要改它。
- [[Task 132.1]] 留下兩處 DFD 的說法，見「找到的舊說法」一節；這個 task 沒改，已記進 [[Task 132.4]]。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### renumber_rsdc.py 的做法

- 讀 RSDC 改號前（git 的 HEAD，或 `--old-file` 給的舊檔）與現在的標題，用節名配對舊節與新節，得到舊號到新號的對照。
- RSDC 本身：只改和舊版某一行一字不差的行，行裡的裸節號（2.3、(2.6)）與 § 引用都改；新寫或改過的行不改，列出來給人檢查。
- `--cites` 檔：每個 § 引用都看。
  有節名的，照節名找現在的節，節名或子節名都算，所以已經改過的不會再改一次；沒寫節名的，照舊號改，並補上節名。
- inline code、連結的路徑、別的檔的引用（`plan.md` §2）、frontmatter 與 fenced block 都不改；`--cites` 檔 fenced block 裡號碼會變的 § 引用，列出來給人改。
- 認引用的規則直接 import check_rsdc.py 的 regex，所以和 check-rsdc 認的一樣。
- 預設只列出，加 `--write` 才寫檔；exit 0 是沒有要改的或已經寫入，1 是還有要改的，2 是錯誤。
- 它不改標題：先照新節號改好標題，再跑它；同一章的節號不是 1、2、3 連續時，它會列出來。

#### template 與 twin

- 先把兩個 template 原本 2.3 到 2.10 的標題各加一號，再把 System Context 搬成 2.3，然後用 script 改節號：App 14 處、Skill-System 16 處。
  新寫的兩行，檔頭第 16 行與名稱的指示，被列為要人檢查的行，用的已經是新號。
- 一開始也先改了兩個 twin 的標題，但 twin 有未 commit 的修改時，`diff_md.py` 算不出 change set；所以把 twin 還原成 HEAD，再照 chinese skill 的 step 重做。
  標題照抄，兩行新句子翻譯，節號用 script 對 twin 自己的 HEAD 改。
- 標準的新句子照 twin 原有的譯法：Naming 譯「命名」、Placement 譯「位置」、topic 譯「項」、external system 寫「外部 system」。
- STE：`check_ste.py` 用 Step 3 模式比對改動前的副本，結果和改動前一樣：句長都在限制內，被動語態的 4 個 WARN 原本就有，唯一的 FAIL 來自比對副本的檔名。

**表 3：chinese run**

| run | source | change set | 結果 |
| --- | --- | --- | --- |
| 261116.9 | RSDC-App-tmp.md | 24 個 hunk，32 行 | parity 0 failure；change set 以外 450 行不變 |
| 261116.10 | RSDC-Skill-System-tmp.md | 25 個 hunk，33 行 | parity 0 failure；450 行不變 |
| 261116.11 | RSDC-Standard.md | 9 個 hunk，27 行 | parity 0 failure；771 行不變 |
| 261116.12 | gen-rsdc-skill 的 SKILL.md | 2 節 | parity 0 failure；21 節不變 |

#### 用複本驗證 script

- 在 scratchpad 複製 Home-RSDC 與 imp-home 的 SKILL.md，以及 InvestForge 的 StopPriceChecker-RSDC 與 check-stop-price 的 SKILL.md；InvestForge 的檔只讀不改。
- 用一支小 script 模擬改號：在 2.3 之前插入 System Context，2.3 以後的標題各加一號。
- check_rsdc.py 改用 [[Task 132.1]] 之前的 template 載入，因為新的 template 它載入不了；`--skill` 的引用檢查只看 RSDC 自己的節，不受影響。

**表 4：複本的結果**

| 複本 | 改號前 | 只改標題 | 跑完 script | 再跑一次 |
| --- | --- | --- | --- | --- |
| Home-RSDC 與 imp-home | 6 個 § 引用 PASS | 節名不符，FAIL | 改 71 處，PASS | 沒有要改的 |
| StopPriceChecker-RSDC 與 check-stop-price | 72 個 § 引用 PASS | 節名不符，FAIL | 改 143 處，PASS | 沒有要改的 |

- check-stop-price 沒寫節名的 § 引用有 20 個：§2.1 兩個、§2.2 七個、§2.3 一個、§2.5 三個、§2.6 兩個、§2.8 五個；script 都補上節名，例如 §2.8 改成 §2.9 *Rule Constants*。
  [[Task 132]] 原本說 12 個，是只算 2.3 到 2.10，又把 fenced block 裡的一個 §2.8 算進去。
- 那個 §2.8 在 Directory Structure 的目錄樹裡，script 把它列出來，要人改。
- 兩份複本改號前後，check_rsdc.py 的「no forward reference」都 PASS。

#### 找到的舊說法

[[Task 132.1]] 把 Dataflow 的 DFD 換成讀寫表，但這兩處還是 DFD 的說法，這個 task 沒改：
- 兩個 template 與 twin 的 Artifact Types：「Name a group only when the Dataflow draws several inputs as one node」；現在是讀寫表把幾份輸入寫成一列。
- gen-rsdc-skill 的 SKILL.md 第 636 行：「redrawn here, it would be a second copy of the RSDC's diagram」；現在 RSDC 的 Dataflow 是一張表。

這兩處，連同之後在三個 skill 找到的另外 5 處，都已記進 [[Task 132.4]] 的「要做的」。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - [RSDC-Standard.md](../skill-groups/common/references/RSDC-Standard.md)：System Context 成為第 2 章的一個主題，排在 Artifact Types 後、Dataflow 前；Dataflow 的 Required content 從 5 項減成 4 項，「Show the Dataflow as a System Context diagram and a read/write table」改成只用讀寫表。
  新的文字用 STE 寫，用 asd-ste 檢查。
  System Context 也寫了 Naming（名稱和 Terminology、Artifact Types 一致）與 Placement 兩條。
- ✅ Step 2 - 版本用做這個 task 那天的日期，取代 261116：Changes in This Version 只留一節，寫入 [[Task 132.1]] 與這個 task 的變更。
  做的那天是 2026-11-16，所以版本仍是 261116。
- ✅ Step 3 - 兩個 template，[RSDC-App-tmp.md](../skill-groups/common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md) 與 [RSDC-Skill-System-tmp.md](../skill-groups/archived/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md)，照表 1 改第 2 章；指向 2.3 以後各節的節號跟著改，App 15 處、Skill-System 17 處。
  其中第 16 行重寫，其餘 14 處與 16 處由 script 改。
- ✅ Step 4 - [gen-rsdc-skill](../skill-groups/archived/skills/gen-rsdc-skill/SKILL.md) 的範例照新節號改：
  - 第 631、636 行的 `§2.3 *Dataflow*` 改成 §2.4；第 631 行的 `§2.7 *Presentation Contract*` 改成 §2.8；第 631、643 行的 `§2.6 *Derivation Rules*` 與 `§2.6 *The Verdict*` 改成 §2.7。
  - 第 503 行的「2.7」指 CLI，但現在 template 的 CLI 已經是 2.8，改成 2.9；同一行的「3.1」照第 3 章的新編號改，由 [[Task 132.4]] 做。
- ✅ Step 5 - 改號 script：照一份 RSDC 改號前後的節名，對應舊號與新號，不假設一律加一，因為舊 RSDC 重寫時可能多出或少掉 Optional 的節。
  它改這份 RSDC 與引用它的檔裡的 § 引用與內文節號，沒寫節名的引用也改；認引用的規則和 [check_rsdc.py](../skill-groups/common/scripts/check_rsdc.py) 一樣；改完列出每一處，讓人看過。
  [[Task 132.5]] 與 Forge 都用它；它放在 `skill-groups/common/scripts/renumber_rsdc.py`。
- ✅ Step 6 - 重記依賴 RSDC-Standard 的指紋，照 [[Task 132.1]] 的做法：舊 RSDC 留給 [[Task 132.5]]，check-rsdc 的 README 留給 [[Task 132.2]]。
- ✅ Step 7 - 每個 twin 用 chinese skill 跟著改。
- ✅ Step 8 - [CHANGES.md](../skill-groups/common/CHANGES.md)：[[Task 132.1]] 那則併進這個 task 的 entry；告訴 Forge 第 2 章從 Dataflow 起往後移一號、用改號 script 改節號，並替沒寫節名的 § 引用補上節名，因為 [[Task 132.2]] 之後 check-rsdc 會判 FAIL。

## 5. 驗證

- 兩個 template 的第 2 章和表 1 一樣。
  結果：通過。
- 每個 twin 的 `check_parity.py` 與 `diff_md.py --verify` 通過。
  結果：四個 twin 都是 0 failure，見表 3。
- `check_ste.py` 對 RSDC-Standard.md 的新文字沒有新的發現。
  結果：通過，和改動前的結果一樣。
- 在一份舊 RSDC 與引用它的 skill 的複本上跑改號 script：check-rsdc 的 `--skill` 沒有節名不符的引用，沒寫節名的引用也指到原來那一節。
  結果：兩組複本都通過，見表 4。
- `depends_on.py check` 對兩個 template 是 UNCHANGED。
  結果：兩個 template 與 twin 都是 UNCHANGED；`check_rsdc.py --standard` 對兩個 template 都是 8 項 PASS。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- check_rsdc.py 載入新的 template 時停在「the template lacks: How to read the diagram:」；要用 check_rsdc.py 的 `--skill` 檢查引用，暫時可以用 [[Task 132.1]] 之前的 template 載入。
  這是工具的問題，由 [[Task 132.2]] 修。
- 一個檔已有未 commit 的修改時，chinese skill 的 `diff_md.py` 會判成 FULL；要先讓 twin 回到它的 baseline，再照 change set 改。

## 7. 日誌

### 2026-11-16

#### 當天摘要

- 提出
  - 建立 sub task，內容來自 [[Task 132]] 的決定：System Context 自成 2.3，Dataflow 不改名，新版取代 261116，寫一支改號 script。
- 使用者的決定
  - 使用者決定：System Context 圖的名稱和 Terminology、Artifact Types 一致，對名稱的步驟記在 [[Task 132.4]]；script 放在 `common/scripts/`、只改沒動過的舊行、補上沒寫節名的節名、預設只列出，加 `--write` 才寫檔。
- 結案
  - 完成：標準、兩個 template、gen-rsdc-skill 與四個 twin 照表 1 改好，新增 renumber_rsdc.py，在兩個 template 與兩組複本上驗過；CHANGES.md 併成一則。
- 記下舊說法
  - 「找到的舊說法」記進 [[Task 132.4]]，連同另外 5 處。

#### 當天成果

- 狀態：完成——System Context 成為 2.3，Dataflow 起各節往後移一號；新的 renumber_rsdc.py 改節號，在兩個 template 與兩組複本上驗過。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；4 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——System Context 成為 2.3，Dataflow 起各節往後移一號；新的 renumber_rsdc.py 改節號，在兩個 template 與兩組複本上驗過。
