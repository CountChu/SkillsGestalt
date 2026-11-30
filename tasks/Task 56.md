# Task 56 - 建立 md 巡檢的 chore：md-style 與重複的規則

**Status**：
- 尚未開始——範圍是一句一行、英文的美式拼法，以及併進來的 [[Task 61]] 重複規則檢查；做法還沒決定。

**Goal**：
- 照 [chore-rules.md](../skill-groups/common/rules/chore-rules.md) 建立 md 巡檢的 chore 與摘要表的一列：
  - 檢查一句一行與英文檔的美式拼法。
  - 檢查定規則的 md 之間新加的重複規則，跳過已決定保留的重述。
- 跑第一次巡檢，列出的每一份都照決定的方式處理。

**Raised**：
- 2026-10-18，檢視哪些 task 適合做成 chore 時提出：[[Task 19]] 讓範圍內的 md 都一句一行之後，新寫或改過的檔沒有定期檢查。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 19]] - 決定 md 檔是否採用每個句子一行的寫法 | 定下一句一行的寫法與範圍。 |
| [[Task 38]] - 為英文文件訂下美式拼法的規則與檢查 | 美式拼法的規則與檢查。 |
| [[Task 36]] - 讓 reformat_md.py 在直引號內不斷句，並認得以 ⌘ 或小寫名稱開頭的句子 | `reformat_md.py` 的斷句問題；修好之後，巡檢抓得更完整。 |
| [[Task 42]] - 讓 reformat_md.py 斷句時不把 inline code 誤當成數學式 | `reformat_md.py` 的斷句問題；修好之後，巡檢抓得更完整。 |
| [[Task 53]] - 建立 chore：會重複做的例行工作 | 建立 chore 制度。 |
| [[Task 61]] - 規則只寫一次：找出定規則的 md 之間重複的規則 | 重複的規則只寫一次；之後的重複檢查併進本 task。 |
| [[Task 158.2]] - scan_skill.py 加檢查，去掉重述與重複的規則 | 重複的規則用同一個報錯原則：本 task 的巡檢查其他 md，[[Task 158.2]] 查 `SKILL.md` 與 README。 |
| [[Task 165.2]] - 加 reportDir，MD report 與 Skills Dashboard 放進 workspace | 它改 SKILL-tmp 與 report-md-rules.md；巡檢時跳過的兩者之間的重述，要照改過的檔再看一次。 |

## 1. 背景

- [md-style.md](../skill-groups/common/rules/md-style.md) 規定散文一個句子一行、英文用美式拼法（[[Task 38]]）等；根目錄的 CLAUDE.md 要求建立或修改 md 時照它寫。
- [[Task 19]] 讓範圍內的每一份 md 都改成一句一行；之後新寫、改過的檔，只有寫的人自己檢查。
- 在副本上以 reformat-md 的 `reformat_md.py --mode clean` 試跑，就看得出一份檔哪幾行不是一句一行；美式拼法有 [us-spelling.json](../skill-groups/common/references/us-spelling.json) 可以對照。
- [[Task 61]] 讓定規則的 md 裡重複的規則只寫一次；之後新加的重述，沒有定期檢查。
- `reformat_md.py` 還有兩個已知的斷句問題（[[Task 36]]、[[Task 42]]）：修好之前，巡檢會漏掉那幾種一行多句，但不會誤報。

### 白話說明

本 task 要建立一個定期檢查 md 檔（Markdown，用純文字寫格式的文件）的 chore（每次條件成立就要再做一次的例行工作）。
寫作規則要求一個句子寫一行、英文用美式拼法，而且同一條規則只寫在一個地方；但新寫或改過的檔，目前只靠寫的人自己檢查。
要查的範圍已經決定：一句一行、美式拼法，以及不同的 rule doc（寫規則的文件）之間重複的規則；也列好了哪些重複是故意保留、檢查時要跳過的。
重複的規則只提出警告，由使用者逐組決定怎麼改，因為程式分不太出真正的重複。
目前尚未開始，多久查一次、查哪些檔、找到之後怎麼處理等五個問題還沒有回答。
下一步回答這五個問題、建立 chore，需要的話寫檢查用的 script（自動做檢查的小程式），再跑第一次巡檢。
一句話：建立定期巡檢，抓出不合寫作規則的地方與重複寫的規則，讓文件長期保持一致。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

- [[Task 61]] 讀 rule doc 時找到的英式拼法，留作第一次巡檢的對象：[ste-rules.md](../skill-groups/common/skills/asd-ste/references/ste-rules.md) 的 judgement，[checking-criteria.md](../skill-groups/common/skills/check-skill/references/checking-criteria.md) 的 judgement、honours、behaviour、capitalising、artefact、colour。
  checking-criteria 把 skill-writing 的「scripted-versus-not」叫作 script-versus-judgement，改拼法時一起決定名稱。

### 要問使用者的問題

- ⬜ 要查哪些檔：沿用 [[Task 19]] 的範圍，或全部 md；中文版要不要以 `--twin` 一起查。
- ⬜ 何時要做：例如每週一次，或 md-style.md、`reformat_md.py` 改了之後。
- ⬜ 找到的怎麼處理：直接以 `reformat_md.py` 改，或只列出、另開 task。
- ⬜ 拼法怎麼查：`check_ste.py` 的拼法檢查只用在 STE 檔，其他英文檔要用哪支工具，要不要另寫一支。
- ⬜ 結果怎麼記：完整清單存在 checkpoints、紀錄只寫總數，或像 [[keep-english]] 那樣和上一次比。

### 使用者的回答

- md-style 的範圍：一句一行，加上英文檔的美式拼法。
- 不依賴 [[Task 36]] 與 [[Task 42]]：它們沒修好，只是少抓到幾種情況，不算白做。
- commit：本 task 的修改前綴 `task 56`。
- 重複的規則檢查併進本 task，不另開 chore（使用者在 [[Task 61]] 決定）：
  - 範圍：[[Task 61]] 的 18 份定規則的 md，之後新加的 rule doc 也加進來；md-style 的巡檢範圍不變。
  - 方法：只用 [[Task 61]] 的「掃描方法」那種字詞相近的掃描；換了說法的重複要逐份讀、逐組判斷，不在每次巡檢做。
  - script：[[Task 61]] 的掃描 script 沒有放進 repo，建 chore 時再決定要不要寫成工具。
- 已決定保留的重述，巡檢時跳過，不再列出（理由見 [[Task 61]]）：
  - task-rules 與 chore-rules 之間的重述（[[Task 62.1]] 決定兩份各自寫完整）。
  - RSDC-Standard 的 Changes in This Version（[[Task 58]]）。
  - ste-custom 的 Words 與 Rules 兩節的平行寫法，以及 SKILL-tmp 每個 step 的 template 段落。
  - template 重述它說明的規則：SKILL-tmp 對 report-md-rules、report-yaml-rules；README-tmp 對 skill-writing、DFD.md、根目錄的 CLAUDE.md；report-md-rules 與 SKILL-tmp 之間只是佔位相近。
  - checking-criteria 重述它檢查的規則；它的檔頭記錄了 README-tmp 與 skill-writing。
  - 根目錄與 skills/ 的 CLAUDE.md 把人帶到 rule doc 的那幾句。
  - RSDC-Standard 的 Versioning 與 tw-keep-english 的版本段：各管自己這份檔。
  - ste-rules 的 1.14 與 md-style 的美式拼法：1.14 是 STE 自己的規則。
  - tw-keep-english 的 Why 欄：是保留英文的理由，不是規則。
- 重複的規則怎麼報（與 [[Task 158.2]] 同一個原則）：
  - 字詞相近的重複與重述只報 WARN，不報 FAIL：掃描分不清重複和不同的規則，[[Task 61]] 第一次掃描的 65 組候選只有 4 組值得處理；有些重述是故意留的；FAIL 會讓 AI 換個說法躲過檢查，重複還在。
  - 判斷得準的才報 FAIL：引用的規則編號在 rule doc 裡找不到。
  - 本 task 的巡檢查 `SKILL.md` 與 README 以外的 md；那兩種由 [[Task 158.2]] 的 `scan_skill.py` 查。
  - WARN 照 rule script 的定義寫出：跟哪份 rule doc 的第幾條相近、在哪一行、怎麼改，例如「刪掉這段，改成連到第 N 條」。
  - 上面已決定保留的重述照舊跳過，不再出 WARN。
  - 列出的 WARN 由使用者逐組決定：改成連結，或加進已決定保留的重述。

## 4. 要做的

- ⬜ Step 1 - 決定「要問使用者的問題」五項，照 [chore-rules.md](../skill-groups/common/rules/chore-rules.md) 建立 chore 與摘要表的一列。
- ⬜ Step 2 - 需要的話，寫巡檢 script；重複規則的掃描要不要寫成工具，也在這時決定。
- ⬜ Step 3 - 跑第一次。
  第一次的對象包括「收集的資料」列的英式拼法。

## 5. 驗證

- `check_chores.py` 與 `check_tasks.py` 都 PASS。
- 第一次巡檢列出的每一份，都照決定的方式處理了。

## 6. 知識

—

## 7. 日誌

### 2026-10-18

#### 當天摘要

- 提出
  - 建立。

#### 當天成果

- 狀態：尚未開始——2026-10-18 記下，範圍是一句一行與英文的美式拼法。
- 範圍是一句一行與英文的美式拼法。

### 2026-10-30

#### 當天摘要

- 併進重複的規則檢查
  - 併進 [[Task 61]] 的重複規則檢查：記下範圍、方法與巡檢時跳過的已知重述；標題改成「建立 md 巡檢的 chore：md-style 與重複的規則」。
  - [[Task 61]] 讀 rule doc 時找到的英式拼法，記進第一次巡檢的對象。

#### 當天成果

- 狀態：尚未開始——2026-10-18 記下，範圍是一句一行與英文的美式拼法；2026-10-30 併進 [[Task 61]] 的重複規則檢查。

### 2026-11-27

#### 當天摘要

- 改用語
  - 照 keep-English list，4 處譯成中文的 rule doc 改成英文，意思沒有改（[[Task 158.11]]）。
- 重複的規則怎麼報
  - 重複只報 WARN，判斷得準的才報 FAIL，與 [[Task 158.2]] 各管各的檔，寫進「使用者的回答」；Related 加上 [[Task 158.2]]。

#### 當天成果

- 狀態：尚未開始——範圍是一句一行、英文的美式拼法，以及併進來的 [[Task 61]] 重複規則檢查；做法還沒決定。
