# Task 161.1 - check_ste.py 認得 RSDC 的 Terminology

**Status**：
- 完成——`check_ste.py` 把 RSDC 在 2.1 與 2.2 定義的粗體 term 當作技術用字；常用名詞改由 [[Task 161.3]] 寫進 template 的 Technical words。

**Goal**：
- `check_ste.py` 把 RSDC 的 2.1 Terminology 與 2.2 Artifact Types 的粗體詞當作技術用字，不報「不在字典」。
  - `--src` 與 `--ste` 兩種模式都認得；開頭的 The 拿掉。
  - 這些詞不算 header note 的 technical word：不報「列出但沒用到」，也不報 rule 1.5。
- asd-ste 的 SKILL.md、ste-rules.md 與 SKILL-tw.md 寫出這個行為，README 列的檢查都通過。

**Raised**：
- 2026-11-21，[[Task 161]] 的評估之後，使用者選了做法 A：全部改成 STE，並在 RSDC-Standard.md 加一條：填好的 RSDC 用 STE 寫。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 32]] - 人工審核 STE 草稿，通過後由 asd-ste 取代原檔 | 以 asd-ste 產生草稿、審核、取代原檔的做法。 |

## 1. 背景

- [[Task 161]] 的表 2 與表 3：6 份檔各有 235 到 586 種字不在 STE 字典，其中 115 種出現在全部 6 份。
- 這 115 種有一般用字（app、user、page、server、table、path、script），也有 STE 不允許的字形或用字（been、being、so、what、why、rather、says）；後者要改寫句子，不能收進 ste-custom。
- [check_ste.py](../skill-groups/common/skills/asd-ste/scripts/check_ste.py) 現在只讀 header quote 的 Technical words 與 ste-custom.md，不讀 RSDC 的 Terminology。

## 2. 結論

- `check_ste.py` 新增 `rsdc_terms()`：檔中有 `## 2.1 Terminology` 與 `## 2.2 Artifact Types` 時，讀這兩節每個 list item 開頭的粗體詞，小寫、拿掉開頭的 the、略過含 placeholder 的詞，當作技術用字；`[INFO]` 一行列出它們，findings 多一個 `rsdc_terms`。
  見日誌的「實作」。
- 結果見表 1：6 份 RSDC 與 template 的「不在字典」少了 3% 到 23%，沒有新的字被報出，FAIL 的項目數不變；其他 20 份 STE 檔，`--ste` 與 `--src` 的輸出和改之前一字不差。
- 文件：SKILL.md 的 Step 1 與 Step 3 各加一句，ste-rules.md 的 House Rule 6 加兩句，SKILL-tw.md 跟著改；SKILL.md 與 SKILL-tw.md 重記 ste-rules.md。
- 常用名詞（app、user、page、server 等約 30 個）不收進 ste-custom，改由 [[Task 161.3]] 寫進 template 的 Technical words，填好的 RSDC 照抄再加自己的。
- CHANGES.md 不加：Forge 不必做什麼，檢查也不會從 PASS 變成 FAIL，只會少報字。
- 留下的限制：term 被當作技術用字之後，它當動詞用時（例如 mount）也不再報 unapproved word；`check_ste.py` 分不出詞性。

**表 1：改之前與之後的「不在字典」次數**

| 檔 | 改之前 | 改之後 | 認得的 term |
| --- | --- | --- | --- |
| RSDC-App-tmp.md | 616 | 597 | 4 |
| RSDC-Skill-System-tmp.md | 510 | 493 | 5 |
| SkillCompiler-RSDC.md | 2,107 | 1,907 | 22 |
| Home-RSDC.md | 2,088 | 1,604 | 21 |
| ReviewPage-RSDC.md | 1,705 | 1,426 | 20 |
| MermaidView-RSDC.md | 3,069 | 2,758 | 26 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ `check_ste.py` 怎麼判斷一份檔是 RSDC，以及怎麼讀出 2.1 與 2.2 的粗體詞。
- ✅ 6 份檔共同出現的一般用字中，哪些符合 ste-custom.md 收字的規則。

### 收集的資料

- `check_ste.py` 只認 header note 的 `Technical words:` 行與 ste-custom.md 的字；句子中間大寫開頭的字已當作名稱略過，技術用字的複數與動詞形也認得。
- 以原型實測：把 2.1 與 2.2 的粗體詞當作技術用字，「不在字典」的次數少 3% 到 22%；大部分「不在字典」的字是一般用字與 STE 不允許的字形，例如 defines、calls、says、named、been，要改寫句子。
- 6 份檔都出現的 115 種字中，名詞約 30 個，例如 app、user、page、server、path、script、directory、file、command、configuration、diagram、chapter、section、line；不少已列在 task-rules.md 等 STE 檔的 Technical words。
- STE 對這類名詞的標準做法，是列進每份檔的 Technical words（ste-rules.md 的 House Rule 6）；ste-custom.md 是全專案的核准字，一改就有 67 份 STE 檔要重記，每個字還要寫 Why。

### 要問使用者的問題

- ✅ 哪些一般用字收進 ste-custom.md。
- ✅ Terminology 的粗體詞以外，stage 與 component 的名稱要不要也當作技術用字。
- ✅ 怎麼判斷一份檔是 RSDC。
- ✅ 粗體詞開頭的 The 怎麼處理。
- ✅ inventory 模式要不要也認得。

### 使用者的回答

- 做法：[[Task 161]] 選了表 5 的做法 A：全部改成 STE，並在 RSDC-Standard.md 加一條：填好的 RSDC 用 STE 寫。
- 改成 STE 的方法：用 asd-ste skill 產生草稿，使用者在審核頁審核，再取代原檔，和 [[Task 32]] 一樣。
- 中文版：改完英文，同一次以 chinese skill 改中文版。
- 認得 Terminology 只少報 3% 到 22%，仍然要做：成本小，而且定義過的 term 不該再被報出。
- 常用名詞不收進 ste-custom：template 的 header 給一行 Technical words，填好的 RSDC 照抄再加自己的；這部分移到 [[Task 161.3]]。
- 判斷 RSDC 的方式：有 `## 2.1 Terminology` 與 `## 2.2 Artifact Types` 兩個標題，就讀它們的粗體詞；stage 與 component 的名稱不另外處理。
- 粗體詞開頭的 The 拿掉，例如 **The request** 認得 request。
- `--src` 與 `--ste` 兩種模式都認得。
- 本檔的標題改成「check_ste.py 認得 RSDC 的 Terminology」，[[Task 161.3]] 的 Goal 加上 Technical words。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完問題。
- ✅ Step 2 - 改 `check_ste.py`：新增 `rsdc_terms()`，`Vocabulary` 多一個 `terms`，`known()`、`british()` 與 `words()` 認得它們，`unapproved_technical()` 與「列出但沒用到」不算它們；inventory 與 check 都印一行 `[INFO]`，findings 多一個 `rsdc_terms`。
- ✅ Step 3 - 回歸測試：26 份 STE 檔與 RSDC 各以 `--ste` 與 `--src` 跑改之前與之後的 `check_ste.py`，比對輸出。
- ✅ Step 4 - asd-ste 的 SKILL.md 的 Step 1 與 Step 3、ste-rules.md 的 House Rule 6 寫出這個行為；SKILL-tw.md 照 chinese skill 改；SKILL.md 與 SKILL-tw.md 重記 ste-rules.md。

## 5. 驗證

- 對 6 份檔跑 `check_ste.py --ste`，Terminology 與 Artifact Types 的粗體詞不再報「不在字典」。
  結果：通過，見表 1；沒有新的字被報出。
- 其他 STE 檔的輸出不變。
  結果：20 份檔、40 次執行，輸出一字不差。
- SKILL-tw.md 的 `check_parity.py` 與 `diff_md.py --verify` 都是 0 failure；改過的檔照 `reformat_md.py --mode clean` 不必再改；SKILL.md、SKILL-tw.md、README.md 與 README-tw.md 的 `depends_on.py check` 都是 UNCHANGED。
  結果：通過。

## 6. 知識

—

## 7. 日誌

### 2026-11-21

#### 當天摘要

- 提出
  - [[Task 161]] 選了做法 A，拆成 5 個 sub task，本檔是其中之一。
- 收集資料與問使用者
  - 以原型實測認得 Terminology 的效果：「不在字典」只少 3% 到 22%。
  - 6 份檔共同出現的名詞約 30 個；決定不收進 ste-custom，改由 [[Task 161.3]] 寫進 template 的 Technical words。
  - 分兩輪問了 6 個問題。
- 實作
  - 改 `check_ste.py`：新增 `rsdc_terms()`，`Vocabulary` 多一個 `terms`。
  - 回歸測試發現 `mounted app's` 留下 `'s`，改成連 `'s` 一起拿掉。
  - SKILL.md、ste-rules.md 與 SKILL-tw.md 寫出這個行為，SKILL.md 與 SKILL-tw.md 重記 ste-rules.md。

#### 當天成果

- 狀態：完成——`check_ste.py` 把 RSDC 在 2.1 與 2.2 定義的粗體 term 當作技術用字；常用名詞改由 [[Task 161.3]] 寫進 template 的 Technical words。
- `check_ste.py` 認得 RSDC 的 term，結果見表 1；其他 20 份 STE 檔的輸出不變。
- 標題改成「check_ste.py 認得 RSDC 的 Terminology」，[[Task 161.3]] 的 Goal 加上 Technical words。
- 這天的 commit 只在本機的 repository。
