# Forge Template

`setup_forge.py` copies these files to the root of a Forge, as [forge-setup.md](../../references/forge-setup.md) tells.
It does not write over a file that is already there.

| File | Goes to | In git |
| --- | --- | --- |
| `gitignore-tmp` | its lines are added to `.gitignore`, `publish-keywords.local.txt` among them | yes |
| `gitattributes-tmp` | its lines are added to `.gitattributes`: text files are LF, and batch files and `skill-groups/external/` stay as they are | yes |
| `claude-settings.json` | `.claude/settings.json` | yes |
| `Task-1-tmp.md` | `tasks/Task 1.md`, with `{DATE}` replaced | yes |
| `task-summary-tmp.md` | `dashboard/task-summary.md`, with `{DATE}` replaced | yes |
| `chore-summary-tmp.md` | `dashboard/chore-summary.md`, with `{ROWS}` replaced by the row of keep-english, and with `--remote` the rows of the three chores below | yes |
| `chores/install-forge-tmp.md`, `chores/publish-forge-tmp.md`, `chores/pull-forge-tmp.md` | `chores/install-forge.md`, `chores/publish-forge.md`, `chores/pull-forge.md`, with `{FORGE}` and `{DATE}` replaced; only with `--remote` | yes |
| `obsidian/` | `.obsidian/`: the root of the Forge is an Obsidian vault | yes, but not `.obsidian/workspace.json` |
| `vscode-settings.json` | `.vscode/settings.json` | no |
| `code-workspace-tmp.json` | `<Forge>.code-workspace`, with `{GESTALT_PATH}` replaced by the path from the Forge to SkillsGestalt | no |

`gitattributes-tmp` has the lines of the `.gitattributes` of SkillsGestalt (Task 187): when you change one of the two, change the other.

The folder is `obsidian/`, not `.obsidian/`, because the `.gitignore` of SkillsGestalt does not keep `.obsidian/`.

## Theme and Plugin

The vault uses a theme and a plugin of other authors.
They are copied as they are, with no change, and each folder has its license.

| Folder | Name | Version | Author | License | Source |
| --- | --- | --- | --- | --- | --- |
| `obsidian/themes/GitHub Theme/` | GitHub Theme | 1.1.7 | krios2146 | MIT | <https://github.com/krios2146/obsidian-theme-github> |
| `obsidian/plugins/unhide/` | Unhide | 3.1.0 | polyipseity | AGPL-3.0 | <https://github.com/polyipseity/obsidian-unhide> |

`main.js` of Unhide is the built file of its release; its source code is at the source above.
To use a newer version, copy the files of the release from a vault that has it, and change the version in this table.
