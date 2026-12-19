workspace "SkillCompiler" "Judges a skill's SKILL.md before it is compiled, and checks the skill.py compiled from it against its contracts." {

    !identifiers hierarchical

    model {
        // People
        user = person "Caller" "Whoever runs the two programs from a command line, a person or an agent that follows the skill's steps." {
            properties {
                "source" "SKILL.md"
            }
        }

        // External systems
        skillSource = softwareSystem "Skill Source" "The SKILL.md of the skill that is judged, under a skills directory of the workspace." "External System" {
            properties {
                "source" "scripts/scan_source.py"
            }
        }
        compiledScript = softwareSystem "Compiled Script" "The skill.py compiled from the Skill Source, which the checker runs only as a caller does." "External System" {
            properties {
                "source" "scripts/check_compiled.py"
            }
        }
        workspaceConfig = softwareSystem "Workspace configuration" "The config.yaml with skillGroups that marks the root of the workspace." "External System" {
            properties {
                "source" "scripts/scan_source.py"
            }
        }

        // The software system, its containers and their components
        compileSkill = softwareSystem "SkillCompiler" "Judges a skill's SKILL.md before it is compiled, and checks the skill.py compiled from it against its contracts." {
            properties {
                "source" "."
            }
            properties {
                "deployment" "none"
            }
            scripts = container "Python scripts" "The two programs that the skill's steps run." "Python" {
                properties {
                    "source" "scripts/"
                }
                scanSource = component "Source Scanner" "Validates a SKILL.md and prints its step inventory and fingerprint." "Python" {
                    properties {
                        "source" "scripts/scan_source.py"
                    }
                }
                checkCompiled = component "Contract Checker" "Checks a compiled skill.py against its contracts by running it as a caller does." "Python" {
                    properties {
                        "source" "scripts/check_compiled.py"
                    }
                }
            }
        }

        // Relationships
        user -> compileSkill.scripts.scanSource "Runs it with the path of a SKILL.md" "Command line"
        user -> compileSkill.scripts.checkCompiled "Runs it with a SKILL.md and its skill.py" "Command line"
        compileSkill.scripts.scanSource -> skillSource "Reads and judges it" "File read"
        compileSkill.scripts.scanSource -> workspaceConfig "Finds the root of the workspace" "File read"
        compileSkill.scripts.checkCompiled -> compileSkill.scripts.scanSource "Loads it to judge the Skill Source" "Python import"
        compileSkill.scripts.checkCompiled -> compiledScript "Runs it in an empty temporary directory" "Command line"
        compileSkill.scripts.checkCompiled -> skillSource "Judges it by the Source Scanner's procedure" "File read"
        compileSkill.scripts.checkCompiled -> workspaceConfig "Finds the root of the workspace" "File read"
    }

    views {
        systemContext compileSkill "SystemContext" "The system context of SkillCompiler" {
            include *
            include user
            autoLayout lr
        }

        container compileSkill "Containers" "The containers of SkillCompiler" {
            include *
            autoLayout lr
        }

        component compileSkill.scripts "Components-scripts" "The components of Python scripts" {
            include *
            autoLayout lr
        }

        dynamic compileSkill "Dynamic-scanSource-file" "Scan a Skill Source" {
            user -> compileSkill.scripts "Runs scan_source.py --file"
            compileSkill.scripts -> workspaceConfig "Finds the root of the workspace"
            compileSkill.scripts -> skillSource "Reads and judges the SKILL.md"
            autoLayout lr
        }

        dynamic compileSkill "Dynamic-checkCompiled-check" "Check a Compiled Script" {
            user -> compileSkill.scripts "Runs check_compiled.py --source --script"
            compileSkill.scripts -> skillSource "Judges the SKILL.md and compares its fingerprint"
            compileSkill.scripts -> compiledScript "Runs skill.py as a caller does"
            autoLayout lr
        }

        styles {
            element "External System" {
                background #999999
                color #ffffff
            }
        }

        theme https://raw.githubusercontent.com/structurizr/themes/master/default/theme.json
    }

    configuration {
        scope softwaresystem
    }
}
