# RSDC Check Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: bullet, byte-order mark, design pair, fence, flag, frontmatter, hash, index, mermaid, rule doc, rule script, suffix, twin.

These rules tell how `check_rsdc.py` examines an RSDC.
`check_rsdc.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_check_rsdc.py`: it examines the script against the examples of this file.

Each check of the script has a number, and this file gives each check.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
For each rule, the script gives one line: `[PASS]` with the rule, or a message.
A `[FAIL]` message tells the problem, and after a colon, how to correct it.
The last line gives the verdict.
A WARN does not change the exit status, and a FAIL makes it 1.

## 1. A Design Pair Has No Name That --forbid Gives

- **Rule**: When you give `--forbid NAME`, the English RSDC and, with `--tw`, its twin have no NAME.
  You can give `--forbid` more than one time.
  The script finds NAME as a full word, in capital letters and in small letters.
- **Cause**: An app RSDC tells about the app.
  It does not tell about the skill that wrote it, a skill that runs that skill, or a tool.
  When these change, the RSDC must stay correct.
  An RSDC that names the procedure that wrote it makes a circular definition, and then the RSDC is not the one source of the design.
- **Exceptions**:
  - The script examines only an app RSDC: the header quote of the RSDC names `RSDC-App-tmp`.
    For a different RSDC, it gives a WARN, and it does not examine the names.
  - The script does not examine a line in a fence, or a NAME in a path, for example `checkpoints/asd-ste/`.
  - Do not give the skill that owns the app to `--forbid`, for example `asd-ste` for `ReviewPage-RSDC.md`.
- **Result**: FAIL.
- **Correct**: `--forbid gen-rsdc-app`, and the RSDC has no `gen-rsdc-app`.
- **Incorrect**: `--forbid gen-rsdc-app`, and the twin has the line `由 gen-rsdc-app 寫出。`.
- **The message**: `[FAIL] rule 1: the design pair names gen-rsdc-app: remove each name, and tell what the app itself does`.

## 2. The RSDC Does Not Change before Step 5

- **Rule**: `--record-hash FILE` writes the SHA-256 hash of the English RSDC and, with `--tw`, of its twin into FILE.
  `--verify-hash FILE` calculates the hashes again, and compares them with FILE.
  Each one does no other check.
- **Cause**: The check-rsdc skill records the hashes in Step 1 and compares them in Step 4.
  Its steps before Step 5 do not change the RSDC or its twin, also not a space.
- **Exceptions**: Give `--record-hash` or `--verify-hash` with `--rsdc` and `--tw` only.
  With a different argument, the script stops with exit status 2.
- **Result**: FAIL for each file that changed after the record.
- **Correct**: Step 4 gives `--verify-hash`, and no file changed.
- **Incorrect**: A step adds a space to the twin before Step 5.
- **The message**: `[FAIL] rule 2: X-RSDC-tw.md changed after the record: undo each change, because the steps before Step 5 do not change the checked RSDC or its twin`.

## 3. Chapter 2 Gives Each Name That the Skill Uses

- **Rule**: With `--skill SKILL.md`, each program file name and each flag in inline code of `SKILL.md` is in chapter 2 of the RSDC.
  A program file name ends with `.py`, `.js` or `.mjs`, and a flag starts with `--`.
- **Cause**: The gen-rsdc-skill skill tells that chapter 2 defines each name that the skill uses.
  Then a reader of the skill finds each name in the RSDC.
  When the RSDC does not give a name, the skill can give it in different words, and no document keeps the two the same.
- **Exceptions**: The script does not examine a line in a fence of `SKILL.md`.
  It does not examine inline code that names a script of `{skillGroups.common}/scripts`, for example `save_step.py --new-run`.
  Such a script keeps the records of the skill, and it is not a part of the system.
- **Result**: WARN, because a name can be in chapter 2 with different words.
- **Correct**: `SKILL.md` gives `build.py --out x`, and chapter 2 gives `build.py` and `--out`.
- **Incorrect**: `SKILL.md` gives `--force`, and only chapter 3 gives it.
- **The message**: `[WARN] rule 3: chapter 2 of the RSDC does not give 1 name(s) that SKILL.md uses: define each one in chapter 2, or write it as a word that chapter 2 defines`.

## 4. The Template Records the Version of the Standard

- **Rule**: With `--standard RSDC-Standard.md`, the RSDC template and its twin each record the version of the standard after `**Version**`.
  Each of the two also starts its header quote with its own version, in the line `> Version: yymmdd`.
- **Cause**: A writer finds the version of the standard that the template obeys.
- **Exceptions**: When the standard has no version, or a template records no `**Version**`, the script stops with exit status 2.
- **Result**: FAIL.
- **Correct**: The standard gives `> Version: 261121`, and the template and its twin record `**Version** 261121`.
- **Incorrect**: The twin records `**版本** 261116`.
- **The message**: `[FAIL] rule 4: the template's twin records the standard's version, 261121: bring the template's twin in line with the standard, then write 261121 after its **Version**`.

## 5. The Template Records the Standard as It Is Now

- **Rule**: With `--standard`, each file of the standard that the header quote of the template links, records the fingerprint of the file as it is now.
  The template and its twin obey this rule.
- **Cause**: A version stays the same for all the changes of one day.
  A fingerprint changes when the file changes.
- **Exceptions**: When the template does not link the standard, or records no fingerprint after a link, the script stops with exit status 2.
- **Result**: FAIL.
- **Correct**: The template records the fingerprint of `RSDC-Standard.md` that `depends_on.py` calculates now.
- **Incorrect**: You change one word of `RSDC-Standard.md`, and the template does not record the new fingerprint.
- **The message**: `[FAIL] rule 5: the RSDC template records RSDC-Standard.md at its content now, 1a2b3c4d5e6f: bring it in line with what changed in RSDC-Standard.md, then record it anew - depends_on.py record - in both the template and its twin`.

## 6. The Script Can Read Each File

- **Rule**: Without `--tw`, the English RSDC is UTF-8 without a byte-order mark, and each fence of it closes.
  It has no placeholder in the retired form, with three underscores before and after the name.
- **Rule with --tw**: The English RSDC and its twin are UTF-8 without a byte-order mark.
  The two files have no placeholder in the retired form.
  Each fence of the twin closes.
  The two files have the same line end.
- **Cause**: The subsequent rules read each file line for line, and with `--tw` they compare the two files.
  A byte-order mark, an open fence or a different line end makes the lines different.
- **Exceptions**: The script reads CRLF as LF.
- **Result**: FAIL.
  A different line end is a WARN, because the script reads CRLF as LF.
- **Correct**: The two files are UTF-8, have no byte-order mark, and end each line with LF.
- **Incorrect**: The twin starts with a byte-order mark.
- **The message**: `[FAIL] rule 6: both files are UTF-8 without a byte-order mark: save each file as UTF-8 without a byte-order mark`.

## 7. The Twin Agrees with the English File Line for Line

- **Rule**: With `--tw`, the twin has the same number of lines as the English file.
  Each line of the twin is of the same type as the English line.
  The types are a heading of each level, a bullet and an item of each indent, and a table row of each number of cells.
  The other types are a quote, a line in a fence, a text line and an empty line.
- **Cause**: The chinese skill translates line for line.
  A reader finds the translation of a line at the same line number.
  When the two files do not agree, they do not tell the same system.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: Line 12 of the English file is a bullet, and line 12 of the twin is a bullet.
- **Incorrect**: The twin has one line less than the English file.
- **The message**: `[FAIL] rule 7: the twin has as many lines as the English file (120 / 119): translate the English file line for line, with one twin line for each English line`.

## 8. The Two Files Have the Same Headings

- **Rule**: With `--tw`, each heading of the twin is the same as the English heading, and the title also.
- **Cause**: A section citation, for example `§2.3 *Dataflow*`, gives the heading in English.
  The citation must find the section in the two files.
- **Exceptions**: A title of the twin that ends with the retired suffix ` (繁體中文)` is a WARN, not a FAIL.
- **Result**: FAIL.
  The retired suffix is a WARN.
- **Correct**: The two files have the heading `## 2.3 Dataflow`.
- **Incorrect**: The twin has the heading `## 2.3 資料流`.
- **The message**: `[FAIL] rule 8: headings are identical, the title included: copy each heading of the English file into the twin as it is`.

## 9. The Two Files Have the Same Code

- **Rule**: With `--tw`, each fence of the twin is the same as the English fence, with no change.
  Each section of the twin has the same section citations as the English section.
  It also has each inline code of the English section, at least as many times.
- **Cause**: The chinese skill does not translate code, names and citations.
- **Exceptions**: The script does not count a section citation in inline code.
  The twin can give an inline code more times than the English section, because Chinese can give a name again where English uses "which".
- **Result**: FAIL.
- **Correct**: The English section has `check_rsdc.py` and `§2.3`, and the twin section has the two also.
- **Incorrect**: The twin translates a comment in a fence.
- **The message**: `[FAIL] rule 9: fenced blocks are byte-identical: copy each fenced block of the English file into the twin as it is`.

## 10. The Two Files Have the Same Links

- **Rule**: With `--tw`, each link of the twin goes to the same file as the English link, in the same sequence.
  The two files do not link to each other.
- **Cause**: The two files tell the same thing, and refer to the same files.
  A reader opens the twin from the file list, not from a link.
- **Exceptions**: The script does not examine a link in a fence.
- **Result**: FAIL.
- **Correct**: The two files link to `RSDC-Standard.md`.
- **Incorrect**: The English file links to `X-RSDC-tw.md`.
- **The message**: `[FAIL] rule 10: neither file links to the other: remove each link between the two files`.

## 11. The Twin Uses the Shared Sentences of the Template

- **Rule**: With `--tw`, a line of the English file can be the same as a line of the template.
  Then the twin line is the same as the line of the template's twin.
- **Cause**: All the twins tell a shared thing with the same words.
- **Exceptions**: The script does not examine an empty line, a heading, a quote, a table rule, a fence, or a line with a placeholder.
- **Result**: WARN, because a twin can have a good cause for different words.
  A template and a template's twin with different numbers of lines are a FAIL, because then the script cannot find the shared sentences.
- **Correct**: The English file copies a sentence of the template, and the twin copies the same line of the template's twin.
- **Incorrect**: The twin translates the sentence again with different words.
- **The message**: `[WARN] rule 11: shared sentences the twin words otherwise than the template's twin`.

## 12. The Twin Keeps the Terms

- **Rule**: With `--tw` and `--keep tw-keep-english.md`, the text of the twin has no translation that the keep-English list flags.
  With `--tw`, each term of the English file occurs in the twin line as many times as in the English line.
  The terms are the names that Terminology, Artifact Types, and Naming and Data Structures give, and the stage names.
- **Cause**: A term is a name, and the twin keeps it in English.
- **Exceptions**: The script does not examine fences, inline code or headings.
  When the two files have different numbers of lines, the script compares the counts of the full files.
  Some lines copy a sentence of the template, and their twin lines are the same as the lines of the template's twin.
  The script does not examine these lines.
  The template's twin chose those words, and rule 11 examines them.
- **Result**: WARN, because a word can also have a different sense.
- **Correct**: The English line and the twin line each have the term `caller` one time.
- **Incorrect**: The twin line translates `caller` into Chinese.
- **The message**: `[WARN] rule 12: terms the twin uses less often than the English file (English / twin) - a term rendered in Chinese, or the same word in another sense`.

## 13. The Twin Is Written in the Form of the Template's Twin

- **Rule**: With `--tw`, the twin has a space between English and Chinese, also around bold text.
  The bullets of the twin use the form `- **名稱** —— 說明`.
- **Cause**: All the twins look the same.
- **Exceptions**: The script does not examine fences, inline code, link targets or headings.
- **Result**: WARN.
- **Correct**: `執行 check-rsdc 之後`.
- **Incorrect**: `執行check-rsdc之後`.
- **The message**: `[WARN] rule 13: English run into Chinese with no space between them`.

## 14. The RSDC Does Not Name the Skill

- **Rule**: With `--skill SKILL.md`, the frontmatter of `SKILL.md` has a name, and the RSDC does not have this name.
  With `--skill-name NAME`, the RSDC does not have NAME.
  The script finds the name in capital letters and in small letters.
- **Cause**: The RSDC tells about the system, not about the skill that uses it.
  When the name of the skill changes, the RSDC must stay correct.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The skill is `compile-skill`, and the RSDC tells about the Skill Compiler.
- **Incorrect**: The RSDC has the line `compile-skill runs this system`.
- **The message**: `[FAIL] rule 14: the RSDC never names the skill "compile-skill": remove each name, and tell what the system itself does`.

## 15. Each Section Citation of the Skill Is Correct

- **Rule**: With `--skill`, each section citation of `SKILL.md`, for example `§2.3 *Dataflow*`, obeys these conditions:
  - It cites chapter 1 or chapter 2, not chapter 3 or chapter 4.
  - It gives the heading of the section after the number.
  - The RSDC has a section with this number.
  - The heading of this section, or of one of its subsections, starts with the heading that the citation gives.
- **Cause**: The skill tells what the system does, and chapters 1 and 2 tell this.
  When the sections get new numbers, the heading shows the correct section.
  Chapters 3 and 4 tell the design and the code of the system.
  A change to the design or the code can change their text and their numbers.
  A citation into them then goes to an incorrect section, and no error shows it.
- **Exceptions**: The script does not examine a citation in a fence or in inline code, or a citation of a different file.
- **Result**: FAIL.
- **Correct**: `SKILL.md` gives `§2.3 *Dataflow*`, and the RSDC has `## 2.3 Dataflow`.
- **Incorrect**: `SKILL.md` gives `§2.3` with no heading.
- **The message**: `[FAIL] rule 15: every § citation names the heading of the section it cites - a number alone lands on whatever section takes that number once the sections are renumbered: add the heading of each cited section after its number`.

## 16. The Skill Has Its Dataflow in Its README

- **Rule**: With `--skill`, `SKILL.md` has no `# Dataflow` section.
  The `README.md` adjacent to `SKILL.md` has a `## Dataflow` section, with a mermaid diagram.
  Each step of the Workflow of `SKILL.md` is a node of the diagram, with the full name of the step.
  Each `linkStyle` index of the diagram is the index of an edge of the diagram.
- **Cause**: A run of the skill reads all of `SKILL.md`, and it does not use the Dataflow.
  The person who changes the skill reads the Dataflow in the README.
- **Exceptions**: None.
- **Result**: FAIL.
  A README with no `## Dataflow` is a WARN.
- **Correct**: The diagram has the node `Step 2 - Run the RSDC Checker`.
- **Incorrect**: The diagram has 12 edges, and a `linkStyle` gives the index 12.
- **The message**: `[FAIL] rule 16: every linkStyle index of the skill's DFD names an edge that exists: remove each index that has no edge, or correct it`.

## 17. The Skill Links to Its RSDC

- **Rule**: With `--skill`, `SKILL.md` has a link to the RSDC.
  Each link of `SKILL.md` to an RSDC file finds the file, from the directory of the skill or from a directory above it.
- **Cause**: The agent that runs the skill opens the RSDC from this link.
- **Exceptions**: The script does not examine a link in a fence, or a link with a placeholder, for example `{skillGroups.common}`.
- **Result**: FAIL.
- **Correct**: `SKILL.md` links to `references/SkillCompiler-RSDC.md`, and the file is there.
- **Incorrect**: `SKILL.md` names the RSDC, but does not link to it.
- **The message**: `[FAIL] rule 17: the skill links to SkillCompiler-RSDC.md: link SkillCompiler-RSDC.md from SKILL.md, where it names the RSDC`.

## 18. No Text of the Template Stays

- **Rule**: Without `--tw`, the RSDC has no placeholder of the template, for example `{SYSTEM}`.
  It has no instruction line of the template: a quote line of the template, or a line that starts with `> **Optional.**`.
- **Cause**: A placeholder or an instruction tells the writer what to write.
  The reader of the RSDC must not see it.
- **Exceptions**: The header quote, the STE note and the links to the standard are not instructions, and the RSDC keeps them.
- **Result**: FAIL.
- **Correct**: The writer replaces `{SYSTEM}` with `Skill Compiler`.
- **Incorrect**: The RSDC keeps an instruction line of the template that starts with `> **Optional.**`.
- **The message**: `[FAIL] rule 18: no placeholder of the template is left: replace each placeholder with the text that it stands for`.

## 19. The Header Quote Links the Standard and the Template

- **Rule**: Without `--tw`, the header quote of the RSDC keeps each link of the template to the standard, for example `> [[RSDC-Standard]]`.
  It also links the template that the RSDC is written from, for example `> [[RSDC-Skill-System-tmp]]`.
- **Cause**: `depends_on.py` finds the files that the RSDC obeys from these links.
  The twin check finds the template's twin from the link to the template.
- **Exceptions**: A link stays correct when the date and the fingerprint after it change.
- **Result**: FAIL.
- **Correct**: The header quote has `> [[RSDC-Standard]]`, `> [[data-types]]` and `> [[RSDC-Skill-System-tmp]]`.
- **Incorrect**: The writer removes the line `> [[data-types]]`.
- **The message**: `[FAIL] rule 19: the links to the standard are kept: put each link back into the header quote, as the template gives it`.

## 20. Line 1 Is the Title, and No Line Links to the Twin

- **Rule**: Without `--tw`, line 1 of the RSDC is a heading of level 1, in the form of the title of the template.
  No line of the RSDC links to its twin.
- **Cause**: Each RSDC starts with the same type of line.
  A reader of the twin opens it from the file list, and the RSDC does not tell about it.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: Line 1 is `# Skill Compiler - RSDC`, and the template gives `# {SYSTEM} - RSDC`.
- **Incorrect**: The RSDC has the line `The Chinese version is in [the twin](SkillCompiler-RSDC-tw.md).`.
- **The message**: `[FAIL] rule 20: no line links to the twin, SkillCompiler-RSDC-tw.md: remove each link to the twin`.

## 21. The Chapters and the Numbers of the Sections

- **Rule**: Without `--tw`, the RSDC has the four chapter headings of the template, with the same words and in the same sequence.
  The sections of each chapter have the numbers N.M, from 1, and no number is missing.
- **Cause**: A section citation finds a section by its number.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: Chapter 2 has the sections 2.1, 2.2 and 2.3.
- **Incorrect**: Chapter 2 has the sections 2.1 and 2.3.
- **The message**: `[FAIL] rule 21: sections are numbered N.M within their chapter, from 1, with no gap: number the sections again - renumber_rsdc.py renumbers them and their citations`.

## 22. The RSDC Has the Sections of the Template

- **Rule**: Without `--tw`, the RSDC has each section that the template does not mark Optional.
  The sections are in the sequence of the template.
  A template of a skill system has no Directory Structure and no Presentation Form, and then the RSDC has none of these sections.
- **Cause**: The standard gives the sections of an RSDC, and the template gives them in the standard's sequence.
- **Exceptions**: A section that the template does not have is a WARN, not a FAIL.
  Keep it only when the standard tells you to.
- **Result**: FAIL.
  A section that the template does not have is a WARN.
- **Correct**: The RSDC has each section of the template, in the same sequence.
- **Incorrect**: The RSDC of a skill system has the section `## 3.5 Directory Structure`.
- **The message**: `[FAIL] rule 22: no Directory Structure section: where the programs sit is the skill's to say: remove the section`.

## 23. The Headings and the Bullets Have the Form of the Template

- **Rule**: Without `--tw`, an empty line comes before each heading.
  The bullets after the metadata use the form `- **Name** — what it is`, not `* ` and not a colon after the name.
- **Cause**: Each RSDC looks the same.
- **Exceptions**: The script does not examine a line in a fence.
- **Result**: WARN.
- **Correct**: `- **Stage** — what it does`.
- **Incorrect**: `* **Stage**: what it does`.
- **The message**: `[WARN] rule 23: headings with no blank line before them`.

## 24. Chapter 1 Does Not Tell How the System Works

- **Rule**: Without `--tw`, chapter 1 has no inline code, no URL path, no file name and no flag.
- **Cause**: Chapter 1 tells the problem and the requirements.
  Chapter 3 and chapter 4 tell how the system works.
- **Exceptions**: The script does not examine headings, fences and link targets.
- **Result**: WARN, because the problem can need a name, and only a reader can see the difference.
- **Correct**: Chapter 1 tells that the system examines an RSDC.
- **Incorrect**: Chapter 1 tells that `check_rsdc.py --rsdc` examines an RSDC.
- **The message**: `[WARN] rule 24: chapter 1 names the code - inline code, a URL path, a file name or a flag; chapter 1 must not tell how the system does its work`.

## 25. No Citation Goes Forward

- **Rule**: Without `--tw`, each citation of a section, for example `2.3` or `(2.3)`, cites a section before it.
  Each citation of a chapter, for example `chapter 2`, cites a chapter before it.
- **Cause**: A reader reads the RSDC from the start, and knows only what comes before.
- **Exceptions**: The script reads the chapter and the section of a line from the numbers of the headings.
  It does not examine headings, fences and inline code.
  A number after `§` is a citation of a different file, for example in `SKILL.md`, and the script does not examine it.
- **Result**: FAIL.
  These are WARN:
  - A section that cites itself.
  - A number that looks like a citation of a section that the RSDC does not have.
  - A stage name before the Dataflow lists it, because the word can have a different sense.
- **Correct**: Section 2.5 cites `2.3`.
- **Incorrect**: Section 1.2 cites `2.3`.
- **The message**: `[FAIL] rule 25: no forward reference: every citation is of a chapter or section numbered before it: cite only a chapter or a section before this one, or move the text after what it cites`.

## 26. The System Context Is the View of the C4 Model

- **Rule**: Without `--tw`, the System Context section has one mermaid diagram, the System Context view of the C4 model as `structurizr export -f mermaid` writes it.
  Terminology or Artifact Types gives each person and each external system of the view, with the same name.
- **Cause**: A diagram that a person makes does not stay the same as the code.
  Two names for one thing do not show that the thing is one.
- **Exceptions**: The script does not examine an RSDC with no System Context section.
- **Result**: FAIL.
- **Correct**: The view has the person `Caller`, and Terminology gives `Caller`.
- **Incorrect**: The view has the person `Caller`, and Terminology gives `Requester`.
- **The message**: `[FAIL] rule 26: every person and every external system of the System Context view is named as Terminology or Artifact Types names it - settle each other name with the user, then change the model or those sections: name each one as Terminology or Artifact Types names it`.

## 27. The RSDC Is in STE

- **Rule**: Without `--tw`, `check_ste.py --ste` gives PASS for the RSDC.
- **Cause**: The standard tells you to write the RSDC in STE.
- **Exceptions**: The script can find no `check_ste.py`, or `check_ste.py` can stop with an exit status that is not 0 or 1.
  Then the script gives a WARN, and the check does not occur.
  With `--work-dir`, the script writes the full output of `check_ste.py` into `ste/` of the Working Dir.
- **Result**: FAIL, because `STE_FAILS` is `True`.
  When you set `STE_FAILS` to `False`, the result is a WARN.
- **Correct**: Each sentence of the RSDC obeys the STE rules.
- **Incorrect**: The RSDC has a sentence of 40 words.
- **The message**: `[FAIL] rule 27: the RSDC is in STE (the RSDC Standard: Write the RSDC in STE): check_ste.py --ste gives PASS: correct the RSDC for each [FAIL] line of check_ste.py`.

## 28. The Goals Table Has One Row for Each Goal

- **Rule**: Without `--tw`, the Invariants section ends with the goals table `| Goal | Carried by |`.
  The table has one row for each goal of section 1.4, with the name of the goal.
- **Cause**: The table shows which invariants keep each goal.
- **Exceptions**: The script does not examine an RSDC with no section 1.4 or no Invariants section.
- **Result**: FAIL.
- **Correct**: Section 1.4 has the goals A and B, and the table has the rows A and B.
- **Incorrect**: Section 1.4 has the goal C, and the table has no row C.
- **The message**: `[FAIL] rule 28: the goals table has one row for each goal of 1.4, by its name: give each goal of 1.4 one row, with the name that 1.4 gives it`.

## 29. A Component Does Each Stage

- **Rule**: Without `--tw`, CLI or Core Component Responsibilities names a component for each stage that the Dataflow lists.
  These are also parts of the rule, but their result is a WARN:
  - Each invocation of CLI starts with `python `.
  - CLI names each component in the form `- **Component Name**, the program`.
  - Core Component Responsibilities breaks down each component that CLI names.
- **Cause**: When no component does a stage, the system does not do this work.
- **Exceptions**: An app has no CLI, and then the script finds the components only in Core Component Responsibilities.
- **Result**: FAIL.
  The other parts are WARN.
- **Correct**: The Dataflow lists the stage Compile, and CLI gives Compile as the work of the component Compiler.
- **Incorrect**: The Dataflow lists the stage Publish, and no component names it.
- **The message**: `[FAIL] rule 29: every stage of the Dataflow has a component that performs it - one with none is an activity nobody implemented: name the component that performs each stage, in CLI or in Core Component Responsibilities`.

## 30. Verification Obligations Names Each Component

- **Rule**: Without `--tw`, the Verification Obligations section has the table `| Claim | Rule | Proven by | Performed by |`.
  Each component of Core Component Responsibilities is in a row of the table.
- **Cause**: The standard tells you to show how you prove that each component works.
- **Exceptions**: The script does not examine an RSDC with no Verification Obligations section.
- **Result**: WARN.
- **Correct**: Each component is in the Performed by cell of a row.
- **Incorrect**: The component Publisher is in no row.
- **The message**: `[WARN] rule 30: components no row of Verification Obligations names - nothing shows they work`.

## 31. The Dataflow Has the Parts of the Template

- **Rule**: Without `--tw`, the Dataflow section starts with a list of its stages, with one bullet `- **Stage** what it does` for each stage.
  It has the subsections of the Dataflow of the template, in the same sequence, and no other subsection.
  It has the read/write table `| Data | Type | Written by | Made from | Read by |`, and no diagram.
- **Cause**: The read/write table is the one place that tells who writes and who reads each piece of data.
  A diagram is a second copy, and it does not stay the same as the table.
  The work in a stage is for the Execution Flow, not for the Dataflow.
- **Exceptions**: The script finds the table by its header, in all the Dataflow, not by the name of its subsection.
- **Result**: FAIL.
- **Correct**: The Dataflow has Read/Write Table, Data Read/Write Rules, Order Imposed by the Data and Exception Paths.
- **Incorrect**: The Dataflow has a mermaid diagram.
- **The message**: `[FAIL] rule 31: the Dataflow draws no diagram - its read/write table is the one place that says who writes and who reads each piece of data, and a second copy drifts from it: remove the diagram from the Dataflow`.

## 32. The Cells of the Read/Write Table Have Correct Names

- **Rule**: Without `--tw`, each row of the read/write table has five cells.
  Each Type cell is `external input`, `one-run data` or `record`.
  Each name in Written by and Read by is a stage of the Dataflow, or a role that Terminology or Artifact Types gives.
  Terminology or Artifact Types gives each name in the Data cells.
  Each stage of the Dataflow is in Written by or in Read by of a row.
- **Cause**: The table tells what each stage reads and writes, with the names that the RSDC gives.
- **Exceptions**: A role in brackets in Written by changes an external input by hand.
- **Result**: FAIL.
- **Correct**: A row gives `| Skill Source | external input | (Skill Author) | | Compile |`.
- **Incorrect**: A Type cell gives `input`.
- **The message**: `[FAIL] rule 32: every Type is external input, one-run data or record: write one of these types in each Type cell`.

## 33. The Writers and the Sources Agree with the Type

- **Rule**: Without `--tw`, no stage writes an external input.
  Only a record has a Made from.
  Each piece of data that a Made from gives is a row of the table.
  The writer of a record reads each piece of data that its Made from gives.
- **Cause**: An external input comes from outside the system.
  When the writer of a record does not read its source, the record has a source that the table does not show.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The Made from of the record Compiled Script gives Skill Source, and Compile writes the record and reads Skill Source.
- **Incorrect**: The stage Compile writes Skill Source, which is an external input.
- **The message**: `[FAIL] rule 33: no stage writes an external input - a role that changes one by hand is in brackets: remove the stage from Written by, or make the data one-run data or a record`.

## 34. The RSDC Tells the Defects That the Table Shows

- **Rule**: Without `--tw`, the script finds the two defects of `data-types.md` in the read/write table:
  - A record that has more than one writer, when a writer after the first does not read it.
  - Data that a stage reads, when nothing writes it.
- **Rule for each defect**: The Data Read/Write Rules have the paragraph of the template for the defect, and the paragraph gives the name of the data.
  When the table shows no defect, the paragraph is not there.
- **Cause**: A defect of the table is a defect of the system, and the RSDC tells it.
- **Exceptions**: The script does not examine an external input for the second defect.
- **Result**: WARN for a defect that the paragraph gives.
  FAIL for a defect that the paragraph does not give, and for a paragraph when the table shows no defect.
- **Correct**: The table shows no defect, and the Data Read/Write Rules have no paragraph for a defect.
- **Incorrect**: Nothing writes the one-run data decisions, Compile reads it, and no paragraph gives it.
- **The message**: `[FAIL] rule 34: the read/write table shows data with no source, and the Data Read/Write Rules do not name it under **A defect by the has-a-source rule.**: correct the table, or name each piece of data in that paragraph of the template`.

## 35. The Order and the Exception Paths

- **Rule**: Without `--tw`, the subsection Order Imposed by the Data has the sentence `No stage reads what a later stage writes.`.
  The subsection Exception Paths gives the three paths in bold: Ending with nothing written, Stopping midway, Re-entering midway.
- **Cause**: The standard gives these parts of each Dataflow.
- **Exceptions**: The script does not examine an RSDC with no such subsection.
- **Result**: FAIL.
- **Correct**: Exception Paths has `**Stopping midway**`.
- **Incorrect**: Exception Paths has no `**Re-entering midway**`.
- **The message**: `[FAIL] rule 35: the exception paths are Ending with nothing written, Stopping midway, Re-entering midway: give each exception path in bold, as the template gives it`.

## 36. Each linkStyle Index Has an Edge

- **Rule**: Without `--tw`, each `linkStyle` index of each mermaid diagram of the RSDC is the index of an edge of the diagram.
- **Cause**: Mermaid does not show a diagram with an index that has no edge.
- **Exceptions**: The script counts the edges from 0, and also counts an edge that does not show, `~~~`.
- **Result**: FAIL.
- **Correct**: The diagram has 12 edges, and the largest index is 11.
- **Incorrect**: The diagram has 12 edges, and a `linkStyle` gives the index 12.
- **The message**: `[FAIL] rule 36: every linkStyle index names an edge that exists: remove each index that has no edge, or correct it`.

## 37. The Containers and the Components Embed the Views of the Model

- **Rule**: Without `--tw`, the Containers section embeds the Container view of the C4 model, as `structurizr export -f mermaid` writes it.
  Each subsection of the Components gives the name of its view, for example `Components-x`, and embeds that Component view.
  Each component of Core Component Responsibilities gives a view that the Components embed.
- **Cause**: A diagram that a person makes does not stay the same as the code.
- **Exceptions**: The script does not examine an RSDC with no such section.
- **Result**: FAIL.
- **Correct**: The subsection Python scripts gives the view `Components-Scripts`, and embeds the export of that view.
- **Incorrect**: A component of Core Component Responsibilities gives no view.
- **The message**: `[FAIL] rule 37: every component of the Core Component Responsibilities names the view of the Components that draws it: name, in each component, the view of the Components that draws it`.

## 38. The Components Are the Components of the Model

- **Rule**: Without `--tw`, each component of Core Component Responsibilities gives the same files as the `source` property of a component of `workspace.dsl`.
  Each component of `workspace.dsl` that has files is a component of Core Component Responsibilities.
- **Cause**: The files show that two names are for the same component.
- **Exceptions**: When rule 42 gives a WARN, the script does not examine this rule.
- **Result**: FAIL.
- **Correct**: The component Compiler gives `compile.py`, and the `source` of a component of the model is `compile.py`.
- **Incorrect**: A component of Core Component Responsibilities gives the file `scripts/publish.py`, and no component of the model has this file.
- **The message**: `[FAIL] rule 38: every component of the Core Component Responsibilities is a component of workspace.dsl with the same files: give each component the files that its source property gives in the model, or correct the model`.

## 39. The Views That the RSDC Gives Are in the Model

- **Rule**: Without `--tw`, each view that the Components and Core Component Responsibilities give is a Component view of `workspace.dsl`.
  The view that a component gives also shows that component.
  Each dynamic view that the table of the Execution Flow gives is a dynamic view of `workspace.dsl`.
- **Cause**: A reader opens the view that the RSDC gives, and must find the component in it.
- **Exceptions**: When rule 42 gives a WARN, the script does not examine this rule.
- **Result**: FAIL.
- **Correct**: The component Compiler gives the view `Components-Scripts`, and that view shows Compiler.
- **Incorrect**: The Execution Flow gives the dynamic view `Publish`, and the model has no such view.
- **The message**: `[FAIL] rule 39: every dynamic view of the Execution Flow is a dynamic view of workspace.dsl: name only a dynamic view of the model, or add the view to the model`.

## 40. Each Embedded Diagram Is the Export of Now

- **Rule**: Without `--tw`, the System Context, the Containers and the Components embed diagrams.
  Each diagram is the same, line for line, as the view that `structurizr export -format mermaid` writes now.
- **Cause**: An export from before the last change of the model does not tell what the model tells now.
- **Exceptions**: The script ignores the spaces at the end of a line.
  When rule 42 gives a WARN, the script does not examine this rule.
- **Result**: FAIL.
- **Correct**: You change the model, export the view again, and embed it.
- **Incorrect**: You change the model, and the RSDC keeps the previous export.
- **The message**: `[FAIL] rule 40: every embedded diagram is the view workspace.dsl exports now, as `structurizr export -format mermaid` writes it: export each view again, and embed it`.

## 41. The Read/Write Table Agrees with the Relationships of the Model

- **Rule**: Without `--tw`, each external input and each record of the read/write table has an element of `workspace.dsl` with the same name.
  When a stage reads or writes this data, a component that does the stage has a relationship with the element.
  Each relationship of a component with such an element is a read or a write of a stage that the component does.
- **Cause**: The table and the model tell the same thing, and the one must not tell more than the other.
- **Exceptions**: The script does not examine one-run data, or a stage that a component does only a part of.
  A relationship can go in the two directions.
  When rule 42 gives a WARN, the script does not examine this rule.
  An external input that the keeper writes manually, in brackets, needs no element of the same name.
  The template gives the copies of rules in this form, and these copies are constants in the programs, which the model does not show.
- **Result**: FAIL.
  An external input or a record with no element of the same name is a WARN.
  The cause is that the names can be different words for one thing.
- **Correct**: Compile reads Skill Source, and the model has a relationship between Compiler and Skill Source.
- **Incorrect**: The model has a relationship between Source Scanner and Workspace configuration, and no stage of Source Scanner reads Workspace configuration in the table.
- **The message**: `[FAIL] rule 41: every relationship of workspace.dsl between a component and an external input or a record is a read or a write of the read/write table, by a stage the component performs: add the read or the write to the table, or remove the relationship from the model`.

## 42. The Script Can Read the C4 Model

- **Rule**: Without `--tw`, the C4 model is `c4/workspace.dsl` adjacent to the RSDC, or the file that `--c4` gives.
  The script can export the model with `structurizr`.
  The components of the model give their files in the `source` property.
- **Cause**: Rules 38 to 41 compare the RSDC with the model.
  When the script cannot read the model, it cannot compare.
- **Exceptions**: None.
- **Result**: WARN, and the script does not examine the rules that need the model.
  A caller, for example imp-app, records that the script did not compare.
- **Correct**: `c4/workspace.dsl` is adjacent to the RSDC, and each of its components has a `source` property.
- **Incorrect**: The RSDC has no `c4/workspace.dsl`.
- **The message**: `[WARN] rule 42: no C4 model beside the RSDC - the comparison with c4/workspace.dsl is skipped`.

## 43. Each Line of the Interface Runs Stages of the Dataflow

- **Rule**: Without `--tw`, the interface section is the section of chapter 2 with the title `CLI` or `HTTP API`, or 2.9 when chapter 2 has neither title.
  Each line of that section that has `— runs X`, `— it calculates the results of X` or `These stages are X` names stages of the Dataflow in `X`, or `no stage`.
  An app gives `— runs X`, and a skill gives `— it calculates the results of X`.
  When the list of stages is too long for one sentence, the next line gives it as `These stages are X`.
  `X` can give more than one stage, with `,`, `and` or `or` between them, and each stage name can be in quotes.
  A part of `X` that starts with a word in small letters is a condition, for example `when the store does not have the filing`, and the script does not examine it.
- **Cause**: The interface section tells which stages each route, each call or each program of the system does.
  When a stage changes its name in the Dataflow, and the interface section keeps the name from before, the reader cannot find the stage.
  The section is found by its title, because a skill RSDC of an earlier template gives the CLI in 2.8.
  Rule 29 examines the other direction: each stage of the Dataflow has a component that does it.
- **Exceptions**: An RSDC whose interface section has no such line gives `[PASS]`.
- **Result**: FAIL.
- **Correct**: The Dataflow lists the stages Relay and Decide, and the section HTTP API has the line `` - `POST /api/convert` — runs Relay and Decide ``.
  The Dataflow lists the stages Check freshness, Introspect and Run a step.
  A line of the section CLI ends with `— it calculates the results of three stages.`, and the next line is `These stages are Check freshness, Introspect and Run a step.`
- **Incorrect**: The Dataflow lists the stages Relay and Decide, and the section HTTP API has the line `` - `POST /api/convert` — runs Convert ``.
- **The message**: `[FAIL] rule 43: each stage that a "runs", "it calculates the results of" or "These stages are" line of the CLI or the HTTP API names is a stage of the Dataflow, or "no stage": give the name of the stage as the Dataflow lists it, or correct the Dataflow`, and below it, `line N: Convert` for each name that is not a stage.
