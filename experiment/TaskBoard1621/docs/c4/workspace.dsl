workspace "TaskBoard1621" "Shows each task of the task summary file of the workspace as one row, with its number, its title and its status." {

    !identifiers hierarchical

    configuration {
        scope softwaresystem
    }

    model {
        // People
        user = person "User" "Reads the tasks on the page." {
            properties {
                "source" "public/index.html"
            }
        }

        // External systems
        summaryFile = softwareSystem "Task summary" "The Markdown file of the workspace that lists all the tasks in a table." {
            tags "External System"
            properties {
                "source" "app.config.json#summaryFile"
            }
        }

        hub = softwareSystem "Hub" "A program that mounts the request handler of the app under a path of its own." {
            tags "External System"
            properties {
                "source" "README.txt"
            }
        }

        // The software system, its containers and their components
        taskBoard1621 = softwareSystem "TaskBoard1621" "Shows each task of the task summary file of the workspace as one row, with its number, its title and its status." {
            properties {
                "source" "."
            }

            public = container "Pages" "The page in the browser that shows the tasks as a table." "HTML, CSS, JavaScript" {
                properties {
                    "source" "public/"
                }
                index = component "Index" "Requests the tasks from the server, shows the counts of each status, filters the rows by status, and shows each task as one row or the message." "HTML, JavaScript" {
                    properties {
                        "source" "public/index.html, public/page.js"
                    }
                }
            }

            node = container "Node server" "Serves the page and relays each request for the tasks to the Python kernel." "Node.js" {
                properties {
                    "source" "server.js, app.js"
                }
                server = component "Server" "Listens on the host and the port of the app config." "JavaScript" {
                    properties {
                        "source" "server.js"
                    }
                }
                app = component "App" "Answers each request: the page, the health check and the tasks." "JavaScript" {
                    properties {
                        "source" "app.js"
                    }
                }
            }

            scripts = container "Python scripts" "Reads the task summary file and decides each row." "Python" {
                properties {
                    "source" "scripts/"
                }
                tasks = component "Tasks" "Answers one tasks request from stdin with the rows of the task summary file and the counts of each status as JSON on stdout." "Python" {
                    properties {
                        "source" "scripts/tasks.py"
                    }
                }
            }

            appConfig = container "App config" "The title, the host, the port, the Python, the task summary file and the time limit of the app." "JSON file" {
                tags "Database"
                properties {
                    "source" "app.config.json"
                }
            }
        }

        // Relationships
        user -> taskBoard1621.public.index "Reads the tasks"
        taskBoard1621.public.index -> taskBoard1621.node.app "Requests the tasks" "HTTP, JSON"
        taskBoard1621.node.server -> taskBoard1621.node.app "Creates the request handler" "JavaScript"
        taskBoard1621.node.app -> taskBoard1621.appConfig "Reads the settings" "JSON file"
        taskBoard1621.node.app -> taskBoard1621.scripts.tasks "Starts the kernel for each tasks request" "Child process, JSON on stdin"
        taskBoard1621.scripts.tasks -> summaryFile "Reads the table of all the tasks" "File read"
        hub -> taskBoard1621.node.app "Mounts the request handler" "JavaScript"

        // Deployment
        local = deploymentEnvironment "Local" {
            deploymentNode "User computer" "The computer of the user, where start.cmd or node server.js starts the app." "Windows, macOS or Linux" {
                deploymentNode "Web browser" "Shows the page." "Browser" {
                    containerInstance taskBoard1621.public
                }
                deploymentNode "Node.js" "Runs the server." "Node.js" {
                    containerInstance taskBoard1621.node
                }
                deploymentNode "Python 3" "Runs the kernel." "Python 3" {
                    containerInstance taskBoard1621.scripts
                }
                deploymentNode "App dir" "The folder of the app." "File system" {
                    containerInstance taskBoard1621.appConfig
                }
            }
        }
    }

    views {
        // Static views
        systemContext taskBoard1621 "SystemContext" "System context of TaskBoard1621" {
            include *
            autoLayout lr
        }

        container taskBoard1621 "Containers" "Containers of TaskBoard1621" {
            include *
            autoLayout lr
        }

        component taskBoard1621.public "Components-public" "Components of the pages" {
            include *
            autoLayout lr
        }

        component taskBoard1621.node "Components-node" "Components of the Node server" {
            include *
            autoLayout lr
        }

        component taskBoard1621.scripts "Components-scripts" "Components of the Python scripts" {
            include *
            autoLayout lr
        }

        // Dynamic views
        dynamic taskBoard1621 "Dynamic-index-load" "Open the page" {
            user -> taskBoard1621.public "Opens the page"
            taskBoard1621.public -> taskBoard1621.node "Requests the tasks"
            taskBoard1621.node -> taskBoard1621.scripts "Starts the kernel with a tasks request"
            taskBoard1621.scripts -> summaryFile "Reads the table of all the tasks"
            autoLayout lr
        }

        // Deployment views
        deployment taskBoard1621 "Local" "Deployment-Local" "Deployment of TaskBoard1621 on the computer of the user" {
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

        themes https://raw.githubusercontent.com/structurizr/themes/master/default/theme.json
    }
}
