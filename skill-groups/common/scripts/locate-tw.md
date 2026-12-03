# Locate Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-29`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-29`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：agency、chore、digit、hook、hyphen、letter、lowercase、private、rule doc、rule script、skill group。

這些規則說明 `locate.py` 怎麼從名稱找出 skill 的 `SKILL.md`，或 chore 的檔。
`locate.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在改規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_locate.py`：它照本檔的例子檢查 script。
請求給出 skill 或 chore 的名稱時，`AGENTS.md` 叫你執行 `locate.py`。

script 印出一行：`skill <group> <path>` 或 `chore <agency> <path>`。
本 workspace 的 chore，`<agency>` 是 `this`。
名稱對上不只一個檔時，script 停下，如 rule 6 所說。
workspace 裡的路徑從它的根目錄開始，其他的路徑是完整路徑。
有 `--json` 時，script 印出一個 JSON 物件，不印這幾行。
script 不寫任何檔。

每條規則寫出編號、規則、原因、例外、結果與例子。
script 停下時，寫出規則的編號，以及接下來怎麼做。
script 找到名稱時結束碼是 0，找不到時是 1。
指令或 `config.yaml` 有問題，以及名稱對上不只一個 skill 或 chore 時，是 2。

## 1. The Name Is a Name, Not a Path

- **規則**：名稱只有小寫字母、數字與連字號，以字母或數字開頭。
- **原因**：skill 的名稱是它的目錄名稱，chore 的名稱是它的檔名拿掉 `.md`。
  路徑可能指到不是 skill 也不是 chore 的檔。
- **例外**：無。
- **結果**：FAIL，結束碼是 2。
- **對**：`python locate.py chinese`。
- **錯**：`python locate.py skills/chinese`。
- **訊息**：`[FAIL] rule 1: "skills/chinese" is not a name: give the name of a skill or a chore, with lowercase letters, digits and hyphens, not a path`。

## 2. The Workspace Has a config.yaml with skillGroups

- **規則**：script 找出 workspace 的根目錄：從目前的目錄往上，最近一個有帶 `skillGroups` 的 `config.yaml` 的目錄。
  有 `--root` 時，script 不做這個搜尋。
- **原因**：`skillGroups` 給出 skill 的目錄，根目錄給出 `chores/`。
- **例外**：無。
- **結果**：FAIL，結束碼是 2。
- **對**：你在 workspace 的 `tasks/` 裡執行 script，根目錄有 `config.yaml`。
- **錯**：你在不屬於任何 workspace 的目錄裡執行 script。
- **訊息**：`[FAIL] rule 2: no config.yaml with skillGroups in /tmp or in a directory above it: run the script in a workspace, or give --root`。

## 3. A Skill Is in the Skill Group That Has It

- **規則**：script 檢查 `skillGroups` 的每個 skill group。
  有 `skills/<name>/SKILL.md` 的那個 skill group 就有這個 skill。
- **原因**：`AGENTS.md` 說每個 skill 都在 `skillGroups` 的某個 skill group 裡，你讀 script 給出的那個 `SKILL.md`。
  沒有 `SKILL.md` 的目錄不是 skill。
- **例外**：兩個 skill group 都有這個 skill 時，rule 6 讓 script 停下。
- **結果**：`skill` 那一行。
- **對**：`skill common skill-groups/common/skills/chinese/SKILL.md`。
- **錯**：`skills/empty/` 沒有 `SKILL.md`，script 卻把它當成 skill。
- **訊息**：無，因為這條規則給的是結果，不是問題。

## 4. A Chore of This Workspace Is in chores/

- **規則**：workspace 根目錄的 `chores/<name>.md` 是本 workspace 的 chore。
- **原因**：`chore-rules.md` 把 workspace 的 chore 放在它根目錄的 `chores/`。
- **例外**：無。
- **結果**：`chore this` 那一行。
- **對**：`chore this chores/keep-english.md`。
- **錯**：本 workspace 有 `chores/<name>.md`，script 卻沒有給出它。
- **訊息**：無，因為這條規則給的是結果，不是問題。

## 5. A Chore of an Agency Is One That This Workspace Does

- **規則**：script 也檢查 `config.yaml` 的 `agencies` 裡的每個 agency。
  agency 的 chore 符合下面三個條件：
  - 那個 agency 有 `chores/<name>.md`。
  - 那個檔沒有 `**Private**：` 這一行。
  - 本 workspace 的 chore 摘要表有一列以文字寫出 `<name>`。
- **原因**：Forge 會做 SkillsGestalt 的一些 chore，它的摘要表以文字列寫出每一個。
  private 的 chore 只屬於它的 agency。
  hook 的規則 1 對這種 chore 的 commit 用同樣的條件。
- **例外**：chore 摘要表由 `config.yaml` 的 `choreSummary` 給出，或是 `dashboard/chore-summary.md`。
- **結果**：`chore <agency>` 那一行。
- **對**：在 Forge 裡，`chore SkillsGestalt <path of SkillsGestalt>/chores/follow-gestalt.md`。
- **錯**：在 Forge 裡，script 給出 SkillsGestalt 私有的 `publish-gestalt`。
- **訊息**：無，因為這條規則給的是結果，不是問題。

## 6. A Name Is One Skill or One Chore

- **規則**：rule 3 到 5 找到這個名稱不只一次時，script 停下。
  兩個 skill、一個 skill 與一個 chore、兩個 chore 都不能同名。
- **原因**：給出名稱的請求，必須只指一個 skill 或一個 chore。
  名稱對上兩個檔時，你不知道請求要的是哪一個檔。
  照檔的順序選一個，可能做到錯的那一個。
- **例外**：無。
- **結果**：FAIL，結束碼是 2，並列出有這個名稱的每個檔。
- **對**：skill `clean-checkpoints` 與 chore `checkpoints-cleanup` 各有自己的名稱。
- **錯**：一個 skill 與一個 chore 都叫 `clean-checkpoints`，script 給出其中一個。
- **訊息**：`[FAIL] rule 6: both is the name of more than one skill or chore: skill common skill-groups/common/skills/both/SKILL.md, chore this chores/both.md: give each one a name of its own`。

## 7. A Name That Is No Skill and No Chore Stops the Script

- **規則**：規則 3 到 5 都找不到這個名稱時，script 停下。
- **原因**：請求給的不是 skill 也不是 chore，你必須告訴使用者。
- **例外**：無。
- **結果**：FAIL，結束碼是 1。
- **對**：`python locate.py chinese` 給出 `skill` 那一行。
- **錯**：`python locate.py no-such` 在標準輸出沒有任何一行。
- **訊息**：`[FAIL] rule 7: no-such is not a skill of a skill group of skillGroups, and not a chore of this workspace or of an agency that this workspace does: tell the user, and stop`。
