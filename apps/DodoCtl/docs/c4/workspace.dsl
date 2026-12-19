workspace "DodoCtl" "Shows the tasks of the configured dodo files as a tree, runs a task or one action through doit, and holds back a task whose prerequisites did not pass." {

    !identifiers hierarchical

    model {
        // People
        user = person "User" "A person who opens the page, expands the task tree, runs a task or one action, and types input for a running task." {
            properties {
                "source" "public/index.html"
            }
        }
        maintainer = person "Maintainer" "A person who assembles the app into the app directory of a Forge workspace." {
            properties {
                "source" "build/build_app.py"
            }
        }

        // External systems
        doDoFiles = softwareSystem "Dodo file" "The dodo files of the user that the configuration names, with their task functions and actions." "External System" {
            properties {
                "source" "app.config.json#doDoFiles.path"
            }
        }
        doit = softwareSystem "doit" "The task runner of the Python environment, which runs a task with its dependencies and judges each action." "External System" {
            properties {
                "source" "app.js"
            }
        }
        venv = softwareSystem "Workspace venv" "The Python that the python key of the configuration names, or else python3 or python on the path, with the doit package; a configured Python puts its directory first on the path of each child." "External System" {
            properties {
                "source" "app.js, app.config.json#python"
            }
        }
        peerApps = softwareSystem "Peer app" "Other DodoCtl directories whose run records the app reads for the prerequisites." "External System" {
            properties {
                "source" "app.config.json#peerApps"
            }
        }
        ps = softwareSystem "ps" "The process list of the operating system." "External System" {
            properties {
                "source" "app.js"
            }
        }
        host = softwareSystem "Hub" "A program that requires app.js and serves the app under a path of its own." "External System" {
            properties {
                "source" "app.js"
            }
        }
        forgeWorkspace = softwareSystem "Forge workspace" "A workspace whose config.yaml gives the dodoCtl block, and which gets the assembled app directory." "External System" {
            properties {
                "source" "build/build_app.py"
            }
        }

        // The software system, its containers and their components
        dodoCtl = softwareSystem "DodoCtl" "Shows the tasks of the configured dodo files as a tree, runs a task or one action through doit, and holds back a task whose prerequisites did not pass." {
            properties {
                "source" "."
            }
            public = container "Pages" "The page in the browser: the task tree with its Run, Run anyway and Log buttons, and the input row." "HTML in a browser" {
                properties {
                    "source" "public/"
                }
                index = component "Index" "Draws the task tree, starts a run, follows its stream onto every node it reaches, and sends input." "HTML, JavaScript" {
                    properties {
                        "source" "public/index.html"
                    }
                }
            }
            node = container "Node server" "The process that serves the page and the API, starts the Python children and keeps the run records." "Node.js" {
                properties {
                    "source" "server.js, app.js"
                }
                server = component "Server" "Reads the port and the title, calls createApp and listens with its handler on node:http." "JavaScript" {
                    properties {
                        "source" "server.js"
                    }
                }
                app = component "App" "Serves the page, the API and the health answer, checks the prerequisites, starts the Python children, streams a run and writes the run records." "JavaScript" {
                    properties {
                        "source" "app.js"
                    }
                }
            }
            python = container "Python children" "The Python processes that the server starts: the parser of a dodo file, and the runners of a task or of one action." "Python 3" {
                properties {
                    "source" "app.js#parseDodo, app.js#TASK_RUNNER, app.js#ACTION_RUNNER"
                }
                parseDodo = component "Dodo parser" "Imports one dodo file, calls each task function and prints the tasks with their actions and nested doit calls as JSON." "Python" {
                    properties {
                        "source" "app.js#parseDodo"
                    }
                }
                taskRunner = component "Task runner" "Runs one whole task through doit, and reports the start and the verdict of each task and action on fd 3." "Python" {
                    properties {
                        "source" "app.js#TASK_RUNNER"
                    }
                }
                actionRunner = component "Action runner" "Runs one action of a task through doit, as a task of that one action under the same name." "Python" {
                    properties {
                        "source" "app.js#ACTION_RUNNER"
                    }
                }
            }
            build = container "Build script" "The script that assembles the app into the app directory of a Forge workspace." "Python 3, PyYAML" {
                properties {
                    "source" "build/"
                }
                buildApp = component "Build app" "Copies the components, keeps node_modules and .doit-db, and writes app.config.json from the dodoCtl block." "Python" {
                    properties {
                        "source" "build/build_app.py"
                    }
                }
            }
            appConfig = container "App config" "The title, the port, the Python, the dodo files with their offered tasks and prerequisites, and the peer apps." "JSON file" "Database" {
                properties {
                    "source" "app.config.json"
                }
            }
            doitDb = container "Run database" "One doit database file for each task and for each action run alone." "doit database files" "Database" {
                properties {
                    "source" ".doit-db/{dodo}-{task}.db"
                }
            }
            records = container "Run record" "The run record of each task: when it last started, when it last ended, how, and when it last passed." "JSON file" "Database" {
                properties {
                    "source" ".doit-db/records.json"
                }
            }
        }

        // Relationships of the people
        user -> dodoCtl.public.index "Opens the page, expands the tree, runs a task or an action, and sends input"
        maintainer -> dodoCtl.build.buildApp "Runs the build script"

        // Relationships of the page and the server
        dodoCtl.public.index -> dodoCtl.node.app "Asks for the dodo files, the title, the tasks, a run and input" "HTTP, JSON and server-sent events"
        host -> dodoCtl.node.app "Requires app.js and calls createApp" "Node.js require"
        dodoCtl.node.server -> dodoCtl.node.app "Calls createApp and listens with its handler" "Node.js require"
        dodoCtl.node.server -> dodoCtl.appConfig "Reads the port and the title" "File read"
        dodoCtl.node.app -> dodoCtl.appConfig "Reads the title, the Python, the dodo files, their tasks and prerequisites, and the peer apps" "File read"
        dodoCtl.node.app -> venv "Finds the configured Python or python3 on the path, asks its version and its doit, and starts each child with it" "Process"
        dodoCtl.node.app -> dodoCtl.python.parseDodo "Starts the parser of one dodo file and reads its task list" "Process, JSON on stdout"
        dodoCtl.node.app -> dodoCtl.python.taskRunner "Starts a whole task, reads its output and progress, and writes input to it" "Process, stdin, stdout, stderr and fd 3"
        dodoCtl.node.app -> dodoCtl.python.actionRunner "Starts one action, reads its output, and writes input to it" "Process, stdin, stdout and stderr"
        dodoCtl.node.app -> ps "Lists the processes under a run each second" "Process"
        dodoCtl.node.app -> dodoCtl.doitDb "Makes the directory and gives each run its own database file" "File system"
        dodoCtl.node.app -> dodoCtl.records "Reads the run records at the start, and writes each start and verdict of a whole task" "File read and write"
        dodoCtl.node.app -> peerApps "Reads the run records of each peer app" "File read"

        // Relationships of the Python children
        dodoCtl.python.parseDodo -> doDoFiles "Imports the dodo file and calls each task function" "Python import"
        dodoCtl.python.taskRunner -> doDoFiles "Loads the dodo module" "Python import"
        dodoCtl.python.taskRunner -> doit "Runs the task with its dependencies" "Python import"
        dodoCtl.python.actionRunner -> doDoFiles "Loads the dodo module" "Python import"
        dodoCtl.python.actionRunner -> doit "Runs one action as a task of its own" "Python import"
        doit -> dodoCtl.doitDb "Writes the database of the run" "File write"

        // Relationships of the build script
        dodoCtl.build.buildApp -> forgeWorkspace "Reads the dodoCtl block and writes the assembled app directory" "File read and write"

        // Deployment
        deploymentEnvironment "Local" {
            deploymentNode "User's computer" "The one computer of a Forge workspace on which DodoCtl runs." "macOS or Linux" {
                deploymentNode "Web browser" "Shows the page." "Web browser" {
                    containerInstance dodoCtl.public
                }
                deploymentNode "Node.js" "Runs the server with node server.js or start.cmd." "Node.js" {
                    containerInstance dodoCtl.node
                }
                deploymentNode "Python" "Runs the parser and the runners, with doit installed." "Python 3 with doit, from the python key or the path" {
                    containerInstance dodoCtl.python
                    containerInstance dodoCtl.build
                }
                deploymentNode "DodoCtl directory" "Holds the configuration and the run state beside the server." "File system" {
                    containerInstance dodoCtl.appConfig
                    containerInstance dodoCtl.doitDb
                    containerInstance dodoCtl.records
                }
            }
        }
    }

    views {
        systemContext dodoCtl "SystemContext" "The system context of DodoCtl" {
            include *
            autoLayout lr
        }

        container dodoCtl "Containers" "The containers of DodoCtl" {
            include *
            autoLayout lr
        }

        component dodoCtl.public "Components-public" "The components of Pages" {
            include *
            autoLayout lr
        }

        component dodoCtl.node "Components-node" "The components of Node server" {
            include *
            autoLayout lr
        }

        component dodoCtl.python "Components-python" "The components of Python children" {
            include *
            autoLayout lr
        }

        component dodoCtl.build "Components-build" "The components of Build script" {
            include *
            autoLayout lr
        }

        dynamic dodoCtl "Dynamic-index-load" "Open the page, or expand a node of another dodo file" {
            user -> dodoCtl.public "Opens the page, or expands a node of another dodo file"
            dodoCtl.public -> dodoCtl.node "GET ./api/dodo-files, ./api/app and ./api/tasks"
            dodoCtl.node -> dodoCtl.python "Starts the parser of the dodo file"
            dodoCtl.python -> doDoFiles "Imports the dodo file and calls each task function"
            autoLayout lr
        }

        dynamic dodoCtl "Dynamic-index-runTask" "Run or Run anyway a task" {
            user -> dodoCtl.public "Chooses Run or Run anyway of a task"
            dodoCtl.public -> dodoCtl.node "POST ./api/run/{task}, with force=1 for Run anyway"
            dodoCtl.node -> dodoCtl.records "Reads the records of the prerequisites, and answers 409 when one is not met"
            dodoCtl.node -> peerApps "Reads the records of the peer apps"
            dodoCtl.node -> dodoCtl.python "Starts the task runner"
            dodoCtl.python -> doit "Runs the task with its dependencies"
            dodoCtl.node -> ps "Lists the processes under the run each second"
            dodoCtl.node -> dodoCtl.records "Writes the start and the verdict of each task the run reached"
            autoLayout lr
        }

        dynamic dodoCtl "Dynamic-index-runAction" "Run one action" {
            user -> dodoCtl.public "Chooses Run of one action"
            dodoCtl.public -> dodoCtl.node "POST ./api/run/{task}?action={n}"
            dodoCtl.node -> dodoCtl.python "Starts the action runner"
            dodoCtl.python -> doit "Runs the action as a task of its own"
            dodoCtl.node -> ps "Lists the processes under the run each second"
            autoLayout lr
        }

        dynamic dodoCtl "Dynamic-index-send" "Send input" {
            user -> dodoCtl.public "Types a line and chooses Send or Enter"
            dodoCtl.public -> dodoCtl.node "POST ./api/input/{task}"
            dodoCtl.node -> dodoCtl.python "Writes the line to stdin of the running child"
            autoLayout lr
        }

        deployment dodoCtl "Local" "Deployment-Local" "The deployment of DodoCtl" {
            include *
            autoLayout lr
        }

        styles {
            element "External System" {
                background #999999
                color #ffffff
            }
            element "Database" {
                shape cylinder
            }
        }

        theme https://raw.githubusercontent.com/structurizr/themes/master/default/theme.json
    }

    configuration {
        scope softwaresystem
    }
}
