# Task 24 - 把其餘 skill 改成 SKILL.md 與 README.md 的新格式

**Status**：
- 完成——18 個 skill 都改成新格式（其中 5 個已封存），表 2 的 46 個 entry 都已處理，四項驗證通過

**Goal**：
- `common` 的每個 skill 都是 SKILL.md 與 README.md 的新格式：
  - 有一份照 [README-tmp.md](../skill-groups/common/templates/README-tmp.md) 寫的 README.md，有 SKILL-tw.md 的也有 README-tw.md。
  - SKILL.md 沒有 Dataflow、Steps at a Glance、Purpose 與 scripted-versus-not 這些 run 不需要的內容。
  - 每個 skill 都跑過 check-skill 的六個 check，格式類的 entry 已套用。
- gen-imp-app 與 gen-rsdc-skill 產生的 skill 是新格式：
  - gen-imp-app 寫的 owner skill 有照 README-tmp.md 寫的 README pair。
  - gen-rsdc-skill 把 Dataflow 寫進目標 skill 的 README.md，`check_rsdc.py` 跟著改。
- check-skill 留下的每個 entry 都由使用者決定並處理。

**Raised**：
- 2026-10-11，[[Task 22]] 決定 check-skill 一律要求新格式時，其餘 skill 都還是舊格式。

**Depends on**：
- [[Task 22]]
- [[Task 32]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 54]] - 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill | 它依賴本 task：其餘 skill 改成新格式之後，才建立 Chore 3。 |
| [[Task 66]] - README 的共用句子換成 STE template 的寫法 | 同一件事的另一半：它改已有的 asd-ste、check-skill、gen-skill 三份 README，本 task 為其餘 skill 寫新的 README；兩者改的檔不重疊。 |
| [[Task 136.1]] - imp-app 加 doc 指令，update 改成只改程式 | imp-app 還沒有 README.md，它的 check-skill run 261118.16 的 1.5 交給本 task 補。 |
| [[Task 143]] - 決定 skill README 的 Dataflow 怎麼寫，並檢查 README-tmp | 它改了 README-tmp.md 的 Dataflow，並改了本 task 已寫的 12 份 README 的一句、重新記錄；剩下的 skill 照新的 README-tmp.md 寫。 |

## 1. 背景

- [[Task 22]] 讓 template、gen-skill 與 check-skill 跟上 README.md 的拆分。
- check-skill 要求每個 skill 都有一份以 [README-tmp.md](../skill-groups/common/templates/README-tmp.md) 寫成的 README.md（判準 1.2），而 SKILL.md 裡留著 Dataflow、Steps at a Glance 或 Purpose 的，也是 issue（判準 1.11）。
- 規則見 [skill-writing.md](../skill-groups/common/rules/skill-writing.md)；拆分的範例是 asd-ste、gen-skill、check-skill、c4、check-rsdc 與 compile-skill 的 README.md。
- 本 task 原本等 [[Task 32]] 把 README-tmp.md 換成 STE 版，讓 README.md 直接照 STE template 寫，免得寫完再改一次；[[Task 32]] 與 [[Task 22]] 都已完成。

## 2. 結論

- 18 個 skill 都做完，見表 1；每個都新寫 README.md，拿掉 SKILL.md 裡 run 不需要的內容，跑 check-skill 的六個 check，當場套用格式類的 entry。
- gen-imp-app 與 gen-rsdc-skill 的產生方式都已改，見表 3。
- 表 2 有 46 個 entry（之前寫成 47 是數錯），都已處理：add-tags、add-tags-note、del-tags、write-note-tags 與 set-tag-status 由 [[Task 148]] 封存，它們的 14 個不處理；write-note 與 write-note-new-files 的 4.1 交給 [[Task 149]]；write-topic 的 4.1 不改；其餘 29 個照使用者的決定改好，每個 skill 一個 commit。
- 做的時候看到的工具問題與兩個 skill 之間的不一致，見表 4；它們不在本 task 的範圍。
- 每個 skill 在 [CHANGES.md](../skill-groups/common/CHANGES.md) 記一筆。
- 表 1 的 commit 都只在本機的 m1，不在 server 上。

**表 1：18 個 skill 的進度**

| Skill | 中文版 | 狀態 | check-skill run | 已套用的 entry | commit |
| --- | --- | --- | --- | --- | --- |
| add-tags | 無 | ✅ 已封存 | 261118.5 | 1.1–1.4(a)、5.1、6.1 | 82b0c51、e9bc713 |
| add-tags-note | 無 | ✅ 已封存 | 261118.7 | 1.1–1.3 | d187b10 |
| del-tags | 無 | ✅ 已封存 | 261118.8 | 1.1–1.4(a)、5.1 | ff402b0 |
| write-note-tags | 無 | ✅ 已封存 | 261118.9 | 1.1–1.3(a) | 0c7b785 |
| set-tag-status | 無 | ✅ 已封存 | 261118.10 | 1.1、1.2(a)、6.1 | d174385 |
| write-note-new-files | 無 | ✅ | 261118.11 | 1.1–1.4(a)、2.1、5.1 | e4ac98e |
| write-note | 無 | ✅ | 261118.12 | 1.1–1.4(a)、5.1 | 4abaa0d |
| write-topic | 無 | ✅ | 261118.13 | 1.1、1.2 | ab2b5a0 |
| ask-note | 無 | ✅ | 261118.14 | 1.1–1.3 | 519563b |
| check-wiki-doc | 無 | ✅ | 261118.15 | 1.1、1.2、6.1(a) | 97b8daf、4408fc0、c2d24e2 |
| reformat-md | 無 | ✅ | 261118.17 | 1.1、2.1、6.1 | 32e5335 |
| gen-imp-app | 無 | ✅ | 261118.18、261118.19 | 全部（run 261118.19 只跑 check 1、4、6） | e9bec31、bd48ef3、855cd4e |
| check-md-deps | 有 | ✅ | 261119.3 | 1.1 | 5ee4888 |
| chinese | 有 | ✅ | 261119.6 | 1.1、1.2、6.1 | f9b3c05 |
| gen-rsdc-app | 有 | ✅ | 261119.7 | 1.1、6.1、6.2 | 2df79fb |
| gen-rsdc-skill | 有 | ✅ | 261119.10 | 1.1、1.2、6.1、6.2 | a1a8a44、8bb7dda |
| imp-app | 有 | ✅ | 261119.14 | 1.1 | c34df3e |
| imp-home | 有 | ✅ | 261119.13 | 1.1 | a43df62 |

**表 2：留給使用者決定的 entry**

| Skill | Entry | 嚴重度 | 內容 |
| --- | --- | --- | --- |
| add-tags | 3.1 | issue | description 沒提 Step 2 會改 build-log MD report 的列與 Updated field。——skill 已封存，不處理。 |
| add-tags | 4.1 | recommendation | Step 0 寫 `database/tags.yaml`，不寫 **Tag database**。——skill 已封存，不處理。 |
| add-tags | 4.2 | issue | **MD report** 沒有定義，Step 2 卻用到。——skill 已封存，不處理。 |
| add-tags | 4.3 | recommendation | Step 2 用 build-log MD file 稱呼 **Build-log MD report**。——skill 已封存，不處理。 |
| add-tags-note | 4.1 | recommendation | MUST FOLLOW 與 Step 2 寫 `database/tags.yaml`，不寫 **Tag database**。——skill 已封存，不處理。 |
| add-tags-note | 4.2 | recommendation | Step 1 把 **Daily note** 叫成 the note Markdown file，又給 **Referenced notes** 第二個定義。——skill 已封存，不處理。 |
| del-tags | 3.1 | issue | 同 add-tags 的 3.1。——skill 已封存，不處理。 |
| del-tags | 4.1 | recommendation | 同 add-tags 的 4.1。——skill 已封存，不處理。 |
| del-tags | 4.2 | issue | 同 add-tags 的 4.2。——skill 已封存，不處理。 |
| del-tags | 4.3 | recommendation | 同 add-tags 的 4.3。——skill 已封存，不處理。 |
| write-note-tags | 4.1 | recommendation | MUST FOLLOW 與 Step 0 寫 `database/tags.yaml`，不寫 **Tag database**。——skill 已封存，不處理。 |
| write-note-tags | 4.2 | recommendation | 三處用 note Markdown file 或 the file 稱呼 **Daily note**。——skill 已封存，不處理。 |
| set-tag-status | 3.1 | issue | description 沒提 Step 3 每次都寫 MD report。——skill 已封存，不處理。 |
| set-tag-status | 4.1 | recommendation | 六處寫 `database/tags.yaml`，不寫 **Tag database**。——skill 已封存，不處理。 |
| write-note-new-files | 4.1 | recommendation | 兩處寫 `database\tags.yaml`，不寫 **Tag database**。——處理：交給 [[Task 149]]，使用者決定拿掉 tag 功能。 |
| write-note | 3.1 | issue | description 沒提 Step 1 會連到 Azure DevOps 取標題，也沒提筆記已在時會加一個 section。——處理：description 補上筆記已在時加一個 section，以及連到 Azure DevOps 取標題。 |
| write-note | 4.1 | recommendation | 三處寫 `database/tags.yaml`，不寫 **Tag database**。——處理：交給 [[Task 149]]，使用者決定拿掉 tag 功能。 |
| write-topic | 2.1 | issue | MUST FOLLOW 的 topic file 連結用 `{vaultName}`，但 Step 0 沒有取得它。——處理：Step 0 也取得 `vaultName`，並替換它；README 的 Files Each Step Uses 跟著改。 |
| write-topic | 4.1 | recommendation | MUST FOLLOW 用了 **MD report**，SKILL.md 沒定義它。——處理：不改，那一句說的是它不是 MD report。 |
| ask-note | 4.1 | recommendation | MUST FOLLOW 說照 run-data-rules.md 處理 Working Dir，但本 skill 沒有 Working Dir。——處理：Obey 行拿掉 Working Dir。 |
| ask-note | 5.1 | issue | Step 2 的指令範例用 `\` 分隔路徑，在 bash 與 zsh 會壞掉。——處理：Step 2 的指令範例改用 `/`。 |
| check-wiki-doc | 2.1 | issue | Step 0 沒有像 template 那樣讀 config.yaml、取得 `wikiDir` 與 `skillGroups` 並替換 placeholder。——處理：Step 0 照 template 讀 config.yaml，取得 `wikiDir` 與 `skillGroups` 並替換 placeholder。 |
| check-wiki-doc | 2.2 | recommendation | 連到 run-data-rules.md 的連結寫死 `skill-groups/`。——處理：連結改用 `{skillGroups.common}`。 |
| check-wiki-doc | 3.1 | issue | description 沒提 Step 4 不經同意就寫回架構文件與 HTML 依賴圖。——處理：description 補上回報後不經同意寫回架構文件、檔頭與 HTML 依賴圖。 |
| check-wiki-doc | 5.1 | recommendation | Step 1 要 agent 用 `find` 掃 wikiDir，Windows 的 `find` 是另一個指令。——處理：Step 1 改成在 `wikiDir` 底下依檔名搜尋，不指定 `find`。 |
| reformat-md | 3.1 | issue | description 說「Reformat a user-specified Markdown file」，但 skill 從不改那個檔，只寫 `#v1` copy。——處理：description 改成寫出 `#v1` copy、從不改原檔。 |
| reformat-md | 4.1 | recommendation | 四處以檔名 md-style.md 稱呼 **MD style rules**。——處理：四處改稱 **MD style rules**，連結目標不變。 |
| reformat-md | 5.1 | recommendation | 指令用 `python3` 與 `grep`，Windows 通常沒有。——處理：指令改用 Step 0 找到的 `{python}`，grep 改成說要搜尋的五個 pattern。 |
| check-md-deps | 4.1 | recommendation | MUST FOLLOW 用了 **Working Dir**，但本 skill 沒有 Working Dir。——處理：Obey 行拿掉 Working Dir。 |
| check-md-deps | 5.1 | issue | 三個指令範例用 `\` 分隔路徑，在 bash 與 zsh 會壞掉；SKILL-tw.md 的同三行也一樣。——處理：三個指令範例改用 `/`，SKILL-tw.md 一起改。 |
| chinese | 4.1 | recommendation | MUST FOLLOW 說照 run-data-rules.md 處理 Working Dir，但本 skill 沒有 Working Dir。——處理：Obey 行拿掉 Working Dir。 |
| chinese | 4.2 | recommendation | the twin 是 **TW twin** 的另一個名字，同一節又有 template 的 twin。——處理：同一段也提到 template twin 或 baseline twin 的兩處改成 TW twin。 |
| chinese | 5.1 | issue | 四個指令範例用 `\` 分隔路徑，在 bash 與 zsh 會壞掉；SKILL-tw.md 的同四行也一樣。——處理：四個指令範例改用 `/`，SKILL-tw.md 一起改。 |
| gen-rsdc-app | 4.1 | issue | Step 1、Step 4 與兩條 glossary 重述 c4 skill 與 chinese skill 做什麼。——處理：glossary 只說 c4 與 chinese skill 交回什麼，Step 1 與 Step 4 的子項只留本 skill 要的結果與轉交問題。 |
| gen-rsdc-app | 4.2 | recommendation | **mountable handler** 只在 glossary 裡用到。——處理：Step 3 讀原始碼的清單改稱 **mountable handler**（`app.js`）。 |
| gen-rsdc-app | 5.1 | recommendation | handoff file 只給 `kill <pid>` 這個停 server 的指令，Windows 沒有它。——處理：handoff file 補上 Windows 的 `Stop-Process -Id <pid>`。 |
| gen-rsdc-skill | 2.1 | recommendation | Step 10 連到 DFD.md 的連結寫死 `skill-groups/common/`。——處理：Step 10 連到 DFD.md 的連結改用 `{skillGroups.common}`。 |
| gen-rsdc-skill | 2.2 | recommendation | skill 目錄裡有一份帶本機絕對路徑、不在 git 裡的 `SKILL.mermaid.html`。——處理：`SKILL.mermaid.html` 移到垃圾桶。 |
| gen-rsdc-skill | 4.1 | issue | Step 5 與 glossary 的 **c4 skill** 重述 c4 skill 做什麼，同 gen-rsdc-app 的 4.1。——處理：glossary 的 **c4 skill** 只說它交回什麼，Step 5 的子項只留本 skill 要的結果與轉交問題。 |
| gen-rsdc-skill | 4.2 | recommendation | **Answers** 只在 glossary 裡用到。——處理：Step 4、Step 8 與 Step 10 用上 **Answers**。 |
| gen-rsdc-skill | 5.1 | recommendation | MD report 只給 `kill <pid>`，同 gen-rsdc-app 的 5.1。——處理：MD report 補上 Windows 的 `Stop-Process -Id <pid>`。 |
| imp-home | 2.1 | recommendation | CONFIGURATION 連到 seed documents 的連結寫死 `skill-groups/common/`。——處理：兩個連結改用 `{skillGroups.common}`。 |
| imp-home | 3.1 | issue | gen 可能執行 c4 skill，留下 Structurizr local 在跑；description 與 MUST FOLLOW 的「不啟動別的東西」都沒說。——處理：description 補上 gen 會留下 c4 skill 的 Structurizr local，並精簡到 1013 字元；MUST FOLLOW 補上這個例外。 |
| imp-home | 4.1 | recommendation | Step 3 寫 `app.config.json`，不寫 **app config**。——處理：Step 3 改稱 **app config**。 |
| imp-home | 5.1 | issue | 三個指令範例用 `\` 分隔路徑，在 bash 與 zsh 會壞掉；SKILL-tw.md 的同三行也一樣。——處理：三個指令改用 `/`，SKILL-tw.md 一起改。 |
| imp-home | 5.2 | recommendation | `test_hub.js` 執行前會刪掉 Working Dir 裡的 `test-hub/`。——處理：Step 3 說明同一次執行重跑會重寫 `test-hub\`，不改程式。 |

**表 3：產生 skill 的方式**

| Skill | 改了什麼 | commit |
| --- | --- | --- |
| gen-imp-app | Step 3 照 README-tmp.md 寫 owner skill 的 README pair，`# Prompts` 放最後；owner skill 的 SKILL.md 不再有 `# Dataflow` 與 step purpose；`check_owner_skill.py` 多了第 7 項，檢查 README pair，也認得 `{X}` 形式的 placeholder | bd48ef3 |
| gen-rsdc-skill | Step 10 把 Dataflow 寫進目標 skill 的 README.md（glossary 多了 **Skill README** 與 **README twin**），目標 skill 沒有 README.md 時照 README-tmp.md 寫一份，把 SKILL.md 裡該放在 README 的內容搬過去；`check_rsdc.py --skill` 讀 README.md 的 `## Dataflow`，SKILL.md 還有 `# Dataflow` 是 `[FAIL]` | 8bb7dda |

**表 4：留下的問題**

| 問題 | 在哪裡 | 處理 |
| --- | --- | --- |
| mermaid 標籤的 `&quot;` 與 `&amp;` 沒被還原，heading 有雙引號或 `&` 的 step 被誤報成沒畫 | check-skill 的 `scan_skill.py` | 不在本 task 的範圍，記在「不算知識」 |
| 不認中文 glossary 的「——」，讀不到任何 term | check-skill 的 `scan_skill.py` | 同上 |
| term 標籤含 inline code 時，不認它的複數形 | check-skill 的 `scan_skill.py` | 同上 |
| SKILL.md 裡 scripted-versus-not 的句子不算該放在 README 的內容 | check-skill 的 `scan_skill.py` | 同上 |
| add-tags-note 只認 Markdown 連結，write-note-new-files 的 `Note:` 行優先寫 wikilink | add-tags-note 與 write-note-new-files | 同上；要處理的話另開 task |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ `common` 的每個 skill 有沒有 README.md，SKILL.md 有沒有 run 不需要的內容。
- ✅ 已有 README 的 skill 有沒有舊 template 的句子。
- ✅ gen-rsdc-skill 與 gen-imp-app 產生的 skill 是什麼格式。
- ✅ 其他群組有沒有 skill。

### 收集的資料

**第一次掃描（`scan_skill.py`，`common` 的 30 個 skill）**

- 有 README.md 的只有 asd-ste、gen-skill 與 check-skill；其餘 27 個在 check 1 都會有一項 issue。
- SKILL.md 仍有 Dataflow、Steps at a Glance、Purpose 行或介紹 Purpose 那一段的，共 8 個（括號內是行數）：ask-note（6）、check-md-deps（7）、chinese（8）、compile-skill（6）、gen-rsdc-app（5）、gen-rsdc-skill（14）、imp-app（8）、imp-home（6）。
- 之後 [[Task 78]] 刪除了 report-my-chats 與 write-note-chat。

**開始前重掃（`common` 的 25 個 skill）**

- 有 README.md 的共 7 個：asd-ste、c4、check-rsdc、check-skill、clean-checkpoints、compile-skill、gen-skill；其中只有 clean-checkpoints 沒有 README-tw.md。
- 後來寫的 c4、check-rsdc、clean-checkpoints 與 compile-skill，都沒有舊 template（commit `3f62423` 的 README-tmp.md）獨有的句子；同樣比對，asd-ste、check-skill 與 gen-skill 各有 14–18 行，由 [[Task 66]] 處理。
- 還沒有 README.md 的共 18 個：表 1 的 18 個 skill。
- SKILL.md 仍有 `# Dataflow`、`# Steps at a Glance` 或 step 的 Purpose 的剩 7 個（括號內是 grep 數到的行數）：ask-note（6）、check-md-deps（7）、chinese（8）、gen-rsdc-app（6）、gen-rsdc-skill（14）、imp-app（8）、imp-home（6）。
- 其他群組只有 `external`，裡面沒有 skill。

**產生 skill 的兩個 skill**

- gen-rsdc-skill：[[Task 22]] 只把它的 Step 8 改成照 README template 的 `## Dataflow` 畫，它仍把 `# Dataflow` 寫進目標 skill 的 SKILL.md；它的 SKILL.md 要求寫 `# Dataflow` 的那一行查過仍在。
  應改為寫進目標 skill 的 README.md，`check_rsdc.py` 檢查 skill 之 Dataflow 的部分也要跟著改。
- gen-imp-app：Step 3 從 SKILL template 寫出 owner skill，每個 step 的開頭帶 step purpose，沒有寫 Step Purposes；已改，見表 3。

### 要問使用者的問題

- ✅ 先做哪些 skill？
- ✅ 其他群組的 skill 是否一起做？
- ✅ 每個 skill 怎麼做、怎麼檢查、怎麼 commit？
- ✅ gen-rsdc-skill 與 gen-imp-app 的產生方式什麼時候改？
- ✅ 每個做完的 skill 各自的問題（名稱、關係、要不要套用 entry）。
- ✅ check-md-deps 的做法。
- ✅ chinese 的做法。
- ✅ gen-rsdc-app 的做法。
- ✅ gen-rsdc-skill 的做法。
- ✅ imp-home 的做法。
- ✅ imp-app 的做法。
- ✅ 表 2 的 32 個 entry 各要怎麼處理（另 14 個屬於已封存的 skill，不處理）。

### 使用者的回答

**整個 task 的做法**

- 先做一個小的 skill（add-tags）把做法跑通，使用者看過再做其他的；之後照使用者每次指定的 skill 做。
- 每個 skill 照 gen-skill 的 Step 5 寫 README.md，拿掉 SKILL.md 裡該放在 README.md 的內容。
- 改完跑 check-skill 的六個 check，只當場套用格式類的 entry（check 1 與 check 6），其他記進本 task 等使用者決定；使用者事先指定的例外照指定的做。
- 每個 skill 一個 commit，每個 skill 在 CHANGES.md 記一筆。
- gen-rsdc-skill 與 gen-imp-app 的產生方式，輪到這兩個 skill 時一起改。
- 進度記在結論的表。
- 其他群組現在沒有 skill，這一條用不到。

**做完的 skill 各自的決定**

- add-tags：**Tagged files** 改名 **Target files**（1.4(a)）；5.1（`Get-Date`）套用，改成只說時間的格式。
- del-tags：照 add-tags 的做法，5.1 套用、1.4 選 (a)；兩份 README 的 When the Skill Is Changed 互相列出。
- write-note-tags：**Note file** 照 add-tags-note 改名 **Daily note**；Step 2 與 Step 3 依序改同一個 record；When the Skill Is Changed 列出 write-note 與 add-tags-note，add-tags-note 的 README 也反過來列出本 skill。
- set-tag-status：**Tags file** 改名 **Tag database**；MUST FOLLOW 明說沒有 `run step N` selector；MD report 畫成 Step 3 讀寫的 record；When the Skill Is Changed 列出讀 tags.yaml 的 4 個 skill，那 4 份 README 不改。
- write-note-new-files：三段 PowerShell（5.1）套用；**Note file** 改名 **Daily note**；MUST FOLLOW 重寫的 skill-writing.md 兩條規則刪掉；寫死 `skill-groups/` 的連結改成 `{skillGroups.common}`；When the Skill Is Changed 列出 write-note 與 add-tags-note，add-tags-note 的 README 也反過來列出本 skill。
- write-note：四段 PowerShell 套用；**Note file** 改名 **Daily note**；MUST FOLLOW 重寫的兩條規則刪掉；`# Translation Rules` 保留在尾端；When the Skill Is Changed 一行列出讀寫每日筆記的 3 個 skill，那 3 份 README 不改；Step 1 的 heading 不改。
- write-topic：MUST FOLLOW 明說沒有 `run step N` selector；`# Output Language Rules` 保留在尾端；`# CONFIGURATION` 的兩行只留路徑；When the Skill Is Changed 列出 task-rules.md。
- ask-note：5 行 Purpose 與介紹它的段落照原意搬到 README，scripted-versus-not 的粗體句搬到 Files Each Step Uses；MUST FOLLOW 重寫的兩條規則與 term **no forward-reference** 刪掉；glossary 的「 - 」報出才改，但沒有準則判它，所以沒改。
- check-wiki-doc：SKILL.md 的結構對齊 template、內文保留中文，step 的 heading 用英文；參數段的範例成為 Prompt 1，其餘搬進 Step 0；結構改動與 README 分兩個 commit；README 用英文；6.1 選 (a)，只在 README 圖例說明 HTML 依賴圖的兩個 writer。
- reformat-md：Prompt 1 換成 `/reformat-md` 加路徑；四個寫死 `skill-groups/` 的連結改成 `{skillGroups.common}`；`python3` 記進本 task；When the Skill Is Changed 以 ⇄ 列出 md-style.md 與 `test_reformat.py`，用到兩支 script 的其他 skill 用一行說明；1.2（`test_reformat.py` 沒在 SKILL.md 提到）不改。
- gen-imp-app：三行「No script for this step」、MUST FOLLOW 重寫的兩條規則與 term no forward-reference 刪掉；Step 3 照 README-tmp 寫 owner skill 的 README，`# Prompts` 放最後；`check_owner_skill.py` 加兩項檢查，並改認 `{X}` 形式的 placeholder；分兩個 commit；已產生的 owner skill 不自動改，在 CHANGES.md 說明；之後 3.1、4.1、5.1、6.1 都套用（description 換掉句尾那段、Step 3 用 **app config keys**、兩個指令範例改用 `/`、Step 1 在 app dir 已在時先問）。

**check-md-deps 的決定**

- `# Dataflow`、`# Steps at a Glance`、介紹 Purpose 的段落、4 行 Purpose 與 scripted-versus-not 的粗體句照原意搬到 README，SKILL.md 刪掉；Steps at a Glance 的表併進 Files Each Step Uses。
- SKILL.md 標題下記錄 check-wiki-doc 的 header quote 搬到 README 的 header quote，SKILL.md 與 SKILL-tw.md 拿掉。
- **report format** 指的 check-wiki-doc「4. 回報」已改名，改指「Step 4 - Report the Results」，SKILL.md 與 twin 一起改，讀過變更後重新記錄。
- MUST FOLLOW 重寫的兩條規則與 term no forward-reference 刪掉。
- README-tw.md 由 chinese skill 整份翻，SKILL-tw.md 只翻改過的地方；chinese skill 問 commit 時答先不要，最後全部一個 commit。

**chinese 的決定**

- `# Dataflow` 的圖照原樣搬到 README，圖下的說明改用 README-tmp.md 的寫法。
- `# Steps at a Glance`、介紹 Purpose 的段落、5 行 Purpose、scripted-versus-not 的粗體句與 Step 2 的「No script for this step」照 check-md-deps 的做法搬到 README，SKILL.md 與 SKILL-tw.md 刪掉。
- MUST FOLLOW 重寫 skill-writing.md 的兩條規則與 term no forward-reference 刪掉。
- 改完後讀過變更，在記錄 chinese/SKILL.md 的 14 份 README（7 個 skill 的 README pair）重新記錄它，放在同一個 commit。
- SKILL pair、README pair、14 份重新記錄、本 task 與 CHANGES.md 一個 commit。

**gen-rsdc-app 的決定**

- `# Dataflow` 的圖照原樣搬到 README，圖下的說明改用 README-tmp.md 的寫法，拿掉圖中沒有的虛線那一句。
- `# Steps at a Glance` 的表併進 Files Each Step Uses，SKILL.md 與 SKILL-tw.md 刪掉。
- Step 3 的粗體句「No script derives the design」的理由併進 README 的 scripted-versus-not 粗體句，SKILL.md 與 SKILL-tw.md 刪掉。
- MUST FOLLOW 重寫 skill-writing.md 的兩條規則與 term no forward-reference 刪掉。
- README 的 header quote 除了六個固定檔，也記錄 c4/SKILL.md、chinese/SKILL.md、depends_on.py 與 check_rsdc.py。
- 讀過變更後，在 gen-imp-app 的 README.md 重新記錄 gen-rsdc-app/SKILL.md；全部一個 commit。

**gen-rsdc-skill 的決定**

- `# Dataflow` 的圖照原樣搬到 README，圖下的說明改用 README-tmp.md 的寫法，拿掉 template 的指示與圖中沒有的虛線那一句；`# Steps at a Glance` 的表併進 Files Each Step Uses。
- MUST FOLLOW 重寫 skill-writing.md 的兩條規則與 term no forward-reference 刪掉。
- SKILL.md 的 `> [[SkillCompiler-RSDC]]` 原本決定留下；它引用的 §2.4 隨 Dataflow 搬到 README 後成了 NOTHING_CITED，改為搬到 README 的 header quote，以 `--cited` 記錄。
- README 的 header quote 除了 README-tmp 的固定檔，也記錄 c4/SKILL.md、check_rsdc.py、depends_on.py 與 scan_source.py。
- Step 10 改把 Dataflow 寫進目標 skill 的 README.md；目標 skill 沒有 README.md 時，Step 10 照 README-tmp.md 寫一份，把 SKILL.md 裡該放在 README 的內容搬過去。
- `check_rsdc.py --skill` 讀 SKILL.md 旁 README.md 的 `## Dataflow`；SKILL.md 還有 `# Dataflow` 是 `[FAIL]`；沒有 README 的 Dataflow 是 `[WARN]`。
- 分兩個 commit：先是本 skill 自己的新格式，再是 Step 10 與 `check_rsdc.py`。

**imp-home 的決定**

- SKILL.md 沒有 `# Dataflow`：照 Step 0–4 的文字、README-tmp.md 與 DFD.md 新畫一張，五個 command 的路線在同一張圖裡。
- Workflow 開頭「The command routes the run」與「No command both writes and serves」兩段留在 SKILL.md，只刪「Naming those steps here is routing, not a forward-reference」那一句。
- 介紹 Purpose 的段落、5 行 Purpose、scripted-versus-not 的粗體句與 Step 2、Step 3 的「No script for this step」搬到 README，SKILL.md 與 SKILL-tw.md 刪掉；Step 4 說兩半的那一句是指示，留下。
- MUST FOLLOW 重寫 skill-writing.md 的規則與 term no forward-reference 刪掉。
- README 的 header quote 除了 README-tmp 的固定檔，也記錄 c4/SKILL.md。
- `references/c4/workspace.json` 不在 git 裡，不動；全部一個 commit。

**imp-app 的決定**

- SKILL.md 沒有 `# Dataflow`：照 Step 0–7 的文字新畫一張，七個 command 的路線在同一張圖裡。
- Workflow 開頭「The command routes the run」與「No command both changes the app and judges it」兩段留在 SKILL.md。
- 介紹 Purpose 的段落、8 行 Purpose、scripted-versus-not 的粗體句與 Step 1、2、3、5 的「No script for this step」搬到 README，SKILL.md 與 SKILL-tw.md 刪掉；Step 7 的粗體句「Writing the documents is judgement; …」是同一類，一起併進 README；Step 4 說兩半的那一句留下。
- README 的 header quote 除了 README-tmp 的固定檔，也記錄 c4/SKILL.md、gen-rsdc-app/SKILL.md 與 check_rsdc.py。
- [[Task 136.1]] 交來的 run 261118.16 的 1.5（後來的 1.2）由本 step 做完，在 Task 136.1 的日誌加一行；全部一個 commit。

**表 2 的決定（Step 19）**

- 使用者看過每一類的原文之後，照類別決定 32 個 entry：
  - write-note 與 write-note-new-files 的 4.1：不改成 **Tag database**，改為拿掉兩個 skill 的 tag 功能，開 [[Task 149]] 之後再做。
  - write-topic 的 4.1：不改。
  - 其餘 29 個照 check-skill 的 Best option 改：別的名字改回定義的名字（chinese 只改容易混淆的 the twin）、description 補上漏掉的動作（imp-home 的 MUST FOLLOW 也加上例外）、Obey 行拿掉 Working Dir、指令範例改用 `/`、連結改用 `{skillGroups.common}`、Step 0 補上設定、glossary 與 step 不再重述 c4 與 chinese、兩個 term 在 step 用上、平台指令改成說動作或補上 Windows 的寫法、刪掉 `SKILL.mermaid.html`、imp-home 的 Step 3 說明 `test-hub/` 會被覆蓋。
- 每個 skill 一個 commit，有中文版的一起改。

## 4. 要做的

每個 skill 的 step 都照同一個做法：照 gen-skill 的 Step 5 寫 README.md（有 SKILL-tw.md 的由 chinese skill 寫 README-tw.md），拿掉 SKILL.md 中 run 不需要的內容；跑 check-skill 的六個 check，當場套用 check 1 與 check 6 的 entry，其他記進表 2；跑 md-style、`depends_on.py check` 與 check_tasks；在 CHANGES.md 記一筆、一個 commit；結果記在表 1 與日誌。

- ✅ Step 1 - add-tags
- ✅ Step 2 - add-tags-note
- ✅ Step 3 - del-tags
- ✅ Step 4 - write-note-tags
- ✅ Step 5 - set-tag-status
- ✅ Step 6 - write-note-new-files
- ✅ Step 7 - write-note
- ✅ Step 8 - write-topic
- ✅ Step 9 - ask-note
- ✅ Step 10 - check-wiki-doc
- ✅ Step 11 - reformat-md
- ✅ Step 12 - gen-imp-app，連同 Step 3 產生 owner skill 的方式與 `check_owner_skill.py`
- ✅ Step 13 - check-md-deps，照「check-md-deps 的決定」做；README-tw.md 與 SKILL-tw.md 由 chinese skill 寫，`check_parity.py` 是 0 failure
- ✅ Step 14 - chinese，照「chinese 的決定」做；README-tw.md 與 SKILL-tw.md 由 chinese skill 寫，`check_parity.py` 是 0 failure
- ✅ Step 15 - gen-rsdc-app，照「gen-rsdc-app 的決定」做；README-tw.md 與 SKILL-tw.md 由 chinese skill 寫，`check_parity.py` 是 0 failure
- ✅ Step 16 - gen-rsdc-skill，連同它把 Dataflow 寫進目標 skill 的 README.md，與 `check_rsdc.py` 檢查 skill 之 Dataflow 的部分：做之前先問它的問題
- ✅ Step 17 - imp-app，連同 [[Task 136.1]] 交來的 run 261118.16 的 1.5：做之前先問它的問題
- ✅ Step 18 - imp-home，照「imp-home 的決定」做；README-tw.md 與 SKILL-tw.md 由 chinese skill 寫，`check_parity.py` 是 0 failure
- ✅ Step 19 - 使用者決定表 2 的每個 entry，照決定改 SKILL.md（有 twin 的一起改），每個 skill 一個 commit，表 2 記下每個的處理
- ✅ Step 20 - 做「5. 驗證」的四項檢查，結果寫在各項之後

## 5. 驗證

- 表 1 的 18 個 skill 都有 README.md，有 SKILL-tw.md 的也有 README-tw.md；`scan_skill.py` 對每個 skill 的 `readme_content_in_skill_md` 都是空的。
  - 結果（2026-11-19）：通過。
    `common` 的 13 個以 `scan_skill.py`（run number 261119.17）掃過：都有 README.md，有中文版的 6 個都有 README-tw.md，README 的必要標題都在；`readme_content_in_skill_md` 只在 gen-imp-app 找到一句，那是它寫 owner skill 時的指示，判準 1.11 不算。
    封存的 5 個不在 `skillGroups` 裡，直接看檔：都有 README.md，SKILL.md 沒有 Dataflow、Steps at a Glance 與 Purpose 行。
- 每份 README.md 的 `depends_on.py check` 都是 UNCHANGED。
  - 結果（2026-11-19）：`common` 的 20 個 skill 的每一份 README.md 與 README-tw.md 都是 UNCHANGED。
    封存的 5 份是 MISSING：[[Task 148]] 搬到 `skill-groups/archived` 之後，`../../references/…` 這類相對連結指到不存在的位置；使用者決定不改，搬回 skill group 時連結就會再對，`skill-groups/archived/README.md` 也說要再用時搬回去並跑 check-skill。
- 有 twin 的 skill，SKILL.md 與 README.md 各自的 `check_parity.py` 都是 0 failure。
  - 結果（2026-11-19）：通過。
    check-md-deps、chinese、gen-rsdc-app、gen-rsdc-skill、imp-app 與 imp-home 的 SKILL pair 與 README pair 都是 0 failure；gen-rsdc-app、imp-app 與 imp-home 的 SKILL pair 各有 1、5、4 個 warning，都是一般用語的 the app、run、target 等，改之前就有。
- 每個 skill 的 check-skill 留下的 entry 都有使用者的決定，表 2 記下了處理。
  - 結果（2026-11-19）：通過。
    表 2 的 46 個 entry 每一列都記了處理：14 個封存、2 個交給 [[Task 149]]、1 個不改、29 個已改。

## 6. 知識

### 適合寫成新 topic

- 標題：Mermaid 標籤裡的雙引號與 & 符號
  - 內容：flowchart 的節點標籤用雙引號包起來時，標籤裡的雙引號要寫成 `#quot;` 或 `&quot;`，`&` 可以寫成 `&amp;`；讀 mermaid 原始碼、拿標籤和別的文字比對的程式，要先把這些 entity 還原，否則比不到。
  - 來源：本 task 的 check-skill run 261118.11 與 261118.17，step 名稱 `Write the "New Notes" Section` 與 `Verify & Report` 被 scanner 誤報成沒畫。

### 適合併進現有 topic

—

### 不算知識

- 表 4 的四個 `scan_skill.py` 問題是 check-skill 的工具問題，要由別的 task 修。
- add-tags-note 與 write-note-new-files 對 `Note:` 行的連結形式不一致，要由別的 task 處理。
- `check_owner_skill.py` 是 CRLF 換行，改它時要保留 CRLF。

## 7. 日誌

### 2026-10-11

#### 當天摘要

- 提出
  - [[Task 22]] 決定 check-skill 一律要求新格式，其餘 skill 都還是舊格式。
  - 以 `scan_skill.py` 掃 `common` 的 30 個 skill，記下現況。

#### 當天成果

- 狀態：尚未開始——其餘 skill 都還是舊格式。
- common 的 30 個 skill 的現況記在本檔。

### 2026-10-12

#### 當天摘要

- 等 Task 32
  - 決定等 [[Task 32]] 完成再做，README.md 直接照 STE template 寫。

#### 當天成果

- 狀態：尚未開始——等 [[Task 32]] 完成再做。
- 決定：等 [[Task 32]] 完成再做，README.md 照 STE template 寫。

### 2026-10-16

#### 當天摘要

- 重排
  - 依 `tasks/CLAUDE.md` 的格式重排成六章，內容沒有改。

#### 當天成果

- 狀態：尚未開始——Task 22 讓 check-skill 一律要求新格式之後，其餘 skill 都還是舊格式。
- 本檔重排成六章。

### 2026-10-18

#### 當天摘要

- Task 54 與連結
  - [[Task 54]] 依賴本 task，關係一章加上它。
  - 連到已刪除的 `tasks/CLAUDE.md` 的連結改成 inline code（[[Task 62.1]]）。

#### 當天成果

- 狀態：尚未開始——Task 22 讓 check-skill 一律要求新格式之後，其餘 skill 都還是舊格式。
- 關係一章有 [[Task 54]]。

### 2026-10-30

#### 當天摘要

- skill 清單
  - [[Task 78]] 刪除了 report-my-chats 與 write-note-chat：清單從 10 個改成 8 個。

#### 當天成果

- 狀態：尚未開始——Task 22 讓 check-skill 一律要求新格式之後，其餘 skill 都還是舊格式。
- 要改的清單是 8 個 skill。

### 2026-11-02

#### 當天摘要

- 連結路徑與 Task 93
  - 連結的目標路徑從 `../.github/` 改成 `../skill-groups/`（[[Task 97.7]]）。
  - [[Task 93]] 的 check-skill 報出 imp-home、gen-imp-app 與 chinese 沒有 README.md；imp-home 與 chinese 的 Purpose 還在 SKILL.md。

#### 當天成果

- 狀態：尚未開始——Task 22 讓 check-skill 一律要求新格式之後，其餘 skill 都還是舊格式。
- 連結路徑都是 `../skill-groups/`；imp-home、gen-imp-app 與 chinese 還沒有 README.md。

### 2026-11-17

#### 當天摘要

- 重掃
  - 重掃 `common` 的 25 個 skill：7 個已有 README.md，18 個還沒有，SKILL.md 留舊內容的剩 7 個。
  - 狀態仍是尚未開始；「要做的」兩項仍成立；Task 32 已完成。

#### 當天成果

- 狀態：尚未開始——2026-11-17 時 `common` 的 25 個 skill 有 7 個已有 README.md，其餘 18 個還是舊格式。
- 現況：`common` 的 25 個 skill 有 7 個已有 README.md，18 個還沒有。

### 2026-11-18

#### 當天摘要

- 開始前更新內容
  - 刪去「是否與 Task 14、Task 17 一起做」：[[Task 14]] 與 [[Task 17]] 都已完成。
  - 背景的範例加上 c4、check-rsdc 與 compile-skill。
- add-tags
  - 開始做，狀態改成進行中。
  - 新寫 README.md；SKILL.md 補上 `# DEDICATED TERMINOLOGY`、MUST FOLLOW 的兩項與 Prompt Example。
  - check-skill run 261118.5 的 1.1–1.4(a)、5.1 與 6.1 已套用；5.1 讓 Step 2 不再執行 `Get-Date`。
- add-tags-note
  - 新寫 README.md，When the Skill Is Changed 依使用者決定列出 write-note。
  - check-skill run 261118.7 的 1.1–1.3 已套用，4.1、4.2 留下。
- del-tags
  - README.md 照 add-tags 的寫，兩份 README 互相以 ⇄ 列出；Untagged files 改名 Target files。
  - check-skill run 261118.8 的 1.1–1.4(a) 與 5.1 已套用，其他 4 個 entry 留下。
- write-note-tags
  - 新寫 README.md，Daily note 畫成 Step 2 與 Step 3 依序修改的 record；Note file 改名 Daily note。
  - check-skill run 261118.9 的 1.1–1.3(a) 已套用，4.1、4.2 留下。
- set-tag-status
  - 新寫 README.md；Tags file 改名 Tag database，Step 3 改從 `step_2.yaml` 讀更新的 tag。
  - check-skill run 261118.10 的 1.1、1.2(a) 與 6.1 已套用，3.1、4.1 留下；6.1 補上 report 裡「更新的 tag」的來源。
- write-note-new-files
  - 新寫 README.md；Note file 改名 Daily note，Step 0 的 PowerShell 改成只說格式。
  - check-skill run 261118.11 的 1.1–1.4(a)、2.1 與 5.1 已套用，4.1 留下。
  - 看到 add-tags-note 只認 Markdown 連結，以及 `scan_skill.py` 不還原 `&quot;` 的 checker defect。
- write-note
  - 新寫 README.md，Azure DevOps 的標題畫成 external input；Step 0 的 PowerShell 改成只說格式。
  - check-skill run 261118.12 的 1.1–1.4(a) 與 5.1 已套用，3.1、4.1 留下。
- write-topic
  - 新寫 README.md，header quote 記錄 task-rules.md；MUST FOLLOW 明說沒有 `run step N` selector。
  - check-skill run 261118.13 的 1.1 與 1.2 已套用，2.1、4.1 留下。
- ask-note
  - 新寫 README.md；Purpose 與 scripted-versus-not 的粗體句搬到 README。
  - check-skill run 261118.14 的 1.1–1.3 已套用，4.1、5.1 留下。
  - checker defect：`readme_content_in_skill_md` 不認 SKILL.md 裡 scripted-versus-not 的粗體句。
- check-wiki-doc
  - commit `97b8daf` 先把 SKILL.md 的結構對齊 template，再新寫英文 README.md。
  - check-skill run 261118.15 的 1.1、1.2 與 6.1(a) 已套用，2.1、2.2、3.1、5.1 留下。
  - checker defect：`scan_skill.py` 不認中文 glossary 的「——」，讀不到任何 term。
- reformat-md
  - 新寫 README.md；Prompt 1 換成 `/reformat-md`，四個連結改用 `{skillGroups.common}`。
  - check-skill run 261118.17 的 1.1、2.1 與 6.1 已套用，3.1、4.1、5.1 留下。
  - checker defect：mermaid 標籤的 `&amp;` 沒被還原；term 標籤含 inline code 時，scanner 不認它的複數形。
- gen-imp-app 第一個 commit
  - 新寫 README.md；SKILL.md 刪掉三行「No script for this step」與 MUST FOLLOW 重寫的兩條規則。
  - check-skill run 261118.18 的 1.1–1.3 已套用，3.1、4.1、5.1、6.1 留下。
- gen-imp-app 第二個 commit
  - Step 3 不再要 owner skill 的 SKILL.md 畫 `# Dataflow`，第 8 小步改成 Write the README pair。
  - glossary 多了 **README pair**，`# CONFIGURATION` 多了 **README template**。
  - `check_owner_skill.py` 多了第 7 項，檢查 README pair；在暫存的 owner skill 上試過 PASS 與 FAIL 的情況。
  - check-skill run 261118.19 只跑 check 1、4、6，1.1 已套用。
- gen-imp-app 套用留下的 entry
  - 套用 run 261118.18 的 3.1、4.1、5.1、6.1：description、**app config keys**、路徑改用 `/`、app dir 已在時先停下來問。
- check-md-deps 的決定
  - 5 個決定記在過程，還沒開始改（用量到上限）。

#### 當天成果

- 狀態：進行中——2026-11-18 開始，一次改一個 skill；18 個 skill 已做完 12 個（add-tags、add-tags-note、del-tags、write-note-tags、set-tag-status、write-note-new-files、write-note、write-topic、ask-note、check-wiki-doc、reformat-md、gen-imp-app），見過程的「進度」。
- 12 個 skill 改成新格式：add-tags、add-tags-note、del-tags、write-note-tags、set-tag-status、write-note-new-files、write-note、write-topic、ask-note、check-wiki-doc、reformat-md 與 gen-imp-app。
- gen-imp-app 寫出的 owner skill 也有 README pair，`check_owner_skill.py` 檢查它。
- 各 skill 留下的 entry 記在過程的「進度」；check-md-deps 的 5 個決定記下，還沒改。
- commit `7b2f135` 到 `3fa7f52`，只在本地。

### 2026-11-19

#### 當天摘要

- 依 task-rules.md 改寫
  - 依新的 [task-rules.md](../skill-groups/common/rules/task-rules.md) 與 Task-tmp.md 改寫檔頭與各章，內容沒有改。
  - 舊的「過程」依性質分開：進度與留下的 entry 成為結論的表 1 至表 4，現況放「收集的資料」，決定放「使用者的回答」。
  - 「要做的」寫成 Step 1–20，一個 skill 一個 step；日誌改成由舊到新。
  - [[Task 143]] 已改了本 task 寫的 12 份 README 的一句，12 份的 `depends_on.py check` 都是 UNCHANGED。
- checker defect 改由 Task 145 修
  - `readme_content_in_skill_md` 不認 scripted-versus-not 粗體句的 checker defect，在 run 261118.20 又遇到，改由 [[Task 145]] 修。
- check-md-deps
  - 新寫 README.md，header quote 記錄 chinese/SKILL.md、check-wiki-doc/SKILL.md、`depends_on.py` 與 `diff_md.py`。
  - SKILL.md 拿掉該放在 README 的內容；**report format** 改指 check-wiki-doc 的 Step 4。
  - twin 由 chinese run 261119.49 與 261119.50 改。
  - check-skill run 261119.3 套用 1.1，4.1、5.1 記在表 2。
- chinese
  - 新寫 README.md，header quote 記錄 tw-keep-english.md 與 depends_on.py；SKILL.md 拿掉 119 行。
  - twin 由 chinese run 261119.52 與 261119.53 改。
  - check-skill run 261119.6 套用 1.1（description 改成 1021 字元）、1.2 與 6.1，4.1、4.2、5.1 記在表 2。
  - 記錄 chinese/SKILL.md 的 14 份 README 讀過變更後重新記錄。
- gen-rsdc-app
  - 新寫 README.md，header quote 記錄 c4/SKILL.md、chinese/SKILL.md、depends_on.py 與 check_rsdc.py；SKILL.md 拿掉 141 行。
  - twin 由 chinese run 261119.56 與 261119.57 改。
  - check-skill run 261119.7 套用 1.1、6.1 與 6.2，4.1、4.2、5.1 記在表 2。
  - 另一個 session 也用了 chinese run 261119.58；本 skill 改用 261119.60，並移除誤寫進它的 run record 的五個 step。
- gen-rsdc-skill 第一個 commit
  - 新寫 README.md；SKILL.md 拿掉 203 行與 header quote 的 `> [[SkillCompiler-RSDC]]`。
  - twin 由 chinese run 261119.64 與 261119.65 改。
  - check-skill run 261119.10 套用 1.1、1.2、6.1 與 6.2，2.1、2.2、4.1、4.2、5.1 記在表 2。
- gen-rsdc-skill 第二個 commit
  - Step 10 把 Dataflow 寫進目標 skill 的 README.md，沒有 README.md 時照 README-tmp.md 寫一份。
  - glossary 多了 **Skill README** 與 **README twin**；twin 由 chinese run 261119.70 與 261119.71 改。
  - `check_rsdc.py --skill` 讀 README.md 的 `## Dataflow`；在暫存目錄試過三種情況。
  - 「要做的」的 Step 16 做完。
- imp-home
  - 新寫 README.md，照 step 新畫一張 Dataflow（26 個節點、52 個箭頭）；SKILL.md 拿掉 26 行。
  - twin 由 chinese run 261119.74 與 261119.75 改。
  - check-skill run 261119.13 套用 1.1，2.1、3.1、4.1、5.1、5.2 記在表 2。
  - checker defect：`reads_of_later_writes` 誤報 Step 0 讀的 record；check 6 判為沒有問題。
- imp-app
  - 新寫 README.md，照 step 新畫一張 Dataflow（36 個節點、79 個箭頭）；SKILL.md 拿掉 31 行。
  - twin 由 chinese run 261119.77 與 261119.78 改。
  - check-skill run 261119.14 套用 1.1，README-tw.md 由 chinese run 261119.79 跟著改。
  - 「要做的」的 Step 14–18 都做完。
- 封存 5 個 tag skill
  - 使用者決定把 add-tags、add-tags-note、del-tags、write-note-tags 與 set-tag-status 搬到 `skill-groups/archived`，由 [[Task 148]] 做。
  - 表 2 它們的 14 個 entry 標成不處理；表 2 重數是 46 個 entry，之前的 47 是數錯。
- Step 19：決定表 2
  - 剩下的 32 個 entry 分成 12 類，逐類給使用者決定，決定記在規劃的「表 2 的決定」。
  - write-note 與 write-note-new-files 的 4.1 交給 [[Task 149]]，write-topic 的 4.1 不改。
- Step 19：write-topic
  - 2.1：Step 0 也取得 `vaultName` 並替換它，README 的 Files Each Step Uses 跟著改。
- Step 19：ask-note
  - 4.1：Obey 行只說 Run Number 與 run record；5.1：Step 2 的指令範例改用 `/`。
- Step 19：check-wiki-doc
  - 2.1：Step 0 照 template 讀 config.yaml 並替換 placeholder；2.2：連到 run-data-rules.md 的連結改用 `{skillGroups.common}`。
  - 3.1：description 補上寫回文件；5.1：Step 1 只說依檔名搜尋。
- Step 19：reformat-md
  - 3.1：description 改成在 Working Dir 寫出 `#v1` copy、從不改原檔；4.1：四處以 **MD style rules** 稱呼 md-style.md。
  - 5.1：Step 0 補上找 `{python}`，指令改用它，grep 改成說要搜尋的 pattern。
- Step 19：write-note
  - 3.1：description 補上筆記已在時加一個 section，以及從 Azure DevOps 取每個連結的標題；4.1 交給 [[Task 149]]。
- Step 19：check-md-deps
  - 4.1：Obey 行只說 Run Number 與 run record；5.1：三個指令範例改用 `/`。
  - SKILL-tw.md 由 chinese run 261119.81 跟著改。
- Step 19：chinese
  - 4.1：Obey 行只說 Run Number 與 run record；4.2：兩處改成 TW twin；5.1：四個指令範例改用 `/`。
  - SKILL-tw.md 由 chinese run 261119.84 跟著改；記錄 chinese/SKILL.md 的 22 份 README 讀過變更後重新記錄。
- Step 19：gen-rsdc-app
  - 4.1：glossary 的 **chinese skill** 與 **c4 skill** 只說它們交回什麼；4.2：Step 3 的清單用 **mountable handler**；5.1：handoff file 補上 `Stop-Process -Id <pid>`。
  - SKILL-tw.md 由 chinese run 261119.85 跟著改；imp-app 與 gen-imp-app 的 README 重新記錄 gen-rsdc-app/SKILL.md。
- Step 19：gen-rsdc-skill
  - 2.1：連到 DFD.md 的連結改用 `{skillGroups.common}`；2.2：`SKILL.mermaid.html` 移到垃圾桶。
  - 4.1：glossary 的 **c4 skill** 只說它交回什麼；4.2：以 **Answers** 稱呼使用者的回答；5.1：MD report 補上 `Stop-Process -Id <pid>`。
  - SKILL-tw.md 由 chinese run 261119.86 跟著改。
- Step 19：imp-home
  - 2.1：CONFIGURATION 的兩個連結改用 `{skillGroups.common}`；3.1：description 共 1013 字元，MUST FOLLOW 補上 Structurizr local 的例外。
  - 4.1：Step 3 改稱 **app config**；5.1：三個指令改用 `/`；5.2：Step 3 說明重跑會重寫 `test-hub\`。
  - SKILL-tw.md 由 chinese run 261119.87 跟著改。
- Step 19 完成
  - 表 2 的 46 個 entry：14 個封存、2 個交給 [[Task 149]]、1 個不改、29 個在 10 個 skill 改好。
  - check-wiki-doc、chinese 與 gen-rsdc-app 的 SKILL.md 被別的 README 記錄，那些 README 都重新記錄了。
- Step 20：驗證
  - 「5. 驗證」的四項都做了，結果寫在各項之後；只有封存的 5 份 README 的 header quote 是 MISSING，使用者決定不改。
  - 使用者決定把本 task 標成完成。

#### 當天成果

- 狀態：完成——18 個 skill 都改成新格式（其中 5 個已封存），表 2 的 46 個 entry 都已處理，四項驗證通過
- 其餘 6 個 skill 改成新格式：check-md-deps、chinese、gen-rsdc-app、gen-rsdc-skill、imp-home 與 imp-app；gen-rsdc-skill 會把 Dataflow 寫進目標 skill 的 README.md。
- 5 個 tag skill 封存（[[Task 148]]）。
- 表 2 的 46 個 entry：14 個封存、2 個交給 [[Task 149]]、1 個不改、29 個在 10 個 skill 改好。
- 四項驗證通過；只有封存的 5 份 README 的 header quote 是 MISSING，使用者決定不改。
- commit `fbd0a43` 到 `d0723bb`，只在本地。

### 2026-12-13

#### 當天摘要

- 改 Related 的標題
  - [[Task 54]] 的標題把 Chore 3 改成 chore recheck-skills，Related 表跟著改；意思沒有改。

#### 當天成果

- 狀態：完成——18 個 skill 都改成新格式（其中 5 個已封存），表 2 的 46 個 entry 都已處理，四項驗證通過
