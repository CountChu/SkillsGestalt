# Task 136 - 探討 imp-app update 改成先改 code、再改 RSDC 與相關文件

**Status**：完成——imp-app 改成 update 只改程式、doc 寫文件，update 有 dsl 草稿 step，imp-home 的 update 會跑 c4；驗證 run 261120.1 的 `--c4` 是 0 FAIL；不清楚之處移到 [[Task 159]]。
**Raised**：2026-11-17，使用者提議 imp-app 的 update 讓 AI 先改 code，RSDC 與相關文件只用來快速找到要改的 code，改完 code 再改文件，最後檢查 code 與文件是否一致。
**Depends on**：[[Task 132.4]]

## 1. 背景

- 使用者的提案是 update 的這個順序：
  1. AI 讀 RSDC 與相關文件，只為了快速找到要改的 code。
  2. AI 先改 code。
  3. 改完 code，再改 RSDC 與相關文件。
  4. 最後檢查 code 與文件是否一致。
- 現在的 imp-app 正好相反，見 [imp-app 的 SKILL.md](../skill-groups/common/skills/imp-app/SKILL.md)：
  - MUST FOLLOW 的第一條說，從 reverse 起由文件決定 code；update 先改 app documents，再改 code。
  - 它的理由是：先寫 code、事後才描述的設計只是一份紀錄，對下一個讀者沒有價值。
  - Step 3 的標題就是 Update the Documents then the Code：每個需求先決定落在文件的哪裡，寫進 design pair 或 wireframe pair，再改 code、寫 unit test、在副本上重跑 verification obligations。
- 使用者提出這個做法的動機，見表 1。

**表 1：使用者的動機**

| # | 動機 | 說明 |
| --- | --- | --- |
| 1 | 先改文件太慢、太貴 | 一個小改動要先改兩對中英文件，才輪到 code |
| 2 | 文件先改容易和 code 脫節 | 實作時才發現設計要改，文件得重寫 |
| 3 | 以 code 為準比較可靠 | code 可以跑測試驗證，文件不行 |

## 2. 結論

- 第 1–3 步的紙上分析完成，見「過程」的「兩種順序的差別」「一致性檢查的候選」「對各份文件的影響」三節。
- 第 4 步的沙盒試驗完成，見「沙盒試驗的準備」與「沙盒試驗的結果」兩節，兩次 run 的比較見表 10。
  只有一個需求、一個 app，兩種順序各跑一次，樣本小。
- 使用者看過試驗結果後提出新做法，並決定改文件用新的 doc 指令，見「先改程式、試用到符合，最後用 doc 寫文件」一節。
- 第 5 步的真人試驗由使用者決定省略；第 6 步的結論就是本章，要改 imp-app 的地方與待探討各項的建議見「省略真人試驗與結論」一節。
- **建議：採用新做法**：
  - update 只改程式；一輪的第一次 update 先在文件中定位落點，只讀不寫（關卡 1），落點找不到時照現行規則先問使用者，不寫 code。
  - 使用者用 start 試用，不符預期就再 update；每一次的回饋，也就是否決的做法，記進 `Prompts.md`。
  - 使用者說符合之後跑 doc：把上一次 doc 之後改的程式寫進文件，先寫需求、代價與否決的做法，再寫設計（關卡 2）；最後逐項比對 code 與文件的 diff，重跑 c4。
  - 不用 reverse 改文件：它從程式重新產生整份 RSDC，會刪掉代價與否決的做法，也要重新打開第一次 update 後就關上的 reverse；比較見表 11。
  - 要改 imp-app 的地方見表 14，待探討各項的建議見表 15；改不改 imp-app 等使用者看過結論後決定，決定後再開 sub task。
- **理由**：
  - 需求被誤解時，現行做法每誤解一次就要重寫兩對中英文件；新做法只在使用者說符合之後寫一次。
    沙盒試驗的需求明確、只跑一輪、使用者是 AI，所以看不出這一點。
  - 「符合預期」由使用者自己操作來確認；現行的 update 沒有這一步。
  - update 改、start 讓使用者試、doc 寫文件，保留 imp-app 的「沒有一個指令同時改 app 又判斷它」。
  - MUST FOLLOW 第一條擔心的「事後描述只是一份紀錄」，在新做法下只成立一半：寫文件時決定還新，意圖還在；但反覆好幾次之後，早先試過又放棄的做法容易忘掉，所以要關卡 2，也要每一次試用的紀錄。
  - lifecycle 那條（update 之後不從 code 重新產生文件）仍然成立：doc 只改這一輪的節，不重新產生文件。
  - 「文件放不下的改動，code 也不該有」這個關卡，現行做法在寫文件時觸發；新做法若不先定位落點，會在反覆改完程式後才觸發，所以要關卡 1。
- **沒有被試驗證實的部分**：
  - 需求被誤解時文件只寫一次：沙盒試驗只有一輪、需求明確，真人試驗又省略了。
  - 關卡 1 擋下「放不進文件的改動」：試驗中沒有發生。
  - 反覆好幾次之後，否決的做法都進了文件：試驗只有一輪，而那一輪的 8 個只有 3 個進了文件。
  - doc 以 hash 找出上一次 doc 之後改了哪些檔（表 15 第 1 項）：沒有試過。
  - 時間：新做法要多花使用者試用的時間；沙盒試驗中，兩種順序花的 AI 時間差不多。
- **一致性檢查，建議組合四項**：重跑 verification obligations 與 unit test（現行 Step 3 已有）、check-rsdc 加 `--c4`（檔與 view）、AI 逐項比對這一輪 code 的 diff 與文件的 diff、check-rsdc 本身（文件的格式與 twin）。
  從 code 重新產生 RSDC 不建議，因為它正好刪掉 code 看不出來的內容；有標記的註解列為輔助，要先做彙整工具。
- **沙盒試驗支持先改 code 的地方**：
  - 先改 code 的那次，文件沒有變成描述 code：2.6 寫了理由、代價與 Never，2.7 還多了一條呈現規則。
  - 先改文件的那次要回頭改兩處，也漏了一處：4.5 的 Proven by 要等 probe 跑完才寫得出來，3.3 在跑測試時才補上 `tests/__pycache__/`，4.2 的模組清單沒有列測試用的 `unittest` 與 `copy`。
  - 先改 code 的那次從實際的 diff 寫文件，寫到了 2.2、4.2 這種 code 寫完才出現的內容。
- **沙盒試驗沒有支持、或還沒解決的地方**：
  - 時間沒有變短：先改文件 1069 秒，先改 code 1186 秒；兩次改的檔一樣，文件的工作量不因順序而少，表 1 的動機 1 這次沒有得到支持。
  - 關卡 1 的落點表漏了 5 處，都在寫文件時才補上；「放不下的改動」這次沒有發生，關卡 1 的用途沒有被試到。
  - 放棄的做法：先改 code 的那次記了 8 個，只有 3 個進了文件，其餘留在 Working Dir，跑完就沒人讀。
  - 有標記的註解和 2.6 寫的代價是同一件事的兩份，會互相脫節。
  - check-rsdc 加 `--c4` 兩次都和基準一樣，沒有抓到落差：這次的改動在一個 component 之內。
    這一輪唯一找到的文件與 code 落差，是先改 code 那次的 AI 逐項比對 diff 找到的：design pair 沒寫出預設代號是 3120。

- **第 8 項的結果**：
  - imp-app 的 update 加了 dsl 草稿 step：落點會改 C4 結構時，在 Working Dir 擬 `dsl-draft-{K}/workspace.dsl`，不覆蓋 `docs/c4/workspace.dsl`，也不進比對；check-skill run 261120.21 與 261120.22 找到的項目都已套用。
  - imp-home 的 update 在程式結構改變時對 target 跑 c4、重新嵌圖、以 `--c4` 比對；check-skill 迴圈跑滿 20 輪，留下的 4 個問題都已修正。
  - 驗證：imp-app run 261120.1 的 doc 之後 `--c4` 是 PASS 48、0 FAIL、0 WARN；把 doc 之前的 RSDC 拿去比是 2 個 FAIL，表示 `--c4` 抓得到文件落後；驗證時記下的 7 個不清楚之處移到 [[Task 159]]。

Sub task：
- [[Task 136.1]] ✅ imp-app 加 doc 指令，update 改成只改程式

## 3. 過程

### 2026-11-17 提出時的狀態

- 開 task 之前，分兩輪問了使用者 6 個問題，決定見表 2。

**表 2：使用者的決定**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 本 task 的範圍 | 先探討；決定改 imp-app 之後，修改另開 sub task |
| 2 | 怎麼檢查 code 與文件一致 | 列為待探討的選項，在本 task 比較 |
| 3 | 「RSDC 及相關文件」包含哪些 | design pair、wireframe pair、C4 model 與 workspace.dsl、Prompts.md 等其他文件（verification obligations） |
| 4 | 動機 | 表 1 的三項都是 |
| 5 | 是否比較「兩種順序並存」，例如 update 加一個選項 | 不要；只比較現行的先改文件與提案的先改 code |
| 6 | 是否用真實 app 試驗 | 要：在沙盒用 app 的副本，以一個小需求各跑一次，不動原 app |

### 2026-11-17 用註解保存決定

- 使用者提出：code 看不出來的內容，例如接受的代價、放棄的做法、記下的缺陷，可以寫成 code 的註解。
- 註解只能保存一部分；能與不能的內容見表 3。
- 由此得到一個候選做法：能綁在 code 上的決定寫成有固定標記的註解，例如 `# Decision:`、`# Cost:`、`# Defect:`；update 的最後由工具把這些註解彙整進 RSDC，再檢查兩者一致。
  跨模組的決定和刪掉的功能，仍然直接寫進 RSDC。
- 標記的格式還沒決定，上面只是例子。
- 開始修改之前，分兩輪問了使用者 5 個問題，決定見表 4。

**表 3：註解能與不能保存的內容**

| # | 內容 | 註解能不能保存 | 原因 |
| --- | --- | --- | --- |
| 1 | 綁在某段 code 上的決定與代價 | 能 | 註解在 code 旁邊，改 code 的人一定看到 |
| 2 | 某個函式已知的缺陷 | 能 | 可寫成 `# Defect:` 之類的註解 |
| 3 | 放棄的做法 | 不能 | 沒採用的方案不在 code 裡，沒有地方可以放 |
| 4 | 跨模組的決定 | 不能 | 牽涉很多檔，沒有單一位置 |
| 5 | 刪掉功能的代價 | 不能 | code 刪掉，註解也跟著刪掉 |
| 6 | 註解是否過時 | 不能保證 | 只改 code 不改註解很常見，沒有工具能檢查註解是否正確 |
| 7 | 不讀 code 就能掌握全貌 | 不能 | 散在各檔，也沒有中文版；要工具彙整成文件才行 |

**表 4：加入註解做法時使用者的決定**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 放進「要做的」哪裡 | 併進第 3 步，作為候選做法 |
| 2 | 註解的標記格式 | 只舉例，格式在探討時決定 |
| 3 | 註解的限制 | 記進第 3 章，用表格，見表 3 |
| 4 | 工具彙整註解進 RSDC | 列為第 2 步一致性檢查的候選 |
| 5 | 沙盒試驗 | 仍跑兩次；先改 code 的那次就用註解保存決定 |

### 2026-11-18 開始前的決定

- 動手前分兩輪問了使用者 6 個問題，決定見表 5。

**表 5：開始第 1–3 步時使用者的決定**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 這次做到哪 | 先做第 1–3 步的紙上分析，第 4 步的沙盒試驗下次做 |
| 2 | 沙盒試驗用哪個 app | InvFinSight：唯一有 `docs/c4/workspace.dsl` 的 app；只複製到 scratchpad，不動 InvestForge |
| 3 | 小需求由誰定 | 我讀過 RSDC 後提 3 個，使用者選一個 |
| 4 | 分析怎麼寫 | 第 3 章分三節，各一張表；第 2 章只寫初步結論 |
| 5 | 要不要先給傾向 | 給初步傾向，等試驗確認；不改 imp-app |
| 6 | 收尾 | Status 改為進行中、總表改 🔄，並 commit |

### 2026-11-18 兩種順序的差別

- 現行做法見 [imp-app 的 SKILL.md](../skill-groups/common/skills/imp-app/SKILL.md) 的 Step 3；提案的四步見第 1 章。
- 兩者共同的部分：都先讀 app documents；都寫 unit test、在副本上重跑 verification obligations；都在 lifecycle record 與 prompt log 記這一輪。
- 不同的部分見表 6。

**表 6：現行做法與提案每一步的差別**

| # | 項目 | 現行（先改文件） | 提案（先改 code） |
| --- | --- | --- | --- |
| 1 | 讀文件的目的 | 決定需求落在 design pair 或 wireframe pair 的哪一節（repaint test） | 快速找到要改的 code |
| 2 | 第一個寫的 | design pair 與 wireframe pair，中英兩份 | app dir 的 code |
| 3 | 第二個寫的 | code，照文件改 | 文件，照 code 與這次的決定改 |
| 4 | 誰是準 | 文件；code 與文件不符時改 code | 寫的時候 code 是準，寫完後文件是準 |
| 5 | 文件放不下的改動 | 寫文件時就發現，問使用者，不寫 code | 寫完 code 才發現，code 可能白寫 |
| 6 | 刪掉功能的代價 | 先寫進文件，再刪 code | 刪 code 後再寫；code 已經看不到被刪的部分 |
| 7 | 實作時發現設計要改 | 回頭改已寫好的文件 | 不必回頭，文件最後才寫 |
| 8 | 小改動的成本 | 兩對文件都要先改才輪到 code | code 先改好就能測，文件最後一次改 |
| 9 | 最後的一致性檢查 | 沒有專門的 step；靠重跑 verification obligations | 提案第 4 步，方法見「一致性檢查的候選」 |

- MUST FOLLOW 的兩條理由在提案下的狀況：
  - 第一條「從 reverse 起由文件決定 code，事後描述的設計只是紀錄」：只成立一半。
    reverse 寫的文件是從 code 推回來的，沒有人知道當初的意圖；提案是同一輪剛做完決定的 AI 寫文件，意圖還在。
    會流失的是表 6 第 5、6 項：放不下的改動、刪掉的部分與放棄的做法。
  - 第二條「lifecycle 單向，update 之後不從 code 重新產生文件」：仍然成立。
    提案每一輪都手改文件，不重新產生，code 看不出來的內容不會被刪。
- 第 3 步「Re-prove what the change could have broken」與 Step 4（test）兩種順序都一樣，不受影響。

### 2026-11-18 一致性檢查的候選

- 比較的是第 4 章第 2 步列的 5 個候選，再加上現行 Step 3 已有的「重跑 verification obligations 與 unit test」，見表 7。

**表 7：一致性檢查的候選**

| # | 候選 | 檢查什麼 | 抓不到什麼 | 現在有沒有 | 初步評估 |
| --- | --- | --- | --- | --- | --- |
| 1 | 重跑 verification obligations 與 unit test | code 是否做到文件寫的、有 obligation 的主張 | 沒有 obligation 的主張；文件漏寫的新行為 | 有，Step 3 | 保留，兩種順序都要 |
| 2 | AI 在 update 最後自己比對 | 這一輪 code 的 diff 每一處，在文件的 diff 有沒有對應的句子，反過來也一樣 | 比對本身沒有工具驗證，可能漏看 | 沒有，要加進 Step 3 | 採用；範圍限在這一輪的 diff，比對整份太大 |
| 3 | check-rsdc | RSDC 的格式、RSDC Standard、twin 的 parity | code 與文件是否一致 | 有 | 採用，但它只管文件本身 |
| 4 | check-rsdc 加 `--c4` | 3.3 的 component 與檔、view、dynamic view 是否和 `workspace.dsl` 一致 | 行為與規則；關係與 record 的 writer 要等 [[Task 132.10]] | 有，[[Task 132.8]] | 採用，搭配第 4 章第 8 步重跑 c4 |
| 5 | 用 c4 從 code 重畫 `workspace.dsl` 再比較 | 架構：component、檔與關係 | 和第 4 項相同 | 有 c4 | 併入第 4 項，不另外做 |
| 6 | 用 gen-rsdc-app 從 code 重新產生 RSDC 再比較 | 整份 RSDC | 接受的代價、放棄的做法、記下的缺陷，正好是 lifecycle 那條要保護的；差異大多是措辭 | 有 gen-rsdc-app，但沒有比較的用法 | 不建議 |
| 7 | 有標記的註解彙整進 RSDC 再比對 | 綁在 code 上的決定、代價與缺陷 | 表 3 第 3–7 項 | 沒有，要做彙整工具 | 列為輔助；先在第 4 步試寫註解，看值不值得做工具 |

- 初步建議組合第 1、2、3、4 項：第 1 項管行為，第 4 項管架構，第 2 項補兩者之間的空隙，第 3 項管文件本身。

### 2026-11-18 對各份文件的影響

- 「RSDC 及相關文件」照表 2 第 3 項：design pair、wireframe pair、C4 model 與 `workspace.dsl`、Prompts.md 與 verification obligations。
- 每份文件在提案下何時寫、風險與對策見表 8。

**表 8：提案對各份文件的影響**

| # | 文件 | 現行何時寫 | 提案何時寫 | 風險 | 對策 |
| --- | --- | --- | --- | --- | --- |
| 1 | design pair 的 Requirements 與 Specification | code 之前 | code 之後 | 照 code 描述，寫成實作細節，違反 RSDC Standard 的章節方向 | 先寫需求與代價，再寫設計；check-rsdc 檢查 forward reference |
| 2 | design pair 的 Design | code 之前 | code 之後 | 放棄的做法沒寫 | 寫文件時列出這一輪考慮過、沒採用的做法 |
| 3 | design pair 的 Verification Obligations | 和 code 同一輪 | 和 code 同一輪 | 不變 | — |
| 4 | wireframe pair | code 之前 | code 之後 | 照畫面描述，漏掉 visibility state | 對照 repaint test 寫；Step 4 的 UI test 仍以它為準 |
| 5 | C4 model 與 `workspace.dsl` | 第 4 章第 8 步：改完 RSDC 與 code 後重跑 c4 | 相同 | 不變；先改 code 反而讓重跑 c4 時 code 已經是最後的樣子 | 第 8 步照做 |
| 6 | Prompts.md（prompt log） | 這一輪的最後 | 相同 | 不變 | 也可記下這一輪放棄的做法 |
| 7 | 中文 twin | 和英文檔同一輪 | 相同 | 不變 | — |

- code 看不出來的內容（表 3）在提案下的寫法：
  - 綁在某段 code 上的決定、代價與已知缺陷（表 3 第 1、2 項）：寫 code 時就寫成有標記的註解，寫文件時再寫進 design pair。
  - 放棄的做法、跨模組的決定、刪掉功能的代價（表 3 第 3–5 項）：註解放不下，在寫文件時直接寫進 design pair；刪掉功能時，刪 code 之前先記下被刪的部分，例如記在這次 run 的 Working Dir。
  - 標記的格式還沒決定。
    初步建議 `# Decision:`、`# Cost:`、`# Defect:` 三種，不寫 RSDC 的節號：MUST FOLLOW 不讓文件互相指節號，同樣的理由，節號寫在 code 裡也會失效。
- 第 4 步試驗的小需求，我提了 3 個類型不同的候選，等使用者選：
  - 加功能：計算紀錄頁（`/history`）加一個匯出 CSV 的按鈕。
    會改到 2.7 Presentation Contract、2.8 HTTP API、wireframe 的 Page 3、python kernel 與 server。
  - 改規則：EV 的算法扣掉少數股權。
    會改到 2.6 Derivation Rules 的 EV、formula engine 與它的 unit test。
  - 刪功能：拿掉批次下載頁「不略過已存的財報」的選項。
    會改到 2.7 的一條與 wireframe 的 Page 4，要寫刪掉的代價。

### 2026-11-18 沙盒試驗的準備

- 動手前分兩輪問了使用者 6 個問題，之後更正一次需求，決定見表 9。
- 我原本提的「EV 扣掉少數股權」前提錯了：InvFinSight 已有 `includeNciInEv` 開關，可把 36XX 非控制權益加進 EV；少數股權是加進 EV，不是扣掉。
  使用者改選同類的改規則需求。
- 給兩次試驗的需求，原話是：「EV 另外加計特別股股本（3120 特別股股本），在 app.config.json 加一個開關，預設開啟。」
  中鋼 2002-2026-Q2-C 的 3120 是 382,680 仟元，可用來驗證。
- 副本：
  - 把 InvestForge 的 InvFinSight 複製到 scratchpad 的 `t136/base`，再複製成 `t136/A` 與 `t136/B`。
  - InvestForge 沒有改動：21:00 之後，它的 InvFinSight 下沒有任何檔被改。
  - 基準的 C4 model 沒有在副本重跑：用 [[Task 132]] 的 fork 在 c4 run 261118.1 對同一份 code 畫的 `workspace.dsl`，每個元素都有 source；那份副本只有 RSDC 和原 app 不同。
  - InvFinSight 原本沒有 `tests/`，兩次試驗都要新建。
- 基準的檢查：
  - check-rsdc 加 `--c4` 是 7 個 FAIL，因為 RSDC 還是舊格式：Dataflow 還畫 DFD、沒有讀寫表，3.3 沒有寫每個 component 的檔。
  - 加 `--tw` 是 PASS、2 個 WARN。
  - 試驗只比和基準的差別。
- 兩次試驗由兩個 subagent 同時跑，各在自己的副本，不能讀 `tasks/`，也看不到對方：
  - A 照 imp-app Step 3 的現行順序，先改文件。
  - B 照提案加兩道關卡：先寫落點表 landing.md，再改 code 並寫有標記的註解，再寫文件，最後逐項比對這一輪 code 的 diff 與文件的 diff。
  - 兩次都跳過 Step 0 與 run record；update 做完後跑 c4 的 Step 0–5，不開 Structurizr local，再跑 check-rsdc。

**表 9：沙盒試驗前使用者的決定**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 小需求 | 先選「EV 扣少數股權」，前提錯了之後改為「EV 加計特別股股本」 |
| 2 | 誰跑 | 兩個 subagent 各跑一次，互相看不到 |
| 3 | c4 | 兩次都在最後重跑 c4，並以 check-rsdc 加 `--c4` 比對 |
| 4 | 註解的標記 | `# Decision:`、`# Cost:`、`# Defect:`，不寫 RSDC 的節號 |
| 5 | 先改 code 那次的關卡 | 套用第 2 章的兩道關卡 |
| 6 | 收尾 | 結果寫進第 3 章並 commit；第 6 步的結論等使用者看過再寫 |

### 2026-11-18 沙盒試驗的結果

- 兩次都做完。
  我核對了 check-rsdc 的結果、兩組 unit test 在自己的副本與基準 code 上的結果、2002 的 3120 金額、B 的註解，以及 B 的 `docs/c4/` 沒變，都和它們的回報相符。
- 兩次 run 的比較見表 10。
- 發現：
  1. 兩次改的檔一樣：程式 `app.config.json`、`magic_formula.py`、`magic.js` 與 `README.txt`，文件兩對 RSDC 與 Wireframe、`Prompts.md`，lifecycle record，加上新的 `tests/`。
     順序不改變文件的工作量。
  2. 先改文件的那次，design pair 一定要改兩次：4.5 的 Proven by 要等 probe 跑完才寫得出觀察，所以新的列先寫 *not verified*，事後再填；Step 3 沒有說這件事。
  3. 先改文件的那次，跑測試時才發現 3.3 漏了 `tests/__pycache__/`，回頭補上。
     它也漏了 4.2：測試用了 `unittest` 與 `copy`，4.2 的模組清單沒有列；這是我核對時找到的，它自己沒有發現。
  4. 先改 code 的那次，文件沒有變成描述 code：2.6 寫了加計的理由、以面額計入的代價與三條 Never，2.7 多了一條呈現規則「EV 顯示的組成要和它加總的部分一樣」，2.10 的目標表也跟著改。
  5. 先改 code 的那次，落點表列的節最後都寫了，但漏了 5 處：2.2（code 新增 `evCaption`）、4.2（測試用到的模組）、2.7 與 2.10（寫理由時才發現需要的呈現規則），以及 wireframe 表下的說明；都在關卡 2 寫文件時補上。
  6. 放棄的做法：B 的 notes.md 記了 8 個，例如特別股用市價、在 code 裡設 fallback、新增第 15 個 block；只有 3 個寫成 Never 或代價進了文件，其餘留在 Working Dir。
     A 沒有留下它考慮過幾個做法的紀錄。
  7. 註解：B 在 `magic_formula.py` 寫了 3 個 `# Decision:` 與 4 個 `# Cost:`，在 `magic.js` 寫了 1 個 `// Decision:`，沒有 `# Defect:`。
     JSON 不能寫註解，JS 要用 `//`；2.6 的代價和 `# Cost:` 註解寫的是同一件事，成了兩份。
  8. 一致性檢查：
     - check-rsdc 加 `--c4` 兩次都和基準一樣，只有行號變；這次的改動在一個 component 之內，沒有新增 component 或 view，它沒有東西可抓。
     - B 逐項比對 diff，找到 1 個落差並補上：design pair 沒寫出預設代號是 3120。
     - unit test 與 probe 兩次都證明了行為：2002 的 EV 在開關開與關時差 382,680，正是 3120 的金額。
  9. 重跑 c4：B 的 `workspace.dsl` 沒變；A 只改了 App config 的描述，連帶 6 個 view 檔；兩次各花約 4 分鐘，大多在重讀 source。
  10. <!-- keep-english: ok --> 兩次都看到、也都沒改原本就有的錯：README 把 ebitBasis 的預設寫錯；B 另外看到 wireframe 寫「共 12 個計算步驟」，頁面實際是 14 個。
  11. A 提出 Step 3 兩個不清楚的地方：「重跑點名到這個 component 的 verification obligations」點名到 9 列，大多沒有可以跑的程序，它只跑了 4 列；repaint test 判斷不了 EV 卡片的副標該放哪一對文件。
- 限制：
  - 一個需求、一個 app，各跑一次，由 subagent 跑。
  - 試驗期間，別的 session 在 21:28 改了 c4 的 SKILL.md 與 modeling rules，21:29 改了 RSDC-App-tmp.md。
    A 的 c4 在 21:27 跑完，用的是舊規則；B 以新的 template 重跑基準，結果和舊的一樣。
  - 兩次試驗照沙盒的指示沒有寫 run record，所以 c4 run 261118.3 與 261118.4 之後被 [[Task 132]] 的 run 重用，兩個目錄混了試驗留下的檔；試驗的 c4 結果目前仍在 scratchpad 的 `t136/A` 與 `t136/B`。

**表 10：兩次 run 的比較**

| # | 項目 | A：先改文件 | B：先改 code |
| --- | --- | --- | --- |
| 1 | update 本身的時間 | 1069 秒（21:05:16–21:23:05） | 1186 秒（21:05:32–21:25:18），含逐項比對 diff 與量測全部 175 份 filing |
| 2 | 重跑 c4 的時間 | 254 秒（c4 run 261118.3，之後被重用） | 226 秒（c4 run 261118.4，之後被重用） |
| 3 | design pair 改的節 | 2.5、2.6、3.2、3.3、4.5 | 2.2、2.5、2.6、2.7、2.10、3.2、3.3、4.2、4.5 |
| 4 | wireframe pair | Page 2：EV 卡片的副標、第 13 個 block、一列缺代號的例子 | Page 2：EV 卡片、第 13 個 block 與表下的說明、一列警示的例子 |
| 5 | unit test | 8 個；在基準 code 上 5 個失敗 | 10 個；在基準 code 上 8 個失敗 |
| 6 | 回頭改文件 | 2 處：4.5、3.3 | 沒有；落點表漏的 5 處在寫文件時補上 |
| 7 | 留下的落差 | 4.2 沒列 `unittest` 與 `copy`（我核對時找到）；它自己列出 3 處，例如 `magic.html` 的提示仍是書上的公式 | 逐項比對找到 1 處並補上，沒有留下已知的落差 |
| 8 | check-rsdc 加 `--c4` | 和基準一樣，7 個 FAIL | 和基準一樣，7 個 FAIL |
| 9 | check-rsdc 加 `--tw` | PASS、2 個 WARN；term 的 WARN 多 7 條 | PASS、2 個 WARN；term 的 WARN 多 7 條 |
| 10 | `docs/c4/` | App config 的描述與 6 個 view 檔 | 沒變 |

### 2026-11-18 先改程式、試用到符合，最後用 doc 寫文件

- 使用者看過沙盒試驗的結果後提出新做法：先改程式，讓使用者實際操作 app 一次，發現不符預期就再改程式，直到符合預期，最後再改文件。
- 和沙盒試驗 B 的差別：
  - B 只跑一輪，由 AI 自己測；新做法反覆到使用者說符合，文件只在最後寫一次。
  - 需求被誤解時，現行做法每誤解一次就要重寫兩對中英文件；沙盒試驗的需求明確、只跑一輪，看不出這一點。
- 使用者接著問：改文件那一步要新增一個 doc 指令，還是用 reverse；比較見表 11。
- 查到的相關規則，都在 [imp-app 的 SKILL.md](../skill-groups/common/skills/imp-app/SKILL.md)：
  - Workflow 的「No command both changes the app and judges it」：vibe、reverse 與 update 結束時留下檔案、不留 server；test、start 與 deploy 只在 app dir 寫 lifecycle record 的一筆。
  - Step 0 的 gate：history 有 `update` 之後，reverse 一律被拒絕；test、start 與 deploy 不會因為 lifecycle 被拒絕。
  - Step 6：phase 是 `vibe` 時，deploy 只警告、不拒絕。
  - Step 3 的 probe 只在 Working Dir 的副本、另一個 port 上跑，不碰 app dir。
  - [resolve_session.py](../skill-groups/common/skills/imp-app/scripts/resolve_session.py) 的 `COMMANDS` 只有 vibe、reverse、update、test、start、deploy；加 doc 要改它。
- 動手前分兩輪問了使用者 8 個問題，決定見表 12。
- 新做法的流程，初步如下：
  1. update：第一次動手前先在文件中定位落點，只讀不寫（關卡 1）；然後在 app dir 改程式，不改文件。
  2. 使用者用 start 開 app 試用。
     不符預期就再跑 update；每一次都記下試了什麼、哪裡不對、改成什麼，這些就是否決的做法。
  3. 使用者說符合之後跑 doc：
     - 比對上一次 doc 完成時的程式快照與現在的程式，不論是 update 改的還是在 skill 外手改的。
     - 把差別寫進 design pair 與 wireframe pair 的中英兩份，先寫需求、代價與否決的做法，再寫設計（關卡 2）。
     - 寫 verification obligations，逐項比對這一輪 code 的 diff 與文件的 diff，重跑 c4，並以 check-rsdc 加 `--c4` 比對。
     - 最後存一份新的程式快照，記進 lifecycle record。
  4. 程式改了、還沒 doc 時：deploy 警告，其他指令照常；每次 update 與 start 都提醒文件落後於程式。
- 待探討：
  - 程式快照放哪裡：例如某次 run 的 Working Dir，由 lifecycle record 指到它；或 app dir 裡的一個目錄，但會改到 fixed shape。
  - 每一次的回饋與否決的做法記在哪裡：每次 update 本來就在 `Prompts.md` 記一輪，可能就夠；doc 要讀它。
  - unit test 在最後一次 update 寫，還是在 doc 寫。
  - MUST FOLLOW 第一條要改寫：它說 reverse 之後任何時候都不能先寫程式、事後再描述。
  - 第一次 doc 之前沒有快照：從現在的 update 改成新做法的 app，第一次的起點怎麼定。
  - 試用時存下的資料留在真的資料裡，例如 InvFinSight 的計算紀錄會留下用中間版本算出的 EV；這是表 12 第 2 項接受的代價。

**表 11：改文件用 doc 指令與用 reverse 的比較**

| # | 項目 | 新的 doc 指令 | reverse |
| --- | --- | --- | --- |
| 1 | 寫什麼 | 只寫上一次 doc 之後改的程式，一節一節改 | 從程式重新產生整份 design pair |
| 2 | code 看不出來的內容：代價、否決的做法、缺陷 | 保留，並從試用的紀錄寫進新的 | 刪掉：gen-rsdc-app 從 source 推導，看不到它們 |
| 3 | lifecycle | 不變：reverse 照舊在第一次 update 後關上 | 要重新打開：Step 0 拒絕 history 有 `update` 的 reverse |
| 4 | 文件改動的大小 | 只有這一輪的節，中英兩份一起改 | 整份重寫，措辭大量改變，twin 也整份重翻 |
| 5 | skill 外手改的程式 | 能補，比對程式快照 | 能補，但其他內容也一起重寫 |
| 6 | 要改 imp-app 的地方 | 新的 command、它的 step 與 gate、`COMMANDS` | gate，以及 MUST FOLLOW 的 lifecycle 兩條 |

**表 12：新做法與 doc 指令的決定**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 改文件那一步用什麼 | 新增 doc 指令；不用 reverse，也不併進 update 的收尾 |
| 2 | 反覆修改時怎麼試用 | update 改 app dir，使用者用 start 試；保留「沒有一個指令同時改 app 又判斷它」，代價是試用時存下的資料留在真的資料裡 |
| 3 | 程式改了、還沒 doc 時 | deploy 警告，其他照常；每次 update 與 start 都提醒文件落後 |
| 4 | doc 能不能補 skill 外手改的程式 | 能：比對上一次 doc 完成時的程式快照與現在的程式；快照放哪裡待探討 |
| 5 | 怎麼記 | 第 3 章加這一節，第 4 章加真人試驗一步，第 2 章跟著改 |
| 6 | 初步傾向 | 改為新做法，B 的兩道關卡併進來；仍等真人試驗 |
| 7 | 真人試驗的需求 | 之後由使用者給：真的想要、有點模糊或和畫面有關的需求；在 InvFinSight 的副本做 |
| 8 | 收尾 | 跑 `check_tasks.py`，通過就 commit |

### 2026-11-18 省略真人試驗與結論

- 使用者決定省略第 5 步的真人試驗，現在就寫第 6 步的結論；問了兩輪 8 個問題，決定見表 13。
- 結論依據紙上分析（表 6–8）、沙盒試驗（表 10）與新做法的分析（表 11、表 12）；建議、理由與沒有被試驗證實的部分寫在第 2 章。
- 要改 imp-app 的地方見表 14，依 [imp-app 的 SKILL.md](../skill-groups/common/skills/imp-app/SKILL.md) 現在的章節；imp-app 沒有 README.md。
- 「先改程式、試用到符合，最後用 doc 寫文件」一節的 6 項待探討，建議見表 15；改 imp-app 的 sub task 動手前，再和使用者確認。

**表 13：省略真人試驗時使用者的決定**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 第 5 步的真人試驗 | 省略；第 4 章的第 5 步標成省略，保留編號 |
| 2 | 結論 | 現在就寫，依紙上分析與沙盒試驗；不改 imp-app |
| 3 | 沒有被試驗證實的部分 | 在結論裡寫明 |
| 4 | 6 項待探討 | 結論給建議，改 imp-app 的 sub task 動手前再確認 |
| 5 | 第 7 步的 sub task | 先不開，等使用者看過結論 |
| 6 | 狀態 | 仍是進行中，等使用者決定改不改 imp-app |
| 7 | 第 5 章的真人試驗那一條 | 保留，寫明不適用 |
| 8 | 收尾 | 跑 `check_tasks.py`，通過就 commit |

**表 14：要改 imp-app 的地方**

| # | 位置 | 要改什麼 |
| --- | --- | --- |
| 1 | DEDICATED TERMINOLOGY | 加 **doc**；**update** 改為只改程式；**lifecycle** 與 **phase** 加上 doc |
| 2 | MUST FOLLOW 第一條 | 改寫，見表 15 第 4 項 |
| 3 | MUST FOLLOW 的 lifecycle 一條 | history 有 update 或 doc 之後拒絕 reverse；理由不變 |
| 4 | MUST FOLLOW「code 比文件新時先說」 | 由 doc 補上；update 與 start 提醒文件落後於程式 |
| 5 | Workflow 的 routing | 加 doc 的 step；doc 屬於改檔、不留 server 的一組 |
| 6 | Step 0 的 gate | doc 需要程式與 app documents；記下這一輪還沒 doc |
| 7 | Step 3（update） | 拿掉寫文件；一輪的第一次 update 先定位落點（關卡 1）；寫 unit test；在 `Prompts.md` 記每一次的回饋 |
| 8 | 新的 doc step | 找出上一次 doc 之後改的檔，寫進兩對文件（關卡 2），寫 verification obligations，逐項比對 diff，重跑 c4 並以 check-rsdc 加 `--c4` 比對，記下新的 hash |
| 9 | Step 5（start）與 Step 6（deploy） | 文件落後時，start 提醒，deploy 警告 |
| 10 | Prompt Examples | 加 doc 的 prompt |
| 11 | [resolve_session.py](../skill-groups/common/skills/imp-app/scripts/resolve_session.py) | `COMMANDS` 加 doc |
| 12 | SKILL-tw.md 與 CHANGES.md | twin 走 chinese skill；Forge 會用到新指令，CHANGES.md 加一則 |
| 13 | 第 4 章第 8 步 | 重跑 c4 與以 `--c4` 比對放進 doc |

**表 15：待探討各項的建議**

| # | 待探討 | 建議 |
| --- | --- | --- |
| 1 | 程式快照放哪裡 | 不存整份副本：doc 完成時，在 lifecycle record 記下每個程式檔的 hash；下一次 doc 用它找出改了哪些檔，app dir 在 git 裡時再看 git diff；不必改 fixed shape |
| 2 | 每一次的回饋與否決的做法記在哪裡 | `Prompts.md`：每次 update 本來就記一輪，加上試了什麼、哪裡不對、改成什麼；doc 讀上一次 doc 之後的各輪 |
| 3 | unit test 在哪個指令寫 | update：test 是程式，由改程式的指令寫；doc 只寫文件、不改程式，只重跑 test |
| 4 | MUST FOLLOW 第一條 | 改寫成：一輪之內程式先行、由使用者判斷；doc 收尾之後，文件決定程式 |
| 5 | 第一次 doc 之前沒有快照 | 改成新做法後的第一次 update，在改程式之前先記下每個程式檔的 hash，當作起點 |
| 6 | 試用時存下的資料 | 接受，照表 12 第 2 項 |

## 4. 要做的

1. ✅ 整理現行 update（先改文件）與提案（先改 code）的差別：每一步讀什麼、寫什麼、誰是準。
   包含 imp-app 的 MUST FOLLOW 第一條與 lifecycle 的理由在提案下還成不成立。
   結果見第 3 章的「兩種順序的差別」。
2. ✅ 列出「最後檢查 code 與文件一致」的候選做法並比較，結果見第 3 章的「一致性檢查的候選」；至少包含：
   - AI 在 update 最後自己比對。
   - 用 check-rsdc 檢查。
   - 用 gen-rsdc-app 從 code 重新產生 RSDC，再與現有的 RSDC 比較。
   - 用 c4 從 code 重畫 workspace.dsl，再比較。
   - 用工具把 code 裡有標記的註解彙整進 RSDC，再比對兩者，見第 3 章的「用註解保存決定」。
3. ✅ 檢查提案對各份文件的影響，結果見第 3 章的「對各份文件的影響」：design pair、wireframe pair、C4 model 與 workspace.dsl、Prompts.md、verification obligations。
   特別是文件裡「code 看不出來」的內容，例如接受的代價、放棄的做法、記下的缺陷：先改 code 時，這些內容何時寫、由誰寫。
   候選做法之一是寫成有標記的註解；它能與不能保存的內容見表 3，要決定標記的格式，以及表 3 中不能保存的內容寫在哪裡。
4. ✅ 用 InvFinSight 的副本（見表 5），先在副本裡重跑 c4，再以同一個小需求（使用者從「對各份文件的影響」一節的 3 個候選選一個）各跑一次兩種順序，記錄時間、改動的檔、文件與 code 是否一致、文件留下的決定。
   先改 code 的那次，用有標記的註解保存決定。
   結果見第 3 章的「沙盒試驗的結果」；基準的 C4 model 沒有在副本重跑，用的是 c4 run 261118.1 的，見「沙盒試驗的準備」。
5. ⊘ 省略，使用者決定不做（見表 13）：由使用者操作的真人試驗：用使用者之後給的需求，在 InvFinSight 的副本照「先改程式、試用到符合，最後用 doc 寫文件」一節的流程跑一次；doc 指令還沒有，最後一步照那一節的流程手動做。
   記錄反覆了幾次、每一次的回饋、省下幾次文件重寫、否決的做法有沒有都進了文件，並決定那一節待探討的各項。
6. ✅ 寫結論：建議採用哪一種做法，理由，以及要改 imp-app 的哪些地方，包括 doc 指令。
   結果見第 2 章與第 3 章的「省略真人試驗與結論」。
7. ✅ 使用者決定改 imp-app 之後，開 sub task 做修改；要改的地方見表 14，動手前和使用者確認表 15 的建議。
   使用者決定改，sub task 是 [[Task 136.1]]，表 15 的建議都照用。
8. ✅ 不論採用哪一種順序，update 都要用上 C4 model（來自 [[Task 132.4]]）：
   - ✅ 改完 RSDC 與 code 之後，再跑 `/c4 {app}` 並重新嵌圖，最後以 check-rsdc 加 `--c4` 比對，差異應該是 0。
     由 [[Task 136.1]] 的 doc 做；實際跑一次比對差異是 0，見第 5 章的驗證。
   - ✅ 加一個可選的 step：大的架構調整先在這次 run 的 Working Dir 畫 dsl 草稿，不覆蓋 `docs/c4/workspace.dsl`，也不進比對。
     原本等 [[Task 153]] commit；它已完成（cd5f85d）。
     已做：5dfec0c 加入；check-skill run 261120.21 與 261120.22 找到的項目都已套用，使用者決定不再跑下一輪；見「日誌」的 2026-11-20。
   - ✅ 在新做法下，重跑 c4 與以 `--c4` 比對由 doc 做。
   - ✅ imp-home 的 update 也一樣：改完 target 的文件與程式之後，對 target 跑 `/c4 {target}`、重新嵌圖、以 `--c4` 比對；它的 gen 已把 seed 的 C4 model 複製到 target 的 `docs/c4/`（來自 [[Task 132.5]]）。
     已做：照 gen 的寫法，只在程式結構改變時跑，以 `check_rsdc.py --c4 --work-dir` 比對到沒有 `[FAIL]`；見「日誌」的 2026-11-19。
     check-skill 迴圈跑滿 20 輪（到 run 261120.20），最後的 6.1 也已套用（66befb3）；見「日誌」的 2026-11-19 與 2026-11-20。
   - ✅ 待使用者決定：迴圈留下的 4 個問題，checker 只記成 defect，沒有列成 entry；使用者決定都照建議修，見「日誌」的 2026-11-20：
     - Step 3 前後矛盾：`modelLags` 是 `true` 時要重畫 model，另一行卻說只改文字、按鈕或值時 model 保持原樣。
     - MUST FOLLOW 說 setup、gen、update 跑完不留下任何東西在跑，但 c4 skill 重畫時會留下 Structurizr local。
     - Step 0 對被佔用的 port 說「沿用或停掉」，Step 4 說「先停掉」。
     - twin 的錯字：「要嘆」應為「要嘛」，「干淨」應為「乾淨」。
   - 驗證時記下的 7 個不清楚之處移到 [[Task 159]]，本 task 不再追。

## 5. 驗證

- 第 2 章有表格比較兩種順序與一致性檢查的候選做法。
- 沙盒試驗的結果記在第 3 章，原 app 沒有改動。
  結果：通過，見「沙盒試驗的準備」與「沙盒試驗的結果」兩節。
- 真人試驗的結果記在第 3 章，原 app 沒有改動。
  結果：不適用，使用者決定省略真人試驗。
- 改過的 update 跑一次，check-rsdc 以 `--c4` 比對差異是 0（來自 [[Task 132.4]]）。
  結果：通過，imp-app run 261120.1 的 doc 之後 `--c4` 是 PASS 48、0 FAIL、0 WARN；見「日誌」的 2026-11-20。
- `check_tasks.py` 通過。

## 6. 與其他 task 的關係

- [[Task 132]]：RSDC 改用 C4 圖與讀寫表；[[Task 132.4]] 讓 imp-app 呼叫 c4，會改到 update 相關的 step，兩者要互相對齊。
- [[Task 132.8]]：check-rsdc 以檔案路徑比對 RSDC 與 workspace.dsl，可能是一致性檢查的一部分。
- [[Task 119]]：建立 check-rsdc，它檢查一份現成的 RSDC。

## 7. 知識

—

## 8. 日誌

### 2026-11-20

- 標完成：使用者看過第 5 章的驗證結果後決定標完成；問了 8 個問題：Status 寫短結果並指向 [[Task 159]]、日誌維持舊格式、第 2 章補第 8 項的 3 條結果、第 8 項標 ✅ 並註明 7 個不清楚之處移到 [[Task 159]]；[[Task 159]] 只開 task，一個 task、Goal 分 imp-app、gen-rsdc-app、playwright-cli 三項，playwright-cli 不改 external 而改呼叫端。
- 第 5 章的驗證：問了 7 個問題，決定在 scratchpad 新做一個單位換算器 UnitConv、update 給會改結構的需求、由一個只讀 SKILL.md 的 subagent 跑、通過標準是 `--c4` 沒有 `[FAIL]` 且草稿沒進比對、run data 留著、標完成前先給使用者看。
  imp-app run 261120.1 依序跑 vibe、reverse、update、doc，閘門都放行；update 加溫度並把換算規則拆成 `scripts/conversions.py`，落點改了 C4 結構，寫出 `dsl-draft-1/workspace.dsl`，`step_3.yaml` 的 `dslDraft` 指向它，`docs/c4/workspace.dsl` update 前後的 sha256 相同。
  doc 之後 `check_rsdc.py --c4` 是 PASS 48、0 FAIL、0 WARN，我另跑一次結果相同；把 doc 之前的 RSDC 拿去比重畫的 model 是 2 個 FAIL，表示 `--c4` 抓得到文件落後；重畫的 `workspace.dsl` 與草稿的 hash 不同；unit test 31 個全過；它啟動的伺服器與 Structurizr local 都已停掉，git 沒有多出改動。
  它記下的不清楚之處：MD report 的 Prompt header 要不要換、doc 改 wireframe 時能不能啟動 app、wireframe twin 由誰寫、`doc-{K}/` 裡除了 `c4-export/` 還有 checker 的輸出、update 在副本上跑的測試不在資料檔清單；imp-app 以外：gen-rsdc-app 的 `depends_on.py record` 範例在 app dir 不在 vault 或 git 時要加 `--root`，`playwright-cli fill` 遇到負數要加 `--`。
- 第 8 項，imp-home 迴圈留下的 4 個問題，都照建議修；問了 6 個問題：1 Step 3「只改文字、按鈕或值」加上 `modelLags` 是 `false` 的條件，model 落後時這種 update 也重畫，這會改變行為；2 MUST FOLLOW 的理由改成沒有留下 hub 的伺服器在執行；3 Step 0 對被佔用的 port 只存下它已被佔用，由 test 與 run 先停掉；4 twin 的「要嘆」改「要嘛」、「干淨」改「乾淨」，imp-home 其他中文檔沒有同樣的錯字；CHANGES.md 併進 imp-home 那則；不再跑 check-skill；第 4 章的待決子項標 ✅，Status 拿掉它。
  中文版走 chinese run 261120.39，parity 0 failure，md-style 通過，depends_on 10 項 UNCHANGED；`--verify` 有 1 個 FAIL，是「The judged half」只在 twin 修了錯字，英文沒有對應的改動，是預期的。
- 第 8 項，imp-app 套用 run 261120.22 的 3 項，都照建議，都不改變行為；問了 6 個問題：4.1 glossary 的 **components** 改成 c4 skill 畫進 `docs/c4/` 的那些，不再指名 gen-rsdc-app；4.2 Step 3 改成沒有 C4 model 的 app dir 從它的 **components** 開始擬草稿；6.1 Dataflow 改成 `S3 <--> DRAFT`；CHANGES.md 不記；不再跑下一輪 check-skill；第 4 章的 dsl 草稿子項標 ✅，Status 拿掉它。
  中文版走 chinese run 261120.37 與 261120.38，parity 0 failure，`--verify` 與 md-style 通過，depends_on 12 項 UNCHANGED。
- 第 8 項，imp-app 的 check-skill run 261120.22：2 個 issue、1 個 recommendation，都是新的；run 261120.21 的 2.1 與 4.1 都不再出現。
  4.1 glossary 說 **components** 是 gen-rsdc-app 讓 c4 skill 畫出的那些，但 Step 3 會新增 component、Step 7 也重畫，第一次 doc 之後新增的就不算；4.2 Step 3 那句「從 design pair 指名的 components 開始」成了 45ecacb 加的 glossary 定義的第二份；6.1 `S3 --> DRAFT` 只有一個箭頭，草稿自己編號後 Step 3 先讀已有的草稿，應該是 `S3 <--> DRAFT`，來自 45ecacb。
  check 1、2、3、5 通過；Skills Dashboard 的 imp-app 從 ❌ 2 · 0 變成 ❌ 2 · 1。
- 第 8 項，imp-app 套用 run 261120.21 的 2 項與 2 個 checker defect，都照建議；問了 6 個問題：2.1 `step_0.yaml` 只多存 `{python}`；4.1 glossary 的 **component** 加一句，沒有 C4 model 的 app dir 的 components 是 design pair 指名的那些；草稿的 `{K}` 改成自己編號，比已有的最大多 1，推翻先前「跟拋棄式副本相同」的選擇；README pair 的 When the Skill Is Changed 對 c4 skill 補上 Step 3；CHANGES.md 併進 dsl 草稿那則；再跑一輪 check-skill。
  中文版走 chinese run 261120.35 與 261120.36，parity 0 failure，`--verify` 與 md-style 通過，depends_on 12 項 UNCHANGED。
- 第 8 項，imp-app 的 check-skill run 261120.21：2 個 issue，都是新的：2.1 `step_0.yaml` 沒存 `{python}`，接續的 `run step N` 執行 script 時沒有值，與 imp-home 的 6.1 同一種缺口，不是 5dfec0c 帶進來的；4.1 沒有 C4 model 時，Step 3 用 **components** 指 design pair 指名的部件，但 glossary 把 component 綁在 C4 model 上，來自 5dfec0c。
  check 1、3、5、6 通過；Skills Dashboard 的 imp-app 從 ✅ 0 · 0 變成 ❌ 2 · 0。
  checker defect 裡有一項是真的漏洞：`dsl-draft-{K}` 借用拋棄式副本的 `{K}`，但草稿先寫，一輪寫了草稿、還沒做副本就停下時，下一次 update 會拿到同一個 `{K}` 覆寫草稿，與「沒有一份會被寫兩次」相衝突；README 的 When the Skill Is Changed 對 c4 skill 也只寫 Step 7。
- 第 8 項，imp-app 的 dsl 草稿 step：問了 8 個問題，都選建議的做法：落點會改 C4 結構時才擬、每次 update 一份 `dsl-draft-{K}/workspace.dsl` 且 `{K}` 跟拋棄式副本相同、從現在的 `docs/c4/workspace.dsl` 複製再改、不停下來等使用者而寫進 MD report、只記在 `step_3.yaml` 的 `dslDraft`、只寫文字不畫圖、README 的 Dataflow 與 Files Each Step Uses 都改、改完跑檢查加一輪 check-skill。
  SKILL pair 的 Step 3 在定位落點後加一段；glossary 的 Working Dir、MUST FOLLOW 的資料檔清單、`step_3.yaml` 與 Update 摘要跟著改；README pair 加 `DRAFT` 節點、`C4 --> S3` 與 `S3 --> DRAFT` 兩個藍色箭頭並重編 linkStyle，Files Each Step Uses 的 Step 3 多兩行。
  中文版走 chinese run 261120.33 與 261120.34，parity 0 failure，`--verify` 與 md-style 通過，depends_on 12 項 UNCHANGED；CHANGES.md 記一則。
- 第 4 章第 8 項補上狀態圖示：問了 5 個問題，第 8 項標 🔄；子項中 `/c4` 與 `--c4` 比對、新做法由 doc 做、imp-home 的 update 跑 c4 標 ✅，前兩項由 [[Task 136.1]] 做；dsl 草稿 step 與待決定的 4 個問題標 ⬜。
- 第 8 項：問了 6 個問題，更新 Status 與第 4 章：Status 寫出 imp-home 已完成、剩 imp-app 的 dsl 草稿 step、迴圈留下的 4 個問題與驗證；第 8 項註明 [[Task 153]] 已完成、補上迴圈的結果、加一個列出 4 個問題的待決子項；日誌加這個標題，把「使用者決定套用 6.1」移到「迴圈到了 20 輪的上限」之後。

### 2026-11-19

- 第 8 項，imp-home 的自動迴圈：使用者要跑 check-skill、自動套用、再跑，直到沒有 entry；問了 6 個問題：decision entry 選 best、最多 20 輪、要改 imp-home 以外的檔或改變它的行為或同一項連續兩輪出現時停下、每輪兩個 commit、會影響 Forge 的才記進 CHANGES.md、結束後回報。
  第 1 輪 check-skill run 261119.24：6 個 issue、7 個 recommendation，都是新的，run 261119.23 的 16 項都不再出現；Skills Dashboard 從 ❌ 8 · 8 變成 ❌ 6 · 7。
  第 1 輪套用 8 項：1.1 結束前顯示路徑的兩條退路；3.1 (a) description 寫出 Windows 以外才重畫，1023 字元；4.1 與 4.5 (a) glossary 拿掉重述規則的 15 行；4.2 例外句也涵蓋 **gen**；4.3 Step 0 用 **lifecycle record**；4.4 Mounts table 用 **Owner skill**；6.1 (a) `step_0.yaml` 存 **review focus**、Step 4 讀回；中文版走 chinese run 261119.106，parity 0 failure，`--verify` 與 md-style 通過，CHANGES.md 不記。
  停下來問使用者的 5 項會改變 imp-home 的行為：1.2 Step 0 新增停下的檢查、1.3 (b) `run step N` 新增停下的條件、5.1 c4 在 macOS 或 Linux 上停下時的處理、5.2 (a) lifecycle record 加 `modelLags`、6.2 (a) setup tool 加 `--mount`。
  使用者在 review page 對這 5 項都選了 best；問了 6 個問題：5.1 與 5.2 合成一句、6.2 在 scratchpad 的暫存 target 驗證、沒有 `modelLags` 就算 `false`、CHANGES.md 併進 imp-home 那一則、README 的 Files Each Step Uses 與 Dataflow 都對過、commit 後繼續迴圈。
  套用：Step 0 先確認 setup tool、`test_hub.js` 與 seed 檔都在，並讀 `modelLags`；`run step N` 的 target 或 command 和上一次執行不同就停下；c4 skill 需要 `structurizr`，它停下時和 Windows 一樣處理並把 `modelLags` 設為 `true`，Step 3 看到 `true` 也重畫，checker 沒有 `[FAIL]` 後改回 `false`，`[WARN]` 略過不算通過；`setup_target.py` 加可重複的 `--mount`，seed entry 已掛載的不再加，在暫存 target 試過：seed 的三個跳過、InvCov 加在後面、不在 registry 的名字被拒絕且不寫任何檔。
  README pair：Dataflow 加黑色的 `SEEDDOC --> S0` 與 `SEEDMOD --> S0`，舊箭頭顏色不變；Files Each Step Uses 寫出 `--mount`、app registry 與 `modelLags`。
  中文版走 chinese run 261119.107 與 261119.108，parity 0 failure，`--verify` 與 md-style 通過，depends_on UNCHANGED。
  第 2 輪 check-skill run 261119.25：4 個 issue、7 個 recommendation，都是新的，run 261119.24 的 13 項都不再出現；Skills Dashboard 從 ❌ 6 · 7 變成 ❌ 4 · 7；其中 6.1 指出上一輪加的 `SEEDDOC --> S0` 與 `SEEDMOD --> S0` 不該畫，因為 Step 0 只確認 skill 自己的檔在不在。
  第 2 輪套用 9 項：1.1 (a) 與 6.3 (a) `step_0.yaml` 存 `modelLags` 與 setup 時的 **seed entry**，Step 3 從它讀回；3.1 (a) description 寫出 model 落後時的 `update` 也重畫，1020 字元；4.1 Step 0 刪掉重述 **registry name** 的一行；4.2 檔案清單用 **setup tool**；4.3 英文檔按鈕的目的地改稱 destination；4.4 Departures table 用 seed documents；6.1 刪掉上一輪加的 `SEEDDOC --> S0` 與 `SEEDMOD --> S0`；6.2 `CK0 --> S4` 改成藍色，其餘箭頭顏色不變；中文版走 chinese run 261119.111 與 261119.112，parity 0 failure，`--verify` 與 md-style 通過，depends_on UNCHANGED，CHANGES.md 不記。
  停下來問使用者的 2 項會改變 imp-home 的行為：4.5 (a) 閘門在沒有 **lifecycle record** 時拒絕 update、test 與 run；5.1 `gen` 在沒有設 `true` 時把 `modelLags` 寫成 `false`。
  使用者對這 2 項都選了 best；問了 6 個問題：照 (a)、停下時也說 setup 會重寫 app config、`start.cmd` 與 `README.txt`；5.1 只改 gen；CHANGES.md 只 stage 自己的一句；README 只改 Step 2 那一行；commit 後繼續迴圈。
  套用：Step 0 的閘門在沒有 **lifecycle record** 時拒絕 update、test 與 run，glossary 的 **setup** 刪掉重述的那一行；Step 2 在要跑 **c4 skill** 時才看平台，沒有把 `modelLags` 設為 `true` 就寫成 `false`；中文版順手改正「闘門」；chinese run 261120.3 與 261120.4，parity 0 failure，`--verify` 與 md-style 通過，depends_on UNCHANGED；CHANGES.md 的 imp-home 那一則加一句。
  第 3 輪 check-skill run 261120.2：1 個 issue、4 個 recommendation，都是新的，run 261119.25 的 11 項都不再出現；check 1、2、3 與 5 都是 ✅；Skills Dashboard 從 ❌ 4 · 7 變成 ❌ 1 · 4；4.1 是第 2 輪套用 5.1 時寫錯的「上一項」。
  第 3 輪套用 5 項，都不改變行為：4.1 Step 2 的 Windows 那一項改說「程式結構的偏離要執行 **c4 skill** 時」；4.2 中文版按鈕的去處都改稱「目的地」；4.3 中文版 Step 0 說「名稱」；4.4 閘門句說 **target**；6.1 Dataflow 的 MD4 寫出 run 的 Serve 一節；chinese run 261120.5 與 261120.6，parity 0 failure，md-style 通過，depends_on UNCHANGED；SKILL pair 的 `--verify` 報 1 個 failure，是 4.2 只改中文版、英文沒改的兩節（MUST FOLLOW 與 The judged half）有差異，逐行對過只有 entry 要改的三行；CHANGES.md 不記。
  第 4 輪 check-skill run 261120.3：1 個 issue、6 個 recommendation，都是新的，run 261120.2 的 5 項都不再出現；Skills Dashboard 從 ❌ 1 · 4 變成 ❌ 1 · 6；5.1 是第 2 輪 5.1 只修了 Step 2、沒修 Step 3 的另一半。
  第 4 輪套用 6 項，都不改變行為：3.1 description 寫出 test 與 run 讓 hub 繼續跑，1017 字元；4.1 Step 0 與 Step 1 用 **owner skill**；4.2 與 4.3 中文版的 change request 與 record 留英文；6.1 圖例說 Step 3 不碰 target frame；6.2 (a) Step 3 與 Step 4 畫成雙邊框，刪掉 `MOUNTAPP --> S4`，其餘箭頭顏色不變；chinese run 261120.7 與 261120.8，parity 0 failure，md-style 通過，depends_on UNCHANGED；SKILL pair 的 `--verify` 報 1 個 failure，是 4.2 只改中文版的 Step 3；CHANGES.md 不記。
  停下來問使用者的 1 項會改變 imp-home 的行為：5.1 Step 3 在 Windows 上只在要跑 **c4 skill** 時才把 `modelLags` 設為 `true`。
  使用者選 5.1：Step 3 的 Windows 那一項改說「程式結構的改動、或為 `true` 的 `modelLags` 要執行 **c4 skill** 時」，冒號之後不變；Windows 上只改文字、按鈕或值的 update 不再把 `modelLags` 設為 `true`；chinese run 261120.9，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；README 與 CHANGES.md 不改。
  第 5 輪 check-skill run 261120.4：3 個 issue、6 個 recommendation；261120.3 的 7 項只有 4.1 的一半再出現（4.2：MUST FOLLOW 仍把 **owner skill** 叫成「它自己的 skill」），其餘都是新的；Skills Dashboard 從 ❌ 1 · 6 變成 ❌ 3 · 6；check 2、3、5 通過。
  第 5 輪套用 6 項，都不改變行為：1.1 MUST FOLLOW 加一行 Obey **target documents**（gen 時是 **seed documents**）；4.3 Step 2 的「副本」改說 **target model**；4.4 中文版 Step 1 的「框架」改為 frame；4.5 中文版的「前綴」改為 prefix；4.6 中文版 Step 3 的 `target-copy\` 改稱「副本」；6.1 Dataflow 加 `MOUNTAPP --> S1`（藍色，第 15 支，之後各加 1），Files Each Step Uses 的 Step 1 加一行 app.js 檢查；chinese run 261120.10 與 261120.11，parity 0 failure，md-style 通過，depends_on UNCHANGED；SKILL pair 的 `--verify` 報 1 個 failure，是 4.4、4.5、4.6 只改中文版的四節；CHANGES.md 不記。
  停下來問使用者的 3 項：4.1 Step 3 與 Step 4 改成照 target documents 自己的規則，之後的 update 會跟著文件走；4.2 MUST FOLLOW 仍把 **owner skill** 叫成「它自己的 skill」，是 261120.3 的 4.1 連續兩輪出現；4.7 刪掉或縮小 MUST FOLLOW 重述 Home-RSDC.md 的九項，會改變行為。
  使用者選 4.1、4.2 與 4.7 (a)：Step 3 照 target documents 自己說的範圍分 change request、照兩份文件自己的規則不互相提到，Step 4 照 wireframe 自己標為必要的列；MUST FOLLOW 刪掉重述 Home-RSDC.md 的九項，留下 mount 由 registry 條目指名，「讓 app 可掛載是 **owner skill** 的工作」併進「不啟動也不修好別的東西」那一項；chinese run 261120.13，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；README 與 CHANGES.md 不改。
  第 6 輪 check-skill run 261120.5：3 個 issue、2 個 recommendation；4.1 是 261120.4 的 4.1 套用不完整：d93f771 只換了「兩份設計文件不互相提到」那一項的標題行，留下一行空行與兩行理由；其餘 4 項都是新的；Skills Dashboard 從 ❌ 3 · 6 變成 ❌ 3 · 2；check 1、2、5 通過。
  第 6 輪套用 3 項，都不改變行為：3.1 description 說 update 先改 target 裡的那份副本，1023 字元；4.1 補完上一輪 4.1，刪掉那一行空行與兩行理由；4.3 (a) 刪掉 glossary 的 **mounted app**，**mount prefix** 改說「**mount** 所指向的 app」；chinese run 261120.14，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；CHANGES.md 不記。
  停下來問使用者的 2 項會改變 imp-home 的行為：4.2 Step 4 把頁面規則（只載入樣式表、按鈕樣式一致、dead link 看不出來）改成照 target documents 檢查；6.1 Step 4 只替 mount 指名 **owner skill**，其他按鈕說沒有記錄。
  使用者選 4.2 (a) 與 6.1 (a)：Step 4 照 **target documents** 核對頁面可以載入什麼、按鈕長什麼樣子、dead link 怎麼呈現；只替 mount 指名 **app config** 記載的 **owner skill**，其他按鈕說沒有記錄擁有者，報告的 Per-button notes 也照這樣寫；chinese run 261120.15，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；README 與 CHANGES.md 不改。
  第 7 輪 check-skill run 261120.7：4 個 issue，0 個 recommendation；4.3 與 6.1 是同一處：Step 4 的 Mounts table 仍說 owner skill 是 registry 記載的，261120.5 的 6.1 的 fix 漏列這一行；其餘 2 項是新的；Skills Dashboard 從 ❌ 3 · 2 變成 ❌ 4 · 0；check 1、2、3、5 通過。
  第 7 輪套用 4 項：4.1 glossary 的 **dead link** 與 **mount prefix** 改說由 **target documents** 推導，不再重述 §2.7；4.2 **app config** 改說是 hub 讀的設定檔，刪掉「唯一的檔案、可整份搬走」；4.3 (a) 與 6.1 同一行，Step 4 的 Mounts table 說 owner skill 是 **app config** 記載的，補完使用者選的 261120.5 6.1 (a)；都不改變行為；chinese run 261120.16，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；CHANGES.md 不記。
  第 8 輪 check-skill run 261120.8：2 個 issue，0 個 recommendation；4.1 是 261120.7 的 4.3 與 6.1 連續兩輪出現：glossary 與 MUST FOLLOW 仍說 **owner skill** 由 registry 記載，那次的 fix 只列了 Mounts table 那一行；6.1 是新的；Skills Dashboard 從 ❌ 4 · 0 變成 ❌ 2 · 0；check 1、2、3、5 通過。
  第 8 輪套用 6.1，不改變行為：Dataflow 加 `FRAME --> S3`（藍色，第 38 支，之後各加 1），圖例說 Step 3 只把 target frame 連同整個 target 複製進 `target-copy/`；chinese run 261120.17，parity 起初報 1 個 failure（中文版把 target-copy/ 放進 code span，英文沒有），隨即改成一致後 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；CHANGES.md 不記。
  停下來問使用者的 1 項連續兩輪出現：4.1 **owner skill** 的 glossary 定義與 MUST FOLLOW 仍說由 registry 記載。
  使用者選 4.1 (a)：glossary 的 **owner skill** 是一個 **mount** 或一筆 **app registry** 條目的 `skill`，MUST FOLLOW 說「指名那個 **owner skill**」；grep 過整個 skill，其餘說 owner skill 來源的行都已一致；使用者也要一併修 README 的 Files Each Step Uses：Step 3 的 /c4 加上 modelLags 為 true 的條件、target-copy/ 是整個 target 的拋棄式副本（含 target frame），Step 4 讀 Home-RSDC.md 與 Wireframe.md；都不改變行為；chinese run 261120.18 與 261120.19，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；CHANGES.md 不記。
  第 9 輪 check-skill run 261120.9：2 個 issue，0 個 recommendation，都是新的；261120.8 的 2 項都不再出現；Skills Dashboard 從 ❌ 2 · 0 變成 ❌ 2 · 0；check 1、2、3、5、6 通過。
  第 9 輪套用 2 項，都不改變行為：4.1 刪掉 glossary 的 **seed documents** 重述兩份設計文件範圍的一行；4.2 刪掉 glossary 的 **test** 與 **run** 重述 Step 4 分別的兩行；chinese run 261120.20，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；CHANGES.md 不記。
  第 10 輪 check-skill run 261120.10：2 個 issue，都是 261120.9 的連續兩輪出現：4.1 glossary 的 **test** 仍寫「兩半都做」，4.2 MUST FOLLOW 的 Obey 行仍說 target documents 管「hub 做什麼、頁面承載什麼」，那次的 fix 都漏列這一行；Skills Dashboard 仍是 ❌ 2 · 0；check 1、2、3、5、6 通過；停下來問使用者。
  使用者選 4.1 (a) 與 4.2 (a)，也要改中文版的「兩者」：glossary 的 **test** 是「提供 target、檢查它、接著像讀者那樣讀它的 command」；MUST FOLLOW 的 Obey 行說 hub 與它的頁面的一切遵守 **target documents**；中文版 **seed documents** 的「兩者」改成「它們」；grep 過整個 skill，Step 2 說 §2.8 內容的那一行不是重述分法，不改；都不改變行為；chinese run 261120.21，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；CHANGES.md 不記。
  第 11 輪 check-skill run 261120.11：3 個 issue、1 個 recommendation，都是新的；261120.10 的 2 項都不再出現，但 4.1 是 261120.10 4.1 (a) 讓 MUST FOLLOW 那一行成了 **test** 定義的第二份；Skills Dashboard 從 ❌ 2 · 0 變成 ❌ 3 · 1；check 1、2、5、6 通過。
  第 11 輪套用 4 項，都不改變行為：3.1 description 說 `test` 提供、檢查並閱讀 hub，「in a target the prompt names」縮成「in a named target」，仍是 1023 字元；4.1 刪掉 MUST FOLLOW 重述 **test** 與 **run** 定義的一行；4.2 (a) glossary 的 **lifecycle record** 說 `history` 列出每一個記下自己的 command，MUST FOLLOW 的標題改成「每一個改動了 target 的 command」；4.3 (a) glossary 的 **setup**、**gen**、**update** 只說作用在什麼、產出什麼，**gen** 補上 **target model**；chinese run 261120.22，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；CHANGES.md 不記。
  第 12 輪 check-skill run 261120.12：1 個 issue，是新的；261120.11 的 4 項都不再出現；Skills Dashboard 從 ❌ 3 · 1 變成 ❌ 1 · 0；check 1、2、3、5、6 通過。
  第 12 輪套用 4.1 (a)，不改變行為：glossary 的 **lifecycle** 只說它是改動 target 的 command 的順序 `setup` → `gen` → `update`，單向與閘門的規則只留在 MUST FOLLOW 與 Step 0；Step 0 的停下改成「列出這五個」；chinese run 261120.23，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；CHANGES.md 不記。
  第 13 輪 check-skill run 261120.13：1 個 issue，是新的；261120.12 的 4.1 不再出現，但它的 fix 漏了 README 的 When the Skill Is Changed 那一行，它要每個 command「依 lifecycle 的順序」各跑一次，而 test 與 run 已不在 lifecycle 裡；Skills Dashboard 仍是 ❌ 1 · 0；check 1、2、3、5、6 通過。
  第 13 輪套用 4.1 (a)，並補上上一輪漏改的 README，都不改變行為：glossary 的 **gen** 刪掉「它要跑幾次就跑幾次」一行，**update** 去掉同一句，次數與關閉的規則只留在 MUST FOLLOW 與閘門；README 的 When the Skill Is Changed 改成每個 command 一次，setup、gen 與 update 依 lifecycle 的順序，接著 test 與 run；chinese run 261120.24 與 261120.25，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；CHANGES.md 不記。
  第 14 輪 check-skill run 261120.14：2 個 issue，都是新的；261120.13 的 4.1 不再出現；4.2 的兩份 **mount prefix** 定義是 261120.7 的 4.1 的 fix 造出來的；Skills Dashboard 從 ❌ 1 · 0 變成 ❌ 2 · 0；check 1、2、3、5、6 通過。
  第 14 輪套用 2 項，都不改變行為：4.1 刪掉 glossary 的 **command** 重述 step 路由的一行；4.2 **mount** 只說 `href` 是 hub 自己 origin 上的路徑，**mount prefix** 的定義只留它自己的條目；chinese run 261120.26，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；CHANGES.md 不記。
  第 15 輪 check-skill run 261120.15：3 個 issue，都是新的，都是 step 在 term 後面重述它的 glossary 定義：Step 0 的 **seed entry**、Step 1 的 **target frame**、Step 0 解析清單的四個 term；261120.14 的 2 項不再出現；Skills Dashboard 從 ❌ 2 · 0 變成 ❌ 3 · 0；check 1、2、3、5、6 通過。
  第 15 輪套用 3 項，都不改變行為：4.1 Step 0 說「解析 **hub name** 的 **seed entry**」；4.2 Step 1 只說它寫出的 **lifecycle record** 帶著 **phase** `setup`；4.3 (a) Step 0 的解析清單只留 glossary 沒有的規則，位置與定義只在 glossary；chinese run 261120.27，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；CHANGES.md 不記。
  第 16 輪 check-skill run 261120.16：2 個 issue，都是新的；4.2 是 261120.15 4.3 留著不改的兩行；Skills Dashboard 從 ❌ 3 · 0 變成 ❌ 2 · 0；check 1、2、3、5、6 通過。
  第 16 輪套用 2 項，都不改變行為：4.1 MUST FOLLOW 說 setup tool 從 **seed entry** 寫出 **target frame**；4.2 (b) MUST FOLLOW 刪掉「第三行上單獨的 `run` 是 command」的子句，Step 0 刪掉重述它的一行；chinese run 261120.28，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；CHANGES.md 不記。
  第 17 輪 check-skill run 261120.17：4 個 issue，都是新的，仍是 step 或 MUST FOLLOW 重述 glossary 的定義；4.4 落在 261120.16 4.1 改過的同一行，是那個 fix 只寫了一半；Skills Dashboard 從 ❌ 2 · 0 變成 ❌ 4 · 0；check 1、2、3、5、6 通過。
  第 17 輪套用 4 項，都不改變行為：4.1 Step 3 說 `mounts:` change request 套用到 **link list**；4.2 Step 0 說不是 **registry name** 的名稱是一次停下；4.3 Step 0 解析清單只說「選填的 **`run step N`**」；4.4 (c) MUST FOLLOW 說 setup tool 重新寫出 **target frame**，不寫來源；chinese run 261120.29，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；CHANGES.md 不記。
  第 18 輪 check-skill run 261120.18：2 個 issue、1 個 recommendation，都是新的；4.3 是 261120.17 4.2 改成 **registry name** 後才看出的：glossary 說 **mount source** 就是 registry name，但三處處理不在 registry 裡的 mount source；Skills Dashboard 從 ❌ 4 · 0 變成 ❌ 2 · 1；check 1、2、3、5、6 通過。
  第 18 輪套用 3 項，都不改變行為：4.1 Step 0 解析清單只說 **mount sources** 選填、以逗號分隔；4.2 Step 0 改用 **configs of other skills**；4.3 (a) glossary 的 **mount source** 改成「`mounts:` 那一行上的一個名稱」，「必須是 registry name」只留在 MUST FOLLOW 與 Step 0；chinese run 261120.30，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；CHANGES.md 不記。
  第 19 輪 check-skill run 261120.19：3 個 issue，都是新的：4.1 glossary 的 **link entry** 重述 §2.8 的順序規則；6.1 Step 1 與 6.2 Step 4 用到卻沒從 `step_0.yaml` 讀回的項目；Skills Dashboard 從 ❌ 2 · 1 變成 ❌ 3 · 0；check 1、2、3、5 通過。
  第 19 輪套用 3 項，都不改變行為：4.1 glossary 的 **link entry** 說頁面把它放在哪裡由 **target documents** 說；6.1 Step 1 從 `step_0.yaml` 讀回每一個 **mount source**；6.2 Step 4 讀回 **command**、**phase**、port 與它是否被佔用、Node 版本；chinese run 261120.31，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED；CHANGES.md 不記。
  第 20 輪 check-skill run 261120.20：1 個 issue，是新的：6.1 `step_0.yaml` 沒存 `{python}`、`vaultName` 與 `skillGroups.common`，接續的 `run step 1` 或 `run step 3` 找不到這些 placeholder 的值；修法讓 `step_0.yaml` 多存三個值，會改變 imp-home 的行為；Skills Dashboard 從 ❌ 3 · 0 變成 ❌ 1 · 0；check 1、2、3、4、5 通過。
  迴圈到了 20 輪的上限，停在 6.1，等使用者決定。
  使用者決定套用 6.1：`step_0.yaml` 多存解析出來的 `{python}`、`vaultName` 與 `skillGroups.common`，這會改變行為，但只多存資料；README 與 CHANGES.md 都不改，不跑第 21 輪，迴圈留下的 4 個問題（Step 3 前後矛盾、MUST FOLLOW 的「不留下任何東西在跑」、port 做法不一致、twin 錯字）這次不動；chinese run 261120.32，parity 0 failure，md-style 通過，`--verify` 0 failure，depends_on UNCHANGED。
- 第 8 項，imp-home 的 check-skill run 261119.23：8 個 issue、8 個 recommendation，使用者在 review page 選了 16 項；5.5 選 (c)。
  問了 6 個問題，決定 MUST FOLLOW 補一句 target model 的例外、改掉 twin 漏翻的「Example:」、4.3、5.1 與 5.3 依序疊在 checker 那幾行、CHANGES.md 併進 imp-home 那一則、一個 commit。
  SKILL pair 套用 16 項：description 1020 字元；Windows 上 `gen` 與 `update` 不重畫 target model；`run step N` 照 template 接續；glossary 拿掉重述 MUST FOLLOW 與 step 的規則；指令裡的 `{Working Dir}` 改成 `checkpoints/imp-home/{yymmdd}.{N}`。
  config.yaml 的六個 `appDir` 改用 `/`，`setup_target.py` 也換 `\`；`test_hub.js` 的相對 hub 目錄從 workspace 根目錄讀，從 /tmp 跑通過 26 項；README pair 改 Step 3 的粗體句。
  中文版走 chinese run 261119.104 與 261119.105，parity 0 failure，`--verify` 與 md-style 通過，depends_on 10 項 UNCHANGED；CHANGES.md 的 imp-home 那一則加兩句。
- 第 8 項，imp-home：問了 7 個問題，決定 dsl 草稿放進 imp-app 的 update 決定落點時、imp-home 照 gen 的寫法只在結構改變時跑 c4、imp-home 不改成 doc 的做法、imp-app 等 [[Task 153]] commit 之後再改、驗證留到之後。
  imp-home 的 Step 3 改完程式後，結構改變時跑 c4 skill、重新嵌圖、以 `check_rsdc.py --c4 --work-dir` 比對；CONFIGURATION 加上 **RSDC Checker**，description 與 MUST FOLLOW 的 Structurizr local 例外也涵蓋 update；README 的 Dataflow 加 `S3 <--> TMODEL`，header quote 記錄 `check_rsdc.py`；中文版走 chinese run 261119.100 與 261119.101；CHANGES.md 記一則。
- [[Task 136.1]] 完成：imp-app 有了 doc 指令，update 只改程式；Status 改成剩下的事：第 8 項的 dsl 草稿 step 與 imp-home 的 update 跑 c4，以及 `--c4` 比對的驗證。

### 2026-11-18

- [[Task 132.5]]：第 8 步加上 imp-home 的 update 也要重跑 c4 與以 `--c4` 比對。
- 建立 sub task：[[Task 136.1]]，照結論改 imp-app；試驗結果加註 c4 run 被重用。
- 使用者決定省略第 5 步的真人試驗；第 6 步的結論寫進第 2 章，要改 imp-app 的地方與待探討各項的建議寫進第 3 章新的一節（表 13–15）；問了 8 個問題，決定見表 13。
- 使用者提出新做法：先改程式、試用到符合，最後再改文件；改文件用新的 doc 指令，不用 reverse；問了 8 個問題，決定見表 12；第 3 章加一節（表 11、表 12），第 4 章加第 5 步真人試驗，原第 5–7 步改為第 6–8 步，第 2 章的初步傾向改為新做法。
- 第 4 步：沙盒試驗完成，兩個 subagent 在 InvFinSight 的副本各跑一次，需求改為 EV 加計特別股股本；結果寫進第 3 章兩節（表 9、表 10），第 2 章加上試驗的發現。
- 開始：第 1–3 步的紙上分析寫進第 3 章三節（表 6–8），第 2 章寫初步傾向；試驗用 InvFinSight 的副本，提了 3 個小需求；問了 6 個問題，決定見表 5；狀態改成進行中。
- [[Task 132.4]]：update 的兩項移到這裡，寫成不綁順序的第 8 步，驗證加上 check-rsdc 以 `--c4` 比對；Depends on 加 [[Task 132.4]]。

### 2026-11-17

- 加入「用註解保存決定」：記下表 3 的能與不能，放進第 2、3、4 步；問了 5 個問題，決定見表 4。
- 提出：使用者提議 update 先改 code 再改文件；問了 6 個問題，決定見表 2。
