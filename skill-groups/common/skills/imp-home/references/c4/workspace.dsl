workspace "Home" "Serves one page of buttons, one for each app, and serves some of those apps under its own address." {

    !identifiers hierarchical

    model {
        // People
        user = person "Reader" "A person who opens the page and chooses an app by its button." {
            properties {
                "source" "server.js"
            }
        }

        // External systems
        client = softwareSystem "Client" "A script or an agent that asks the hub whether it is up." "External System" {
            properties {
                "source" "server.js"
            }
        }
        mount = softwareSystem "Mounted app" "Another app whose app.js the hub requires and hands every request under its prefix." "External System" {
            properties {
                "source" "server.js"
            }
        }

        // The software system, its containers and their components
        server = softwareSystem "Home" "Serves one page of buttons, one for each app, and serves some of those apps under its own address." {
            properties {
                "source" "."
            }
            public = container "Pages" "The page of buttons in the browser, with its style sheet." "HTML in a browser" {
                properties {
                    "source" "public/"
                }
            }
            node = container "Node server" "The server that renders the page, answers the health check and delegates to the mounts." "Node.js" {
                properties {
                    "source" "server.js"
                }
                server = component "Hub server" "Renders the page from the link list, answers /healthz and hands a mount prefix to its app." "JavaScript" {
                    properties {
                        "source" "server.js"
                    }
                }
            }
            appConfig = container "App config" "The title, the port and the link list of the hub." "JSON file" "Database" {
                properties {
                    "source" "app.config.json"
                }
            }
        }

        // Relationships
        user -> server.public "Opens the page and chooses an app"
        server.public -> server.node.server "Asks for the page, the style sheet and a mounted app" "HTTP"
        client -> server.node.server "Asks whether the hub is up" "HTTP"
        server.node.server -> server.appConfig "Reads the title, the port and the link list" "File read"
        server.node.server -> mount "Requires its app.js and hands it each request under its prefix" "Node.js require"

        // Deployment
        deploymentEnvironment "Local" {
            deploymentNode "User's computer" "The one computer on which the hub runs." "macOS, Windows or Linux" {
                deploymentNode "Web browser" "Loads the hub page and its style sheet." "Web browser" {
                    containerInstance server.public
                }
                deploymentNode "Node.js" "Runs the hub server." "Node.js" {
                    containerInstance server.node
                }
                deploymentNode "Hub directory" "Holds the configuration beside the server." "File system" {
                    containerInstance server.appConfig
                }
            }
        }
    }

    views {
        systemContext server "SystemContext" "The system context of Home" {
            include *
            include user
            autoLayout lr
        }

        container server "Containers" "The containers of Home" {
            include *
            autoLayout lr
        }

        component server.node "Components-node" "The components of Node server" {
            include *
            autoLayout lr
        }

        dynamic server "Dynamic-server-load" "Open the hub page" {
            user -> server.public "Opens the hub page"
            server.public -> server.node "GET /"
            server.node -> server.appConfig "Reads the title and the link list"
            autoLayout lr
        }

        dynamic server "Dynamic-server-mount" "Open a mounted app" {
            user -> server.public "Chooses the button of a mounted app"
            server.public -> server.node "GET the mount prefix"
            server.node -> mount "Hands the request, its prefix stripped, to the mounted app"
            autoLayout lr
        }

        dynamic server "Dynamic-server-healthz" "Check that the hub is up" {
            client -> server.node "GET /healthz"
            autoLayout lr
        }

        deployment server "Local" "Deployment-Local" "The deployment of Home" {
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
