workspace "UnitConv173" "Converts one value between two units of length, of weight or of temperature, and refuses a temperature below absolute zero." {

    !identifiers hierarchical

    configuration {
        scope softwaresystem
    }

    model {
        // People
        user = person "User" "Converts a value on the page." {
            properties {
                "source" "public/index.html"
            }
        }

        // External systems
        hub = softwareSystem "Hub" "A program that mounts the request handler of the app under a path of its own." {
            tags "External System"
            properties {
                "source" "README.txt"
            }
        }

        // The software system, its containers and their components
        unitConv173 = softwareSystem "UnitConv173" "Converts one value between two units of length, of weight or of temperature, and refuses a temperature below absolute zero." {
            properties {
                "source" "."
            }

            public = container "Pages" "The page in the browser that fills the unit lists and shows each answer." "HTML, CSS, JavaScript" {
                properties {
                    "source" "public/"
                }
                index = component "Index" "Sends one conversion to the server, swaps the two units, and shows the result or the message." "HTML, JavaScript" {
                    properties {
                        "source" "public/index.html, public/page.js"
                    }
                }
            }

            node = container "Node server" "Serves the page and relays each request to the Python kernel." "Node.js" {
                properties {
                    "source" "server.js, app.js"
                }
                server = component "Server" "Listens on the host and the port of the app config." "JavaScript" {
                    properties {
                        "source" "server.js"
                    }
                }
                app = component "App" "Answers each request: the page, the health check, the units and a conversion." "JavaScript" {
                    properties {
                        "source" "app.js"
                    }
                }
            }

            scripts = container "Python scripts" "Holds every unit and factor, and decides each conversion." "Python" {
                properties {
                    "source" "scripts/"
                }
                convert = component "Convert" "Answers one units or convert request from stdin with JSON on stdout." "Python" {
                    properties {
                        "source" "scripts/convert.py"
                    }
                }
            }

            appConfig = container "App config" "The title, the host, the port, the Python and the limits of the app." "JSON file" {
                tags "Database"
                properties {
                    "source" "app.config.json"
                }
            }
        }

        // Relationships
        user -> unitConv173.public.index "Converts a value"
        unitConv173.public.index -> unitConv173.node.app "Requests the units and each conversion" "HTTP, JSON"
        unitConv173.node.server -> unitConv173.node.app "Creates the request handler" "JavaScript"
        unitConv173.node.app -> unitConv173.appConfig "Reads the settings" "JSON file"
        unitConv173.node.app -> unitConv173.scripts.convert "Starts the kernel for each request" "Child process, JSON on stdin"
        hub -> unitConv173.node.app "Mounts the request handler" "JavaScript"

        // Deployment
        local = deploymentEnvironment "Local" {
            deploymentNode "User computer" "The computer of the user, where start.cmd or node server.js starts the app." "Windows, macOS or Linux" {
                deploymentNode "Web browser" "Shows the page." "Browser" {
                    containerInstance unitConv173.public
                }
                deploymentNode "Node.js" "Runs the server." "Node.js" {
                    containerInstance unitConv173.node
                }
                deploymentNode "Python 3" "Runs the kernel." "Python 3" {
                    containerInstance unitConv173.scripts
                }
                deploymentNode "App dir" "The folder of the app." "File system" {
                    containerInstance unitConv173.appConfig
                }
            }
        }
    }

    views {
        // Static views
        systemContext unitConv173 "SystemContext" "System context of UnitConv173" {
            include *
            autoLayout lr
        }

        container unitConv173 "Containers" "Containers of UnitConv173" {
            include *
            autoLayout lr
        }

        component unitConv173.public "Components-public" "Components of the pages" {
            include *
            autoLayout lr
        }

        component unitConv173.node "Components-node" "Components of the Node server" {
            include *
            autoLayout lr
        }

        component unitConv173.scripts "Components-scripts" "Components of the Python scripts" {
            include *
            autoLayout lr
        }

        // Dynamic views
        dynamic unitConv173 "Dynamic-index-load" "Open the page" {
            user -> unitConv173.public "Opens the page"
            unitConv173.public -> unitConv173.node "Requests the units"
            unitConv173.node -> unitConv173.scripts "Starts the kernel with a units request"
            autoLayout lr
        }

        dynamic unitConv173 "Dynamic-index-form" "Convert or Swap" {
            user -> unitConv173.public "Clicks Convert or Swap"
            unitConv173.public -> unitConv173.node "Posts the conversion"
            unitConv173.node -> unitConv173.scripts "Starts the kernel with a convert request"
            autoLayout lr
        }

        // Deployment views
        deployment unitConv173 "Local" "Deployment-Local" "Deployment of UnitConv173 on the computer of the user" {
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
