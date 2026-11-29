# Chore Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-18`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：digit、hook、hyphen、icon、letter、lowercase、private。

這些規則說明怎麼寫一個 workspace 的 chore、怎麼做 chore，以及怎麼維護它們的摘要表。
chore 是每次它的條件成立就要做的工作。
因此，chore 不會完成，但可以停用。
會完成的工作是 task，[task-rules.md](task-rules.md) 說明怎麼寫它。
建立、修改或停用一個 chore 時，把這件事記成 task。

## Files

- **每個 workspace 把它的 chore 放在根目錄的 `chores/` 目錄，一個 chore 一個檔案。**
  檔名是 chore 的名稱加上 `.md`，例如 `keep-english.md`。
  在檔案裡寫明何時要做、怎麼做這個 chore。
  這樣，任何 session 都能照著做。
  只做別的 agency 的 chore 的 workspace，可以沒有 `chores/`。
  `chores/` 裡不放程式或目錄，因為 chore 沒有自己的程式。
- **摘要表在 workspace 根目錄的 `dashboard/chore-summary.md`，不在 `chores/`。**
  它有開頭說明、表格、圖示的說明，以及執行紀錄。
  先讀這張表，找出該做的 chore。
  再只開那個 chore。
- **workspace 也可以把摘要表放在別的檔案，例如它的 vault。**
  這時在 `config.yaml` 設 `choreSummary`。
  chore 所在的 vault 的根目錄不是 workspace 的根目錄時，也設 `vaultDir`。
  `AGENTS.md` 會用這個值寫出路徑與檢查的指令。
- **chore 做的是在做它的那個 workspace 的檔案上的工作。**
  一個 workspace 用了某個 agency 的 skill group，就可以做那個 agency 的 chore。
  workspace 不做用了它的 skill group 的那些 workspace 的 chore。
- **每個 chore 檔都用繁體中文寫。**
  [tw-keep-english.md](../references/tw-keep-english.md) 列出的每個 term 都留英文，和 TW twin 一樣。
  chore 檔沒有 TW twin。
  章名與 Status 行的狀態字是中文，`check_chores.py` 照原樣讀它們。
  [check_chores.md](../scripts/check_chores.md) 的規則 19 與 20 檢查這些用字與檔名。
  `<!-- keep-english: off -->` 與 `<!-- keep-english: ok -->` 的用法，照 [task-rules.md](task-rules.md) 對 task 檔的說法。

## Names

- **chore 的名稱由小寫字母、數字與連字號組成，以字母開頭。**
  例如 `keep-english`。
- **一個 workspace 看得到的 chore 之中，沒有兩個同名。**
  一個 workspace 看得到自己的 chore，以及它 `config.yaml` 的 `agencies` 裡每個 agency 的 chore。
  所以在一個 workspace 裡，一個名稱只指一個 chore。
  兩個 Forge 可以各有一個同名的 chore，因為一個 Forge 看不到另一個 Forge 的 chore。
  例如每個 Forge 都可以有自己的 `publish-forge`。
- **chore 可以改名。**
  做這件事的 task 同時改每個連到這個 chore 的連結與它的執行紀錄。
- **停用的 chore，檔案留在 `chores/`，它的名稱不再用。**
  名稱再用一次，以它為前綴的 commit 就會指到兩個 chore。

## Links

- **連到本 workspace 的 chore 或 task 時用 wikilink，例如 `[[keep-english]]` 或 `[[Task 52]]`。**
- **連到 repository 裡的程式、skill、規則或文件時用 Markdown 連結。**
  路徑從 chore 檔所在的目錄算起。
  這類檔案常常同名，例如 `SKILL.md` 與 `README.md`，wikilink 會指到錯的檔案。
- **提到別的 agency 的 chore 時，寫成文字的名稱，例如 `keep-english`。**
  提到別的 workspace 的 task 時，寫成文字 `Task N @ <workspace>`。
  不要寫成連結。
  wikilink 只在它的 workspace 的 vault 裡找檔案。
  兩個 repository 不並排時，連到另一個 repository 的 Markdown 連結就會斷。
- **摘要表裡的連結不要寫別名，例如 `[[name|text]]`。**
  表格用 `|` 分欄。

## A Chore of a Different Agency

- **要做別的 agency 的 chore，就在本 workspace 的摘要表加它的一列。**
  Chore 欄寫成文字的名稱，不寫成連結。
  Title 與何時要做和那個 agency 的 chore 檔一樣。
  Started 是本 workspace 開始做這個 chore 的日期。
  Status 是這個 chore 在本 workspace 的狀態。
- **`config.yaml` 的 `agencies` 給出每個 agency 的根目錄，只要本 workspace 做那個 agency 的 chore。**
  例如 `agencies:` 裡的一行 `SkillsGestalt: ~/Library/CloudStorage/Dropbox/2-Areas-I/SkillsGestalt`。
  `check_chores.py` 在 `{agencies.<agency>}/chores/<name>.md` 找到那個 chore 檔。
- **不做別的 agency 的 private chore。**
  它的檔案有一行 `**Private**`，見 The Chore File 一節。
- **一個 chore 若有不只一個 workspace 在做，它的檔案不寫任何一個 workspace 自己的值。**
  skill group 裡的路徑寫成 `{skillGroups.common}`。
  每個 workspace 在自己的根目錄、對自己的檔做這個 chore，報告、執行紀錄與 commit 都留在自己那裡。

## The Chore File

chore 檔的格式如下：

```
# <name> - 標題

**Status**：<使用中|暫停|停用>——<一行結論>
**Started**：yyyy-mm-dd，<為什麼建立>
**When**：<何時要做，一行>
**Private**：<只有哪個 agency 做，為什麼；不是 private 就不寫這一行>

## 1. 目的
## 2. 何時要做
## 3. 怎麼做
## 4. 驗證
## 5. 與其他 task、chore 的關係
```

- **五個 `##` 章依序編號 1 到 5，章名就是這些。**
  沒有內容的章，寫 `—`。
  不要拿掉這一章。
- **在 `2. 何時要做` 裡，寫出開始這個 chore 的條件。**
  也寫出怎麼看出條件成立了，例如一個指令的輸出。
- **在 `3. 怎麼做` 裡，寫出要跑的指令與 step，以及結果怎麼 commit。**
- **chore 沒有自己的程式。**
  它的 step 使用 skill，或 skill group 裡的程式。
  程式的路徑用 `{skillGroups.X}` 寫，例如 `{skillGroups.common}/scripts/audit_keep_english.py`。
  skill 說明怎麼做這件工作，chore 說明什麼時候做，並記下每一次的執行。
  所以每個程式只在一個地方，每個 agency 都找得到。
- **private chore 在 When 行後面有一行 `**Private**`。**
  只有擁有這個 chore 的 agency 做它。
  它的程式可以寫那個 agency 的值，但和所有程式一樣放在 skill group 裡。
- **chore 若要在 `checkpoints/` 放檔，放在 `checkpoints/chores/<name>`。**
  `<name>` 是 chore 的名稱。
  所以每個做這個 chore 的 workspace 都用同一個路徑。
- **chore 檔不放執行紀錄。**
  每個 workspace 把這個 chore 的執行記在自己的摘要表，見 The Summary Table 一節。
- **照 [md-style.md](md-style.md) 寫。**

## The Summary Table

- **各列照 Started 日期排，新的在前。**
  兩列的日期相同時，照名稱排。
- **欄位是 Chore、Started、Title、何時要做、上次執行與 Status。**
  - 何時要做：照抄 chore 檔的 When 行。
  - 上次執行：這個 chore 的執行紀錄裡最新的日期；還沒做過就寫 `—`。
- **圖例下面的 `## 執行紀錄` 一節放執行紀錄。**
  做過的每個 chore 有一個 `### <name>` section，順序和表格一樣。
  裡面每做過一天，就寫一個 `#### yyyy-mm-dd` section。
  這個 section 記錄那一天做了什麼、結果，以及 commit。
  新的日期放在前面，日期不早於那一列的 Started。
  同一天再做這個 chore，就補在那一天的 section。
- **每做一次 chore，就同時改它的執行紀錄與上次執行。**
- **chore 的狀態改變時，改它自己的 Status 行與表中的圖示。**
  狀態圖示是：🔁 使用中、⏸️ 暫停、⏹️ 停用。
  表下方的圖例列出它們。

## Commits

- **用 [commit_own.py](../scripts/commit_own.py) commit。**
  它只 commit 你的改動，別的 session 同時改同一些檔案時也一樣。
  [commit_own.md](../scripts/commit_own.md) 寫出它的規則。
- **`pre-commit` 與 `commit-msg` 這兩個 git hook 檢查每個 commit。**
  它們執行 `hooks.py`。
  例如，chore 每次執行的 commit，主旨以 `chore <name>: ` 開頭。
  hook 擋下 commit 時，它的訊息寫出怎麼改。
- **建立、修改或停用 chore 的 commit 屬於一個 task，主旨以 `task N: ` 開頭。**

## Check

commit 改到 chore 檔或摘要時，`pre-commit` hook 會執行 `check_chores.py`，如 hook 的規則 11 所說。
[check_chores.md](../scripts/check_chores.md) 寫出 `check_chores.py` 的規則，每個問題的訊息都說明怎麼改。
要在 commit 之前檢查，就從 workspace 的根目錄執行這個指令。
`AGENTS.md` 寫出代換好 workspace 路徑的指令。

```bash
python {skillGroups.common}/scripts/check_chores.py --summary dashboard/chore-summary.md --chores-dir chores --vault .
```
