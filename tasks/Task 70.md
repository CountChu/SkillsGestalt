# Task 70 - SKILL.md 的共用句子換成 STE template 的寫法

**Status**：
- 完成——24 份 SKILL.md 的共用句子都換成 template 的寫法，每份一個 commit；check-skill 沒有跑。

**Goal**：
- common 的 24 份 SKILL.md 的共用句子都換成 STE template（SKILL-tmp.md）的寫法，SKILL-tw.md 跟著改。

**Raised**：
- 2026-10-19，[[Task 32.11]] 以 Step 7 取代 SKILL-tmp 之後，照 [[Task 32]] 的「template 的後續」列出受影響的句子；使用者決定另開本 task，和處理 README 的 [[Task 66]] 分開。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 32.11]] - SKILL-tmp | 取代 SKILL-tmp 之後提出。 |
| [[Task 32]] - 人工審核 STE 草稿，通過後由 asd-ste 取代原檔 | 「template 的後續」的規定；Task 32 完成時，SKILL.md 的部分交給本 task。 |
| [[Task 66]] - README 的共用句子換成 STE template 的寫法 | README 的共用句子，和本 task 是同一件事的另一半。 |
| [[Task 38]] - 為英文文件訂下美式拼法的規則與檢查 | 美式拼法的規則；SKILL.md 裡的 Honour 標籤在本 task 改成 Honor。 |
| [[Task 24]] - 把其餘 skill 改成 SKILL.md 與 README.md 的新格式 | 把其餘 skill 改成新格式；Dataflow、Steps at a Glance、各 step 的 Purpose、已移到 skill-writing.md 的規則，以及用中文寫的 check-wiki-doc，都是這一類的工作，不在本 task 的清單。 |
| [[Task 100.4]] - 各個 skill 照 run-data-rules 改 | 各個 skill 照 run-data-rules 改的時候，換了一部分共用句子裡的字，例如把 YAML checkpoint 換成 step file，那些句子仍是舊寫法。 |
| [[Task 115]] - 修正沙盒測試找到的 gen-skill 與 SKILL-tmp.md 問題 | 10-19 之後修正沙盒測試看到的問題時改了 SKILL-tmp；本 task 2026-11-16 照 [[Task 135]] 之後的版本重列清單。 |
| [[Task 135]] - 修正第二次沙盒測試看到的 gen-skill 與 template 問題 | 10-19 之後修正沙盒測試看到的問題時改了 SKILL-tmp；本 task 2026-11-16 照 [[Task 135]] 之後的版本重列清單。 |

## 1. 背景

gen-skill 寫新 skill 的 `SKILL.md` 時，整份抄 [SKILL-tmp.md](../skill-groups/common/templates/SKILL-tmp.md)，所以每份新格式的 SKILL.md 都有一批和 template 相同的共用句子。
2026-10-19 [[Task 32.11]] 把 SKILL-tmp 換成 STE 版，template 的說法改了，已經寫好的 SKILL.md 還是舊的說法。
MUST FOLLOW 的標籤也從「Honour a `run step N` selector」改成「Honor a `run step N` selector」，也就是原本名稱的美式拼法。
check-skill 只拿 template 的標題比對，所以這些舊句子不會被報出來。

## 2. 結論

- 2026-11-16 照 commit `51007b8` 的 SKILL-tmp.md 重列了清單，SKILL.md 都還沒改；細節在「收集的資料」的「受影響的句子：重列」。
- common 有 24 份 SKILL.md 要改，表 2 是各類句子的數量與處理。
- 2026-11-17 到 11-18 分 6 批與 gen-skill 改完，每份 skill 一個 commit，中文版在同一個 commit 跟著改；表 1 是各批的份數，細節在「收集的資料」的「第 1 批」到「gen-skill」各節。
- 沒有做的驗證：`/check-skill`、各 README 要求的 skill 實際執行與 scan_skill.py，以及 `diff_md.py --verify`；使用者決定只跑 check_parity 與 reformat_md.py，check-rsdc 另外跑了 check_ste.py。
- 不在本 task 的：Dataflow、Steps at a Glance、Purpose 與已移到 skill-writing.md 的規則留給 [[Task 24]]；各 README 的共用句子在 [[Task 66]]。

**表 1：各批**

| 批 | skill | commit 的表 |
| --- | --- | --- |
| 1 | add-tags、add-tags-note、del-tags、write-note、write-note-new-files、write-note-tags、write-topic | 表 5 |
| 2 | c4、clean-checkpoints、set-tag-status、reformat-md | 表 6 |
| 3 | ask-note、chinese、check-md-deps、compile-skill、check-rsdc | 表 7 |
| 4 | asd-ste、check-skill | 表 8 |
| 5 | gen-rsdc-app、gen-rsdc-skill | 表 9 |
| 6 | imp-app、imp-home、gen-imp-app | 表 10 |
| 最後 | gen-skill | 表 11 |

**表 2：重列的結果**

| 項目 | 數量 | 處理 |
| --- | --- | --- |
| template 舊版的句子 | 177 行 | 列進表 4，要改 |
| 舊寫法 | 147 行 | 列進表 4，要改 |
| skill 照自己需要改寫的句子 | 68 行 | 不改 |
| 只是剛好像 template 的句子 | 8 行 | 不改 |
| skill 自己的 Run the script 與 Example 指令 | 9 行 | 不改，參數是 skill 自己的 |
| Dataflow、Steps at a Glance、Purpose 與已移到 skill-writing.md 的規則 | 10 份 | 不列，[[Task 24]] 要從 SKILL.md 拿掉 |
| 用中文寫的 SKILL.md | 1 份 | 不列，是 check-wiki-doc，要先改成新格式 |
| archived 的 skill | 5 份 | 不列，已不在 common |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 受影響的句子：第一次列出

舊行號指取代前的 SKILL-tmp.md，也就是 commit `5a92ef6` 那一版；新行號指取代後的 SKILL-tmp.md。
份數只算本 workspace 的 SKILL.md，並只算和舊句子一字不差的行；各檔的行號等開始做時再算。

- 舊第 8 行 → 新第 14 行，12 份：asd-ste、ask-note、check-md-deps、check-skill、chinese、compile-skill、gen-imp-app、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home。
- 舊第 11 行 → 新第 18 行，7 份：asd-ste、chinese、compile-skill、gen-imp-app、gen-rsdc-skill、imp-app、imp-home。
- 舊第 12 行 → 新第 19 行，5 份：asd-ste、gen-imp-app、gen-rsdc-skill、imp-app、imp-home。
- 舊第 13 行 → 新第 20 行，7 份：check-skill、gen-imp-app、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home。
- 舊第 14 行 → 新第 21–22 行，5 份：asd-ste、gen-imp-app、gen-rsdc-skill、imp-app、imp-home。
- 舊第 15 行 → 新第 23 行，7 份：asd-ste、check-skill、gen-imp-app、gen-rsdc-app、gen-skill、imp-app、imp-home。
- 舊第 16 行 → 新第 24–25 行，8 份：asd-ste、check-skill、compile-skill、gen-imp-app、gen-rsdc-app、gen-skill、imp-app、imp-home。
- 舊第 17 行 → 新第 26–27 行，6 份：check-skill、compile-skill、gen-imp-app、gen-rsdc-app、gen-rsdc-skill、gen-skill。
- 舊第 21 行 → 新第 31 行，12 份：和舊第 8 行同樣的 12 份。
- 舊第 28 行 → 新第 38 行，12 份：和舊第 8 行同樣的 12 份。
- 舊第 36 行 → 新第 48 行，26 份：add-tags、add-tags-note、asd-ste、ask-note、check-md-deps、check-skill、chinese、compile-skill、del-tags、gen-imp-app、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home、notify-week、reformat-md、report-logs、report-skills、report-week、set-tag-status、synch-two-mds、write-note、write-note-new-files、write-note-tags、write-topic。
- 舊第 37 行（Honour 標籤）→ 新第 49–50 行，整行相同的 6 份：asd-ste、chinese、compile-skill、gen-imp-app、imp-app、imp-home。
  gen-rsdc-skill 的標籤相同、標籤後面的內容不同，標籤也要改成 Honor。
- 舊第 38 行 → 新第 51 行，2 份：gen-imp-app、imp-home。
- 舊第 39 行 → 新第 52 行，3 份：asd-ste、gen-imp-app、imp-home。
- 舊第 40 行 → 新第 53 行，3 份：check-md-deps、compile-skill、gen-imp-app。
- 舊第 41–44 行 → 新第 54–62 行，1 份：imp-app；新 template 把這一條拆成兩個清單項目。
- 舊第 45 行 → 新第 63–66 行，1 份：gen-imp-app。
- 舊第 48 行 → 新第 73 行，3 份：gen-imp-app、imp-app、imp-home。
- 舊第 79 行 → 新第 104 行，22 份：add-tags、add-tags-note、ask-note、check-skill、chinese、compile-skill、del-tags、gen-imp-app、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home、notify-week、report-logs、report-skills、report-week、synch-two-mds、write-note、write-note-new-files、write-note-tags、write-topic。
- 舊第 81 行 → 新第 107–108 行，1 份：gen-imp-app。
- 舊第 84 行 → 新第 113 行，6 份：ask-note、check-skill、gen-imp-app、gen-skill、imp-app、imp-home。
- 舊第 98 行 → 新第 133 行，7 份：asd-ste、check-skill、chinese、compile-skill、gen-imp-app、gen-rsdc-skill、report-week。
- 舊第 102 行 → 新第 138 行，12 份：和舊第 8 行同樣的 12 份。
- 舊第 103 行 → 新第 139 行，8 份：asd-ste、ask-note、check-md-deps、check-skill、chinese、compile-skill、gen-rsdc-skill、imp-home。
- 舊第 107 行 → 新第 143 行，3 份：check-skill、chinese、gen-imp-app。
- 舊第 109 行 → 新第 145 行，5 份：asd-ste、chinese、gen-imp-app、gen-rsdc-skill、imp-app。
- 舊第 112 行 → 新第 148 行，2 份：gen-imp-app、report-week。
- 舊第 129 行與第 155 行 → 新第 165 行與第 195 行，各 4 份：gen-imp-app、imp-app、imp-home、report-week。
- 舊第 140 行 → 新第 177 行，3 份：asd-ste、check-md-deps、chinese。
- 舊第 77 行「Run `.venv` first.」（6 份）與舊第 121 行「The script:」（5 份），新 template 和舊 template 相同，不必改。

#### 另一個 workspace

InvestForge 的 SKILL.md 也照抄了舊 template，例如 Honour 標籤有 6 份、舊第 36 行有 15 份；那邊的修改由 InvestForge 自己的 task 處理。

#### 受影響的句子：重列

- 對照的是 commit `51007b8` 的 SKILL-tmp.md，也就是 [[Task 135]] 之後的 template；表 4 的 template 行都指這一版的行號。
  10-19 之後 template 又改了好幾次，例如 [[Task 100.3]] 照 run-data-rules 改，[[Task 115]] 與 [[Task 135]] 修正沙盒測試看到的問題，所以 10-19 的清單對不上了。
  working tree 裡另有別的 session 還沒 commit 的 3 行改動，在 MUST FOLLOW 與 Step 0，本清單不算。
- 對象是 common 的 25 份 SKILL.md。
  10-19 清單裡的 notify-week、report-logs、report-skills、report-week、synch-two-mds 已經由 [[Task 100.1]] 移到 `skill-groups/archived/`。
- 每一行分成下面三類。
  - **template 舊版的句子**：和 git 裡某一版 SKILL-tmp.md 的一行一字不差，現在的 template 沒有這一行。
  - **舊寫法**：和現在 template 的一行很像，或和 template 某個舊版的一行很像，差在 template 後來改的字句。
    「很像」指 Python difflib 的相似度在 0.75 以上。
    例如破折號寫成 `-`、Follow 沒有改成 Obey、連結寫成 `skill-groups/common/`。
    其中不少只換了幾個字，例如 [[Task 100.4]] 照 run-data-rules 改 skill 時把 YAML checkpoint 換成 step file。
  - **skill 照自己需要改寫的句子**：不改。
    例如沒有 MD report 的 skill 只寫「show the path of the run record」，c4 寫「writes the full **model file** again」，或在句尾加上自己的原因，例如「the scripts need `PyYAML`」。
- 不列的項目，數量見表 2：
  - `# Dataflow` 與 `# Steps at a Glance`（check-md-deps、chinese、gen-rsdc-app、gen-rsdc-skill）、各 step 的 Purpose，以及已移到 skill-writing.md 的規則，例如「must not be scripted」那一條：[[Task 24]] 要把它們從 SKILL.md 拿掉。
  - chinese、asd-ste、gen-imp-app 照 template 舊版的樣子寫的 Run the script 與 Example 指令：參數是 skill 自己的，不是共用句子。
  - check-wiki-doc：SKILL.md 用中文寫，標題是 `##` 層級，要先改成新格式。
  - 只是剛好像 template 的句子，例如 gen-skill 說明 template 怎麼用的句子。
- 表 3 是各 skill 要改的行數，表 4 依 template 行列出舊句子與舊寫法；各檔的行號做每一批時再算。
  表 4 的「舊版」指 template 舊版的句子，「同上」指同一個 template 行的上一列。

**表 3：各 skill 要改的行數**

| skill | template 舊版的句子 | 舊寫法 | 合計 |
| --- | --- | --- | --- |
| imp-app | 19 | 14 | 33 |
| gen-imp-app | 23 | 9 | 32 |
| imp-home | 18 | 11 | 29 |
| asd-ste | 12 | 12 | 24 |
| gen-rsdc-skill | 10 | 13 | 23 |
| check-skill | 10 | 11 | 21 |
| chinese | 13 | 5 | 18 |
| ask-note | 8 | 9 | 17 |
| compile-skill | 10 | 6 | 16 |
| gen-rsdc-app | 9 | 6 | 15 |
| gen-skill | 7 | 7 | 14 |
| check-md-deps | 8 | 4 | 12 |
| write-topic | 3 | 6 | 9 |
| reformat-md | 5 | 3 | 8 |
| check-rsdc | 1 | 6 | 7 |
| set-tag-status | 3 | 4 | 7 |
| add-tags | 2 | 3 | 5 |
| add-tags-note | 2 | 3 | 5 |
| clean-checkpoints | 3 | 2 | 5 |
| del-tags | 2 | 3 | 5 |
| write-note | 2 | 3 | 5 |
| write-note-new-files | 2 | 3 | 5 |
| write-note-tags | 2 | 3 | 5 |
| c4 | 3 | 1 | 4 |
| 合計 | 177 | 147 | 324 |

**表 4：要改的句子**

| template 行 | 舊句子或舊寫法 | 行數 | skill |
| --- | --- | --- | --- |
| 14 | 舊版「Terms that mean the same thing in every skill.」 | 13 | asd-ste、ask-note、check-md-deps、check-skill、chinese、compile-skill、gen-imp-app、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home、reformat-md |
| 18 | 舊版「a trailing prompt selector naming one step.」 | 7 | asd-ste、chinese、compile-skill、gen-imp-app、gen-rsdc-skill、imp-app、imp-home |
| 18 | 舊寫法：定義下面還有「It runs **only** that step, … from its step file.」，現在的 template 沒有這一句 | 5 | asd-ste、gen-imp-app、gen-rsdc-skill、imp-app、imp-home |
| 19 | 舊寫法：破折號寫成 `-` | 1 | ask-note |
| 20 | 舊寫法「of this skill's run on that date, starting at 1.」 | 1 | asd-ste |
| 21 | 舊寫法「the directory of one run, holding」或「the per-run directory that holds」 | 3 | asd-ste、check-skill、gen-skill |
| 26 | 舊寫法「inside the Working Dir」 | 2 | check-skill、gen-skill |
| 27–28 | 舊寫法「… so a later step reads them back instead of recomputing them.」，前半句各 skill 不同 | 8 | asd-ste、check-skill、gen-imp-app、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home |
| 29 | 舊寫法：asd-ste 寫「the model and the time」，句尾的「and how the run ended」是它自己加的；ask-note 的破折號寫成 `-` | 2 | asd-ste、ask-note |
| 30 | 舊寫法「The analysis of a skill's efficiency uses it.」 | 1 | asd-ste |
| 32–33 | 舊寫法「the Markdown report a skill writes into the wiki vault, in a folder named after that skill」或相近的句子 | 8 | check-skill、compile-skill、gen-imp-app、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home |
| 37 | 舊版「Terms specific to this skill's domain.」 | 12 | asd-ste、ask-note、check-md-deps、check-skill、chinese、compile-skill、gen-imp-app、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home |
| 37 | 舊寫法「Terms specific to this skill.」 | 1 | reformat-md |
| 44 | 舊版「Concrete values this skill runs with.」 | 13 | asd-ste、ask-note、check-md-deps、check-skill、chinese、compile-skill、gen-imp-app、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home、reformat-md |
| 50 | 舊寫法：破折號寫成 `-` | 1 | ask-note |
| 53 | 舊寫法：標籤寫成 run data rules 或 run-data rules；check-md-deps 的路徑還用 `/` | 8 | asd-ste、check-md-deps、check-skill、compile-skill、gen-imp-app、gen-rsdc-app、gen-skill、imp-home |
| 58 | 舊寫法：破折號寫成 `:` | 1 | write-topic |
| 62 | 舊寫法：破折號寫成 `-` 或 `:` | 2 | ask-note、write-topic |
| 64–66 | 舊寫法：skill 自己的輸出 Skills Dashboard 用舊版的句型，以「where `wikiDir` comes from …」接在同一句 | 1 | check-skill |
| 65 | 舊寫法「Step 0 resolves it.」 | 1 | write-topic |
| 70 | 舊版「Must run workflow step by step, and display each step number.」 | 21 | add-tags、add-tags-note、asd-ste、ask-note、check-md-deps、check-skill、chinese、compile-skill、del-tags、gen-imp-app、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home、reformat-md、set-tag-status、write-note、write-note-new-files、write-note-tags、write-topic |
| 71–76 | 舊版「**Honour a `run step N` selector**: run Step N, then stop; never a later step.」 | 6 | asd-ste、chinese、compile-skill、gen-imp-app、imp-app、imp-home |
| 71 | 舊寫法：標籤是 Honour，後面的內容是它自己的，只改標籤 | 1 | gen-rsdc-skill |
| 77 | 舊版：Follow 開頭，連結寫成 `skill-groups/common/`，句尾是「for the MD report's header and shape.」 | 2 | gen-imp-app、imp-home |
| 77 | 舊寫法：同上，但連結寫成 `../../rules/` | 1 | gen-rsdc-skill |
| 77 | 舊寫法：Follow 開頭，連結寫成 `skill-groups/common/`，後面接「to create or update the MD report」 | 1 | set-tag-status |
| 78 | 舊版：連結寫成 `skill-groups/common/rules/run-data-rules.md` | 5 | c4、clean-checkpoints、gen-rsdc-app、reformat-md、set-tag-status |
| 78 | 舊寫法：Follow 開頭，連結寫成 `skill-groups/common/` | 5 | asd-ste、check-md-deps、check-skill、gen-imp-app、write-topic |
| 78 | 舊寫法：連結寫成 `skill-groups/common/`；add-tags 等 6 份只列 Run Number 與 run record，是它們自己的 | 9 | add-tags、add-tags-note、ask-note、check-rsdc、chinese、del-tags、write-note、write-note-new-files、write-note-tags |
| 78 | 舊寫法：Follow 開頭，連結寫成 `../../rules/` | 1 | gen-rsdc-skill |
| 78 | 舊寫法：少了「the step files」 | 1 | gen-skill |
| 79–80 | 舊寫法：「it is not a step file」寫在 Step 1 的 script 說明裡，template 已把它移到 MUST FOLLOW | 1 | clean-checkpoints |
| 81–85 | 舊寫法「The step that produces a data file writes it whole and owns it; …」 | 1 | imp-app |
| 81 | 舊寫法「Every data file … has exactly one writer step.」或「has only one step that writes it.」 | 2 | asd-ste、check-rsdc |
| 86–88 | 舊版「A data file several steps write back into is lost the moment its first step is re-run …」 | 1 | imp-app |
| 86–88 | 舊寫法「A file several steps write into is lost the moment its first step runs again: …」 | 1 | gen-rsdc-skill |
| 86 | 舊寫法「the last step removes the data of the other step.」，意思也和 template 不同 | 1 | check-rsdc |
| 89–92 | 舊寫法「**Before the skill ends, display … paths**」，路徑是各 skill 自己的 | 4 | chinese、compile-skill、gen-imp-app、gen-skill |
| 93–95 | 舊版「Link the **MD report** with an `obsidian://…` URI …」 | 2 | gen-imp-app、gen-rsdc-skill |
| 93 | 舊寫法「use an `obsidian://…` URI.」 | 1 | set-tag-status |
| 96–97 | 舊寫法：forward slash 那一句還接在同一行 | 1 | set-tag-status |
| 99–100 | 舊版「Do this for every run, including a partial one such as `run step 0`.」 | 3 | gen-imp-app、imp-app、imp-home |
| 99–100 | 舊寫法：同上，但接在上一項下面 | 4 | asd-ste、chinese、compile-skill、gen-rsdc-skill |
| 136 | 舊版「Read the workspace config […] at the workspace root and resolve:」 | 17 | add-tags、add-tags-note、ask-note、check-skill、chinese、compile-skill、del-tags、gen-imp-app、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home、write-note、write-note-new-files、write-note-tags、write-topic |
| 136 | 舊寫法：同上，中間多了「when there is one」 | 2 | asd-ste、check-md-deps |
| 136 | 舊寫法「Read the […] file at the root of the workspace」 | 1 | check-rsdc |
| 137–138 | 舊版「the MD report root — this skill's reports go under …」 | 1 | gen-imp-app |
| 137–138 | 舊寫法：同上，路徑或單複數不同 | 3 | gen-rsdc-skill、imp-app、imp-home |
| 139–140 | 舊寫法「the last path segment of `wikiDir` (e.g. …) — the Obsidian vault name used to build …」 | 6 | ask-note、check-skill、gen-imp-app、gen-rsdc-skill、imp-app、imp-home |
| 141–142 | 舊版「the group name -> skills-root map — this skill's own directory is …」 | 5 | asd-ste、check-md-deps、gen-rsdc-app、imp-app、imp-home |
| 141–142 | 舊寫法：同上，破折號寫成 `-` | 1 | ask-note |
| 143–144 | 舊寫法「Substitute the resolved value(s) wherever … appears in the steps below」，列出的 placeholder 是各 skill 自己的 | 18 | add-tags、add-tags-note、asd-ste、ask-note、check-md-deps、check-skill、chinese、compile-skill、del-tags、gen-imp-app、gen-rsdc-app、gen-rsdc-skill、imp-app、imp-home、write-note、write-note-new-files、write-note-tags、write-topic |
| 143 | 舊寫法「Replace each … in the steps that follow with the value that you found.」 | 3 | c4、clean-checkpoints、set-tag-status |
| 144 | 舊版「Do this also in the commands.」 | 3 | c4、check-rsdc、clean-checkpoints |
| 145 | 舊版「If `config.yaml` is missing or a needed key is absent, stop and ask the user.」 | 6 | ask-note、check-skill、gen-imp-app、gen-skill、imp-app、imp-home |
| 145 | 舊寫法：同上，但寫出各 skill 自己的 key | 11 | add-tags、add-tags-note、chinese、compile-skill、del-tags、gen-rsdc-app、reformat-md、write-note、write-note-new-files、write-note-tags、write-topic |
| 145 | 舊寫法「…, stop, and tell the user what is missing.」 | 1 | gen-rsdc-skill |
| 165 | 舊版「Check if the below scripts/files exist before running workflow.」 | 6 | asd-ste、check-skill、chinese、compile-skill、gen-imp-app、gen-rsdc-skill |
| 165 | 舊寫法：同上，只改了幾個字 | 4 | ask-note、gen-rsdc-app、imp-app、reformat-md |
| 165 | 舊寫法「make sure that the subsequent files are there.」 | 1 | check-rsdc |
| 170 | 舊版「The prompt takes one of the forms shown in **Prompt Examples** above.」 | 12 | asd-ste、ask-note、check-md-deps、check-skill、chinese、compile-skill、gen-imp-app、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home |
| 171 | 舊版「Parse it for:」 | 8 | asd-ste、ask-note、check-md-deps、check-skill、chinese、compile-skill、gen-rsdc-skill、imp-home |
| 175 | 舊版「If a required input is missing, ask the user for it.」 | 3 | check-skill、chinese、gen-imp-app |
| 177 | 舊版「Save the canonical skill invocation for reference in later steps.」 | 3 | asd-ste、chinese、gen-imp-app |
| 177 | 舊寫法：Keep 代替 Save | 1 | check-rsdc |
| 179 | 舊寫法：Run Number 加了粗體 | 1 | check-skill |
| 185 | 舊版「Creating the MD report file is optional in this step …」 | 1 | gen-imp-app |
| 201、233 | 舊版「Save MD report file.」 | 13 | gen-imp-app（3 行）、imp-app（6 行）、imp-home（4 行） |
| 202、234 | 舊版「Append and display a **…** section:」 | 4 | gen-imp-app（2 行）、imp-app、imp-home |
| 215 | 舊版「Rules that apply to every instruction below:」 | 3 | asd-ste、check-md-deps、chinese |
| 215 | 舊寫法：同上，句尾換成 every item、every round 或 every edit | 3 | check-skill、gen-imp-app、gen-rsdc-skill |
| 241 | 舊版：這一句接在上一項下面，template 把它改成自己一項 | 7 | c4、clean-checkpoints、gen-imp-app、gen-rsdc-app、reformat-md、set-tag-status、write-topic |
| 241 | 舊寫法：同上，句尾是它們自己的 | 10 | imp-app（6 行）、imp-home（4 行） |

#### 第 1 批

- 先改 add-tags 給使用者看。
  template 的連結用 `{skillGroups.common}`，add-tags 的 Step 0 原本只找 `wikiDir`，連結裡的 placeholder 不會被換掉；使用者決定 Step 0 也找 `skillGroups`，和 template 一樣。
- 其餘 6 份照同樣的改法改，write-topic 另外改了表 4 的第 58、62、65、241 行與 Follow。
  第 241 行在第一個 commit 漏了，另外補一個 commit。
- 7 份都沒有 README.md 與中文版，所以沒有要跟著改的檔；reformat_md.py 對每一份都沒有改動。

**表 5：第 1 批的 commit**

| skill | commit | 改的行數 |
| --- | --- | --- |
| add-tags | a17ba4f | 5 |
| add-tags-note | 09888ab | 5 |
| del-tags | 3c12035 | 5 |
| write-note | 2a02443 | 5 |
| write-note-new-files | 2bbdab3 | 5 |
| write-note-tags | 730ae56 | 5 |
| write-topic | 0432a9e、5a5ebfb | 9 |

#### 第 2 批

- check-rsdc 的 SKILL.md 與 SKILL-tw.md 有別的 session 還沒 commit 的改動，照第 6 項往後排，這一批先做另外 4 份。
- 使用者的決定：
  - c4 與 clean-checkpoints 只跑不需要執行 skill 的檢查：check_parity 與 reformat_md.py；/check-skill、在 InvestForge 跑 /c4，以及 clean_checkpoints.py 的 list 與 recycle 測試，都沒有跑。
  - 兩份 README.md 正被別的 session 重記 SKILL-tmp，本 task 不動它們；step 的名稱沒有變，README 也不必跟著改。
  - set-tag-status 的 Step 0 也找 `skillGroups`，和第 1 批一樣。
  - clean-checkpoints 在 Step 1 說 `items.yaml` 不是 step file 的那一句，照 template 移到 MUST FOLLOW。
  - 最後一個 step 寫進 run record 的那一句改成自己一項。
- c4 的中文版照 SKILL-tmp-tw.md 的譯法改；check_parity 0 failure，唯一的警告在 HEAD 就有。
- reformat-md 的 Step 0 前兩行也是舊寫法，表 4 沒抓到，和第 3 行一起照 template 改了。

**表 6：第 2 批的 commit**

| skill | commit | 改的行數 |
| --- | --- | --- |
| c4 | 301b48b | 4，中文版 3 處 |
| clean-checkpoints | 41ea85e | 5 |
| set-tag-status | d12e3d0 | 7 |
| reformat-md | be413be | 10 |

#### 第 3 批

- check-rsdc 的 SKILL.md 與中文版已經由別的 session commit，使用者決定把它併進這一批；它的 README 仍有別的 session 的改動，本 task 不動。
- 使用者的決定：
  - 中文版照 SKILL-tmp-tw.md 的譯法改，再跑 check_parity。
  - Step 0 讀 config.yaml 的那一段，整段照 template 的形狀改，表 4 沒抓到的舊寫法也一起改；skill 自己的 key 與說明留著。
  - check-rsdc 是 STE 檔，改完跑 check_ste.py。
  - check-rsdc 說「the last step removes the data of the other step」的那一句，換成 template 的「the first step erases the data of the other steps when it runs again」與它的例子。
  - 檢查範圍和第 2 批一樣，README 也不動。
- ask-note 整份只用 `-`，沒有 `—`，所以表 4 第 19、29、50、62 行只差破折號的地方沒有改。
- chinese、check-md-deps、ask-note 的 Purpose 與「must not be scripted」那一條，留給 [[Task 24]]。
- 每份的 check_parity 都是 0 failure；有警告的只有 check-rsdc，那個警告在 HEAD 就有。
  check-rsdc 的 check_ste.py 是 PASS，和 HEAD 相同。

**表 7：第 3 批的 commit**

| skill | commit | 中文版 |
| --- | --- | --- |
| ask-note | 7d79815 | 沒有 |
| chinese | dc7328f | 一起改 |
| check-md-deps | 90cf54e | 一起改 |
| compile-skill | 9b5c6ff | 一起改 |
| check-rsdc | 1ad052e | 一起改 |

#### 第 4 批

- gen-skill 的 SKILL.md 與中文版有別的 session 還沒 commit 的改動，使用者決定照第 6 項往後排；這一批先做 asd-ste 與 check-skill。
- 做法和第 3 批一樣，另外有這些決定：
  - check-skill 的 README 要求的 scan_skill.py 沒有跑，因為它要一個 Run Number，也會寫進 checkpoints。
  - check-skill 共用句子裡的 Run Number、Run record 拿掉粗體，照 template。
  - asd-ste 的 Run record 定義照 template 的語序，保留它自己加的「and how the run ended」。
  - asd-ste 的 Step 0 保留「if it is there」，以及沒有 config.yaml 時怎麼做的那一行。
- asd-ste 的 `run step N` 定義下面「It runs **only** that step, …」那一句拿掉了，MUST FOLLOW 的 Honor 那一項已經說了同一件事。
- chinese 與 compile-skill 的中文版，`run step N` 的譯法改成和 SKILL-tmp-tw.md 相同，和 asd-ste 一致。

**表 8：第 4 批的 commit**

| skill | commit | 中文版 |
| --- | --- | --- |
| asd-ste | 5c623d4 | 一起改 |
| check-skill | 45b4edb | 一起改 |
| chinese、compile-skill | 01fb388 | 只改中文版的一個譯法 |

#### 第 5 批

- 做法和第 3、4 批一樣，另外有這些決定：
  - 現在就做，不等 [[Task 132.4]]：這次只換共用句子，和 132.4 要加的 step 不重疊。
  - gen-rsdc-skill 的兩個 `../../rules/` 連結照 template 改成 `{skillGroups.common}/rules/`，Follow 改成 Obey；Step 10 裡同一個連結也一起改。
  - gen-rsdc-skill 的 Honour 只把標籤改成 Honor，後面的內容是它自己的。
  - 「including a partial one such as `run step 9`」照 template 改，例子拿掉。
  - SKILL.mermaid.html 不重畫：Dataflow 沒有變，那一節也留給 [[Task 24]]。
- gen-rsdc-app 裡另一個寫成 `skill-groups/common/` 的 run-data-rules 連結，也一起改成 `{skillGroups.common}`。
- 兩份的 check_parity 都是 0 failure；gen-rsdc-app 的警告在 HEAD 就有。

**表 9：第 5 批的 commit**

| skill | commit | 中文版 |
| --- | --- | --- |
| gen-rsdc-app | 5f168b0 | 一起改 |
| gen-rsdc-skill | 4ae6230 | 一起改 |

#### 第 6 批

- 做法和前幾批一樣，另外有這些決定：
  - imp-app 現在就改，不等 [[Task 132.4]]，理由和第 5 批相同。
  - imp-app 的 6 行、imp-home 的 4 行「Add this step to the run record, … because it is the last step of …」改成自己一項，句尾保留。
  - 改 gen-imp-app 之前先查 check_owner_skill.py：它只檢查 owner skill 的結構（frontmatter、章節、placeholder），不比對共用句子，所以不必改。
  - gen-skill 的 SKILL.md 與中文版還有別的 session 沒 commit 的改動，繼續等；Task 70 維持進行中。
- 同一個 skill 裡沒被表 4 抓到、但寫法相同的句子也一起改了：imp-home 另外 3 個「Append and display … section」，imp-app 用 inline code 寫的 report-md-rules 那一句，以及三份 skill 裡其他寫成 `skill-groups/common/` 的 run-data-rules 連結。
- imp-app 與 imp-home 的 check_parity 都是 0 failure；新出現的警告是「link target」這個普通詞，中文版譯成「連結目標」是對的。

**表 10：第 6 批的 commit**

| skill | commit | 中文版 |
| --- | --- | --- |
| imp-app | 9922f07 | 一起改 |
| imp-home | 659c41c | 一起改 |
| gen-imp-app | 0ae1b2f | 沒有 |

#### gen-skill

- gen-skill 的 SKILL.md 與中文版原本有 [[Task 135]] 的改動沒有 commit，2026-11-18 由 [[Task 128]] 的 commit `33ea0be` 一起 commit 之後才做。
- 使用者的決定：
  - gen-skill 自己不寫 step file，所以 run-data-rules 那一句只列 Run Number、run record 與 Working Dir 是對的；表 4 第 78 行把它算成「少了 the step files」是誤判，這一行不改，表 4 也不改。
  - TERMINOLOGY 只改表 4 列的幾項；Run record、Temp Dir、Checkpoint Dir 寫成路徑，是 gen-skill 自己的寫法，保留。
  - Step 0 照 template 的形狀改，保留它對 skills 根目錄與「Never hardcode」的說明。
  - 結束前顯示路徑的那一段改成 template 的分項，只有 run record 一個路徑。
  - 檢查和前幾批一樣：check_parity 0 failure，reformat_md.py 沒有改動；/check-skill gen-skill 與 /gen-skill 的試寫沒有跑。

**表 11：gen-skill 的 commit**

| skill | commit | 中文版 |
| --- | --- | --- |
| gen-skill | c4aefa1 | 一起改 |

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 2026-11-17 使用者決定分 6 批，見表 12；每個 skill 一個 commit，SKILL-tw.md 照 chinese skill 在同一個 commit 跟著改。
- ✅ Step 2 - 照新 template 改這些 SKILL.md 的句子，placeholder 的位置換成各 skill 自己的值；Honour 標籤改成 Honor。
- ✅ Step 3 - 改每個 skill 之前，先讀它的 README.md（有的話）與 [skill-writing.md](../skill-groups/common/rules/skill-writing.md)，照 README 的 When the Skill Is Changed 改，並跑它列出的檢查；中文版照 chinese skill 跟著改。
- ✅ Step 4 - 清單在 2026-11-16 照 commit `51007b8` 的 template 重列過，見「受影響的句子：重列」；做每一批之前，再拿那時的 template 對一次，並算各檔的行號。
- ✅ Step 5 - 換成 template 的句子時，保留 skill 自己的項目、key、路徑與句尾。
- ✅ Step 6 - 別的 session 還沒 commit 的 SKILL.md，等它 commit 之後再做，排到後面。
- ✅ Step 7 - 第 1 批先改 add-tags，使用者看過 diff 之後，再照同樣的改法做其餘 6 份。

**表 12：分批**

| 批 | skill | 行數 |
| --- | --- | --- |
| 1 | add-tags、add-tags-note、del-tags、write-note、write-note-new-files、write-note-tags、write-topic | 39 |
| 2 | c4、check-rsdc、clean-checkpoints、set-tag-status、reformat-md | 31 |
| 3 | chinese、check-md-deps、compile-skill、ask-note | 63 |
| 4 | asd-ste、check-skill、gen-skill | 59 |
| 5 | gen-rsdc-app、gen-rsdc-skill | 38 |
| 6 | imp-app、imp-home、gen-imp-app | 94 |

## 5. 驗證

- 每對中英對照的 `check_parity.py` 0 failure，`diff_md.py --verify` PASS。
- check-skill 掃描所有 skill，沒有新的 issue；這原本是 [[Task 32]]「template 的後續」的驗證。
- 2026-11-18 結案時：每一份有中文版的 skill，check_parity 都是 0 failure；每一份改過的檔，reformat_md.py 都沒有改動；check-rsdc 的 check_ste.py 是 PASS。
  使用者決定不跑 `diff_md.py --verify` 與 check-skill，所以上面兩項沒有做。

## 6. 知識

### 適合寫成新 topic

- **標題**：找出照 template 抄的過時共用句子
  **內容**：template 改版之後，已經寫好的 skill 不會跟著改，而 check-skill 只比對標題，所以抓不到舊句子。
  拿 git 裡 template 的每一個舊版，找出 skill 中和舊版一字不差、而現在的 template 沒有的行；再用 difflib 的相似度 0.75 以上，找出只換了幾個字的行。
  兩種比對都要做：只比對現在的 template，會漏掉別的 task 改過幾個字的句子；只比對舊版，會漏掉字很少的行，例如「Parse it for:」。
  比對出來的相似句子，還要分成舊寫法、skill 照自己需要改寫的句子，以及只是剛好像的句子，這一步要人判斷。
  **出處**：本 task 的「受影響的句子：重列」。

### 適合併進現有 topic

—

### 不算知識

- 表 4 有誤判也有漏抓：gen-skill 的 run-data-rules 那一行不是舊寫法；reformat-md 的 Step 0 前兩行、imp-home 另外 3 個「Append and display」沒有被抓到，都在各批改的時候補上。
- 跨天之後 scratchpad 會被清掉，比對用的 script 要重建。
- 本 task 的表號原本依建立的先後編，不是依在檔案中的位置；[[Task 158.4]] 改成依在檔案中的位置。

## 7. 日誌

### 2026-10-19

#### 當天摘要

- 建立
  - 建立。

#### 當天成果

- 狀態：尚未開始——2026-10-19 記下：SKILL-tmp 換成 STE 版之後，本 workspace 有 29 份 SKILL.md 還留著照舊範本抄的共用句子。

### 2026-10-30

#### 當天摘要

- 跟上 Task 78 刪掉的 skill
  - [[Task 78]] 刪除了 report-my-chats 與 write-note-chat：各項清單拿掉它們、份數跟著減少，只列了 report-my-chats 的兩項（舊第 125 行、舊第 143 行）整行刪掉；Status 的 28 份改成 26 份；Honour 標籤那一項拿掉指向 report-my-chats 第 165 行的一句。
  - [[Task 78]] 刪除了 mail-inline skill：「舊第 36 行」與「舊第 79 行」兩項的清單拿掉它，份數由 29、25 改成 28、24；Status 的 29 份也改成 28 份。

#### 當天成果

- 狀態：尚未開始——2026-10-19 記下：SKILL-tmp 換成 STE 版之後，本 workspace 有 26 份 SKILL.md 還留著照舊範本抄的共用句子。

### 2026-11-02

#### 當天摘要

- 改連結
  - 連結的目標路徑從 `../.github/` 改成 `../skill-groups/`，字句沒有改（[[Task 97.7]]）。

#### 當天成果

- 狀態：尚未開始——2026-10-19 記下：SKILL-tmp 換成 STE 版之後，本 workspace 有 26 份 SKILL.md 還留著照舊範本抄的共用句子。

### 2026-11-16

#### 當天摘要

- 重列清單
  - 照 commit `51007b8` 的 template 重列清單：「3. 過程」加上「受影響的句子（2026-11-16）」與表 3、表 4，「2. 結論」加上表 2；Status 改成進行中，「4. 要做的」第 4 項與「6. 與其他 task 的關係」跟著改。

#### 當天成果

- 狀態：尚未開始——2026-10-19 記下：SKILL-tmp 換成 STE 版之後，本 workspace 有 26 份 SKILL.md 還留著照舊範本抄的共用句子。

### 2026-11-17

#### 當天摘要

- 分批
  - 使用者決定分 6 批：「4. 要做的」第 1 項改寫，加上第 5 到第 7 項與表 12。
- 改第 1 到第 3 批
  - 第 1 批的 7 份改好並各自 commit：「3. 過程」加上「第 1 批（2026-11-17）」與表 5，Status 跟著改。
  - 第 2 批的 c4、clean-checkpoints、set-tag-status、reformat-md 改好並各自 commit，check-rsdc 往後排：「3. 過程」加上「第 2 批（2026-11-17）」與表 6，Status 跟著改。
  - 第 3 批的 ask-note、chinese、check-md-deps、compile-skill，以及併進來的 check-rsdc 改好並各自 commit：「3. 過程」加上「第 3 批（2026-11-17）」與表 7，Status 跟著改。
- 改第 4 到第 6 批
  - 第 4 批的 asd-ste、check-skill 改好並各自 commit，gen-skill 往後排：「3. 過程」加上「第 4 批（2026-11-17）」與表 8，Status 跟著改。
  - 第 5 批的 gen-rsdc-app、gen-rsdc-skill 改好並各自 commit：「3. 過程」加上「第 5 批（2026-11-17）」與表 9，Status 跟著改。
  - 第 6 批的 imp-app、imp-home、gen-imp-app 改好並各自 commit：「3. 過程」加上「第 6 批（2026-11-17）」與表 10，Status 跟著改。

#### 當天成果

- 狀態：進行中——6 批的 23 份都改好了，只剩 gen-skill 等別的 session commit 之後再改。

### 2026-11-18

#### 當天摘要

- 改 gen-skill
  - gen-skill 改好並 commit：「3. 過程」加上「gen-skill（2026-11-18）」與表 11。
- 結案
  - 結案：Status 改成完成，「2. 結論」加上三項與表 1，「5. 驗證」記下跑了與沒跑的檢查，「7. 知識」寫了三節。

#### 當天成果

- 狀態：完成——24 份 SKILL.md 的共用句子都換成 template 的寫法，每份一個 commit；check-skill 沒有跑。

### 2026-11-27

#### 當天摘要

- 改格式
  - 表號照表格在檔案中的位置重編，內文引用的表號跟著改（[[Task 158.4]]）。
  - 「不算知識」裡說明表號的那一句，改成表號已照位置重編（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——24 份 SKILL.md 的共用句子都換成 template 的寫法，每份一個 commit；check-skill 沒有跑。
