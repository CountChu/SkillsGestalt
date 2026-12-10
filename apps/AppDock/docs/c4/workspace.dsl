workspace "AppDock" "Runs many docks in one program: each Forge registers its docks and apps over HTTP, and each dock serves a page of buttons and its mounted apps." {

    !identifiers hierarchical

    model {
        // People
        user = person "User" "A person who opens the overview page or a dock page and chooses an app by its button." {
            properties {
                "source" "README.txt, app.js"
            }
        }

        // External systems
        forge = softwareSystem "Forge" "A workspace that registers, reads and removes its docks and apps through the registration API." "External System" {
            properties {
                "source" "app.js, README.txt"
            }
        }
        mountedApp = softwareSystem "Mounted app" "An app whose app.js AppDock requires, and to which a dock hands each request under the path of its href." "External System" {
            properties {
                "source" "app.js"
            }
        }
        hub = softwareSystem "Hub" "A program that requires the app.js of AppDock and serves its control surface under a path of its own." "External System" {
            properties {
                "source" "app.js"
            }
        }

        // The software system, its containers and their components
        appDock = softwareSystem "AppDock" "Runs many docks in one program: each Forge registers its docks and apps over HTTP, and each dock serves a page of buttons and its mounted apps." {
            properties {
                "source" "."
            }
            public = container "Pages" "The overview page and the dock pages in the browser, with their style sheet." "HTML in a browser" {
                properties {
                    "source" "app.js, public/app.css"
                }
            }
            node = container "Node server" "The process that serves the control port and each dock port, and mounts the apps." "Node.js" {
                properties {
                    "source" "server.js, app.js"
                }
                server = component "Server" "Reads the command line, makes the control surface and listens on the control port." "JavaScript" {
                    properties {
                        "source" "server.js"
                    }
                }
                app = component "App" "Serves the overview page and the registration API, writes the registry, and opens the dock ports with their mounts." "JavaScript" {
                    properties {
                        "source" "app.js"
                    }
                }
            }
            scripts = container "Python scripts" "The registry kernel that the server starts for each request that reads or changes the registry." "Python 3" {
                properties {
                    "source" "scripts/"
                }
                registry = component "Registry kernel" "Checks the shape of a registration, finds the conflicts and gives the plan of the docks." "Python" {
                    properties {
                        "source" "scripts/registry.py"
                    }
                }
            }
            appConfig = container "App config" "The title, the control port, the path of the registry and the Python commands." "JSON file" "Database" {
                properties {
                    "source" "app.config.json"
                }
            }
            registry = container "Registry" "The registrations of the Forges, which the server writes after each change and reads at each start." "JSON file" "Database" {
                properties {
                    "source" "app.config.json#registry"
                }
            }
        }

        // Relationships
        user -> appDock.public "Opens the overview page or a dock page, and chooses an app"
        appDock.public -> appDock.node.app "Asks for a page, the style sheet and a mounted app" "HTTP"
        forge -> appDock.node.app "Registers, reads and removes its docks and apps" "HTTP, JSON"
        hub -> appDock.node.app "Requires app.js and calls createApp" "Node.js require"
        appDock.node.server -> appDock.node.app "Calls createApp and listens with its handler" "Node.js require"
        appDock.node.app -> appDock.appConfig "Reads the title, the control port, the registry path and the Python commands" "File read"
        appDock.node.app -> appDock.scripts.registry "Sends a register, remove or plan request and gets the answer" "Process, JSON on stdin and stdout"
        appDock.node.app -> appDock.registry "Reads the registrations at the start, and writes them after each change" "File read and write"
        appDock.node.app -> mountedApp "Requires its app.js, calls createApp and hands it each request under its path" "Node.js require"

        // Deployment
        deploymentEnvironment "Local" {
            deploymentNode "User's computer" "The one computer on which AppDock runs." "macOS, Windows or Linux" {
                deploymentNode "Web browser" "Shows the overview page and the dock pages." "Web browser" {
                    containerInstance appDock.public
                }
                deploymentNode "Node.js" "Runs the server on the control port and on each dock port." "Node.js" {
                    containerInstance appDock.node
                }
                deploymentNode "Python" "Runs the registry kernel for each request that reads or changes the registry." "Python 3" {
                    containerInstance appDock.scripts
                }
                deploymentNode "AppDock directory" "Holds the configuration and the registry beside the server." "File system" {
                    containerInstance appDock.appConfig
                    containerInstance appDock.registry
                }
            }
        }
    }

    views {
        systemContext appDock "SystemContext" "The system context of AppDock" {
            include *
            include user
            autoLayout lr
        }

        container appDock "Containers" "The containers of AppDock" {
            include *
            autoLayout lr
        }

        component appDock.node "Components-node" "The components of Node server" {
            include *
            autoLayout lr
        }

        component appDock.scripts "Components-scripts" "The components of Python scripts" {
            include *
            autoLayout lr
        }

        dynamic appDock "Dynamic-app-mount" "Open a mounted app" {
            user -> appDock.public "Chooses the button of a mounted app on a dock page or in the mode All apps"
            appDock.public -> appDock.node "GET the path of the href on the dock port"
            appDock.node -> mountedApp "Hands the request, without the prefix, to the mounted app"
            autoLayout lr
        }

        deployment appDock "Local" "Deployment-Local" "The deployment of AppDock" {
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
