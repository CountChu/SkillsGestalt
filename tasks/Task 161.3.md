# Task 161.3 - RSDC-App-tmp 與 RSDC-Skill-System-tmp 改成 STE

**Status**：
- 完成——兩份 RSDC template 與中文版都由 STE 版取代；ste-custom.md 多 99 個專案核准字，4 份 RSDC 的重記留給 Task 161.5

**Goal**：
- 兩份 template 改成 STE：以 `>` 開頭的說明與共用句子都是 STE，header quote 加上 STE 的標記，`check_ste.py --ste` 是 PASS。
- header note 有一行 `Technical words:`，列出 RSDC 常用的名詞（例如 app、user、page、server、path、script），填好的 RSDC 照抄再加自己的；這一項由 [[Task 161.1]] 移來。
- 兩份中文版跟著改，共用句子與英文逐行對照。
- 記錄兩份 template 的檔重記。

**Raised**：
- 2026-11-21，[[Task 161]] 的評估之後，使用者選了做法 A：全部改成 STE，並在 RSDC-Standard.md 加一條：填好的 RSDC 用 STE 寫。

**Depends on**：
- [[Task 161.1]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 32]] - 人工審核 STE 草稿，通過後由 asd-ste 取代原檔 | 以 asd-ste 產生草稿、審核、取代原檔的做法。 |

## 1. 背景

- [RSDC-App-tmp.md](../skill-groups/common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md) 483 行、[RSDC-Skill-System-tmp.md](../skill-groups/archived/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md) 485 行，`check_ste.py --ste` 都是 FAIL（[[Task 161]] 的表 2 與表 6）。
- 共用句子一改，`check_rsdc.py` 會對現有 RSDC 的中文版報 WARN，直到 161.5 改完。
- 記錄兩份 template 的檔約 36 份（[[Task 161]] 的「收集的資料」）。
- [[Task 161.2]] 已讓兩份 template 與中文版記錄 RSDC Standard 261121 的版本與指紋，`check_rsdc.py --standard` 是 PASS；但 template 本身還不是 STE，也還沒有 STE 的 header quote。

## 2. 結論

- 兩份 template 與中文版都由 asd-ste 的 STE 版取代：RSDC-App-tmp.md 是 run 261121.1，RSDC-Skill-System-tmp.md 是 run 261126.1；`check_ste.py --ste`、`check_parity.py` 與 `check_rsdc.py --standard` 都通過。
- 兩份的 header quote 宣告 `[[ASD-STE100_ISSUE9.pdf]]` 與 `[[ste-custom]]`，header note 有 STE 的說明與 `Technical words:` 行，填好的 RSDC 保留這兩行。
- 審核的決定：serve、require、load、mount、call 當作技術動詞；Technical words 中 6 份 RSDC 檔有 4 份以上用到的字與 12 個動詞，以及逐字決定的 20 個字，共 99 個收進 ste-custom.md；domain、orphan 改寫。
  見表 1。
- `check_rsdc.py` 不把 STE 的 header note 當作要刪的說明，也不要求 RSDC 保留兩個 STE 連結；以新 template 檢查現有的 4 份 RSDC，英文的結果不變，中文版多一個共用句子的 WARN。
- 重記：check-rsdc 的 README 與中文版重記兩份 template；記錄 `check_rsdc.py` 的 5 個 skill 的 README 重記它。
- 留下的：4 份 RSDC 與中文版對兩份 template 報 CHANGED，等 [[Task 161.5]] 改成 STE 之後重記；記錄 ste-custom.md 的檔報 CHANGED，由 [[Task 161.6]] 處理；ste-custom.md 本身原本就有 4 項 FAIL，沒有處理。

**表 1：收進 ste-custom.md 的字**

| 來源 | 字數 | 例子 |
| --- | --- | --- |
| RSDC-App-tmp 的 Technical words，6 份 RSDC 檔有 4 份以上用到 | 67 | app、file、path、table、user |
| 12 個動詞 | 12 | call、load、mount、serve、spawn |
| RSDC-App-tmp 的少見字，逐字決定 | 6 | computer、constraint、promise、retry、separator、table |
| RSDC-Skill-System-tmp 的新字，逐字決定 | 14 | argument、command、exit status、token、workspace |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 共用句子的 placeholder 在 STE 草稿裡怎麼保留。
- ✅ `check_rsdc.py` 從 template 讀哪些固定的文字。
- ✅ `check_rsdc.py` 怎麼處理 template 以 `>` 開頭的行。

### 收集的資料

- asd-ste 把 placeholder 當作 kept span，原樣保留；`check_ste.py` 會檢查它們。
- `check_rsdc.py` 從 template 讀幾個固定的文字，找不到就以 exit 2 停下：`No stage reads what a later stage writes.`、`**A defect by the one-writer rule.**`、`**A defect by the has-a-source rule.**`、三個 exception 的標籤、`> **Optional.**` 與幾個表頭。
  草稿都原樣保留它們。
- `check_rsdc.py` 把 template 中以 `>` 開頭的行都當作填完要刪的說明，只有 header quote 的連結要留下，而且要求填好的 RSDC 保留每一個連結。
  所以 template 改成 STE 之後，填好的 RSDC 留下 STE 的 header note 會被報成「說明沒刪」；現有的 RSDC 也會因為沒有兩個 STE 連結而 FAIL，不是 [[Task 161.2]] 決定的 WARN。
- `check_ste.py` 不以空的 `>` 行分段，一整個 block quote 算一段；草稿把說明區塊拆成好幾個 block quote，每段才不超過 6 句。
- `check_ste.py` 連粗體標題裡的分號也報 FAIL；3.3 的 `**Node serves and spawns; Python decides.**` 改成 `**Node serves and spawns, and Python decides.**`。

### 要問使用者的問題

- ✅ 兩份 template 一起審核，或一份一份審核。
- ✅ STE 的 header note 在填好的 RSDC 裡怎麼處理。
- ✅ placeholder 怎麼處理。
- ✅ 草稿的中文版怎麼辦。
- ✅ 要不要 commit 草稿。

### 使用者的回答

- 做法：[[Task 161]] 選了表 5 的做法 A：全部改成 STE，並在 RSDC-Standard.md 加一條：填好的 RSDC 用 STE 寫。
- 改成 STE 的方法：用 asd-ste skill 產生草稿，使用者在審核頁審核，再取代原檔，和 [[Task 32]] 一樣。
- 中文版：改完英文，同一次以 chinese skill 改中文版。
- 先跑 RSDC-App-tmp，使用者審核、取代之後，再跑 RSDC-Skill-System-tmp。
- STE 的 header note 兩行（STE 的說明與 Technical words）在填好的 RSDC 裡保留；`check_rsdc.py` 不把它們當作要刪的說明，template 的刪除說明跟著改。
- placeholder 照 asd-ste 的規則原樣保留，只改它周圍的句子。
- 草稿的中文版照 chinese skill 寫，取代時一起換。
- 草稿以 `task 161.3:` 前綴 commit。
- 第一次審核退回 2.10：把原文的 serve、require、call 改回來，當作技術動詞列進 Technical words。
- 草稿其他地方把 serve、load、mount、call 當動詞換掉的，都改回技術動詞。
- 中文版照原文中文版的譯法，例如「提供」、「載入」、「掛載」、「呼叫」。
- 改完重建審核頁，只看改過的地方，使用者確認之後再取代。
- 修改以 `task 161.3:` 前綴另外 commit。
- 第二次審核退回 Technical words 加的 5 個動詞：改成收進 ste-custom.md；整行重看，6 份 RSDC 檔中 4 份以上用到的字與 12 個動詞收進 ste-custom.md，其餘的少見字改寫；在必須原樣保留的文字裡的字留在 Technical words；其他 STE 檔的整理另開 [[Task 161.6]]。
- 少見字逐字決定：computer、constraint、promise、retry、separator 收進 ste-custom.md 並恢復原文寫法；domain、orphan 保留改寫；table 收進 ste-custom.md。
- 不再用審核頁，直接跑 Step 7。
- 依賴方只找 SkillsGestalt；InvestForge 的由它自己處理。
- RSDC-Skill-System-tmp 全部沿用 RSDC-App-tmp 的決定；新的技術用字先列在 Technical words，稿子好了逐字決定：14 個都收進 ste-custom.md。
- 審核頁只列和 RSDC-App-tmp 不同的地方；中文版共用的句子照抄新的 RSDC-App-tmp-tw.md；草稿以 `task 161.3:` 前綴 commit；之後使用者要求直接跑 Step 7。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完問題。
- ✅ Step 2 - `check_rsdc.py`：STE 的 header note 兩行不算說明；`[[ASD-STE100_ISSUE9.pdf]]` 與 `[[ste-custom]]` 兩個連結也不算要保留的連結，由 STE 檢查報 WARN。
  以 HEAD 的版本比對 4 份 RSDC 與中文版，輸出不變。
- ✅ Step 3 - asd-ste run 261121.1 的 Step 0 到 6：RSDC-App-tmp-ste.md 的 `check_ste.py` 是 PASS，22 個 WARN 都在要原樣保留的文字；commit 草稿；chinese run 261121.1 寫中文版，`check_parity.py` 是 0 failure；審核頁在 http://127.0.0.1:8790/261121.1/。
- ✅ Step 4 - 使用者審核；照審核結果改草稿，asd-ste 的 Step 7 取代原檔與中文版，重記記錄 template 的檔。
  第一次審核：13 項通過，2.10 一項退回；第二次審核：Technical words 一行退回；第三次由使用者在 session 逐字決定；之後使用者要求直接取代。
  2026-11-26 做完：asd-ste 的 Step 7 以草稿取代 RSDC-App-tmp.md 與中文版；check-rsdc 的 README 重記 RSDC-App-tmp.md，記錄 `check_rsdc.py` 的 README 重記它。
- ✅ Step 5 - RSDC-Skill-System-tmp 照 Step 3 與 Step 4 做，套用 RSDC-App-tmp 的審核決定。
  2026-11-26 做完：asd-ste run 261126.1；14 個新字收進 ste-custom.md，使用者要求直接取代。

## 5. 驗證

- 兩份 template 的 `check_ste.py --ste` 都是 PASS；中文版的 `check_parity.py` 與 `diff_md.py --verify` 都是 0 failure。
- 記錄兩份 template 的檔，`depends_on.py check` 都是 UNCHANGED。

## 6. 知識

—

## 7. 日誌

### 2026-11-21

#### 當天摘要

- 提出
  - [[Task 161]] 選了做法 A，拆成 5 個 sub task，本檔是其中之一。
- RSDC-App-tmp 的草稿
  - `check_rsdc.py` 不把 STE 的 header note 與兩個 STE 連結當作說明或要保留的連結。
  - asd-ste run 261121.1 做到 Step 6：草稿的 `check_ste.py` 是 PASS，chinese run 261121.1 寫好中文版，審核頁做好。
  - 以新草稿當作 template 模擬取代之後的檢查，3 份 app 的 RSDC 輸出不變。

#### 當天成果

- 狀態：進行中——RSDC-App-tmp 的 STE 草稿與中文版已寫好，等使用者在審核頁審核；RSDC-Skill-System-tmp 還沒開始。
- commit：`edfa9a97` 草稿、`cb8b5c2d` 中文版與 `check_rsdc.py`；這些 commit 都只在本機的 repository。

### 2026-11-26

#### 當天摘要

- 第一次審核
  - RSDC-App-tmp：13 項通過，2.10 退回；serve、require、load、mount、call 改回技術動詞。
- 第二次與第三次審核
  - Technical words 退回：79 個字收進 ste-custom.md，少見字改寫。
  - 使用者逐字決定：再收 6 個字，6 句恢復原文寫法。
- 取代原檔
  - RSDC-App-tmp.md 與中文版由 run 261121.1 的 STE 版取代；`draft.py replace` 先拒絕中文版的 header note，改正後取代。
- RSDC-Skill-System-tmp
  - asd-ste run 261126.1：沿用 RSDC-App-tmp 的決定；14 個新字逐字決定，都收進 ste-custom.md。
  - 使用者要求直接取代；RSDC-Skill-System-tmp.md 與中文版由 STE 版取代。

#### 當天成果

- 狀態：完成——兩份 RSDC template 與中文版都由 STE 版取代；ste-custom.md 多 99 個專案核准字，4 份 RSDC 的重記留給 Task 161.5
- 兩份 template 的 `check_ste.py --ste`、`check_parity.py` 與 `check_rsdc.py --standard` 都通過；收進 ste-custom.md 的字見表 1。
- commit：`901708ef`、`013b3286`、`d5d435b7`、`bde62f74`、`54b3bfc8`、`92a6ca58`、`0197394f` 與本日最後的結案 commit；這些 commit 都只在本機的 repository。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；1 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——兩份 RSDC template 與中文版都由 STE 版取代；ste-custom.md 多 99 個專案核准字，4 份 RSDC 的重記留給 Task 161.5
