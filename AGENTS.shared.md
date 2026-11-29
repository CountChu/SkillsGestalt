> Technical words: hook, horizontal rule, publish, reply, snapshot, subagent.

## Settings of This Agency

When a change in the `common` skill group can make work for a Forge, add an entry to [CHANGES.md](skill-groups/common/CHANGES.md).
When it makes no work for a Forge, write the line `No Forge change: <cause>` in the commit message.
Rule 3 of the hooks examines it at a commit.
Each Forge does the chore [follow-gestalt](chores/follow-gestalt.md) for these entries.

## Test Apps

When a subagent tests a skill that makes an app, for example `imp-app`, it makes the app in `experiment/<name of the app>`.
The `experiment/` directory is in git, and a snapshot of [publish-gestalt](chores/publish-gestalt.md) also contains it.
Keep only the newest test app of each skill.
When a test makes a new app, remove the app that a test of the same skill made before.

When a skill can commit, the subagent does not let it commit.
The session that started the subagent commits the app, with the prefix of its task.

## Branches

The commits before 2026-10-30 are in the tag `archive/master`.
The commits before each subsequent release are in `archive/<branch>-<yymmdd>`, for example `archive/m1-261030`.
A day can have more than one release or pull.
Then more tags keep the commits of that day, for example `archive/devbox-261113-1` and `archive/devbox-261113-pull`.
To find a hash that a document refers to, look in all these tags.

To publish, follow the steps of [publish-gestalt](chores/publish-gestalt.md).
