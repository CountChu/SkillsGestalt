workspace "ReviewPage" "Sets an STE draft beside the file it rewrites, with the two TW twins, and keeps the mark a reviewer gives each item of the review notes." {

    !identifiers hierarchical

    model {
        // People
        user = person "Reviewer" "The person who opens a review page and marks its items." {
            properties {
                "source" "review_server.js"
            }
        }

        // External systems
        agent = softwareSystem "Caller" "The agent that builds a review page and starts the server." "External System" {
            properties {
                "source" "make_review.py, review_server.js"
            }
        }
        sourceFiles = softwareSystem "The four files" "The source file, the STE draft and their two TW twins, which a build sets side by side." "External System" {
            properties {
                "source" "make_review.py"
            }
        }
        checkpoint = softwareSystem "Run checkpoint" "The step files of the draft's run, with the STE check's verdict." "External System" {
            properties {
                "source" "make_review.py"
            }
        }
        notes = softwareSystem "Review notes" "The points the reviewer is asked to judge, as an HTML fragment." "External System" {
            properties {
                "source" "make_review.py"
            }
        }
        workspaceConfig = softwareSystem "Workspace root" "The config.yaml with skillGroups that marks the root of the workspace." "External System" {
            properties {
                "source" "review_server.js, make_review.py"
            }
        }

        // The software system, its containers and their components
        scripts = softwareSystem "ReviewPage" "Sets an STE draft beside the file it rewrites, with the two TW twins, and keeps the mark a reviewer gives each item of the review notes." {
            properties {
                "source" "."
            }
            python = container "Python scripts" "The script that builds the review page." "Python" {
                properties {
                    "source" "make_review.py"
                }
                makeReview = component "Review Builder" "Builds one self-contained review page from the four files, the checkpoint, the notes and the saved statuses." "Python" {
                    properties {
                        "source" "make_review.py"
                    }
                }
            }
            node = container "Node server" "The server that lists the review pages, serves them and keeps their statuses." "Node.js" {
                properties {
                    "source" "review_server.js"
                }
                reviewServer = component "Review Server" "Serves the review pages of one review root, lists them, and keeps each page's review statuses." "JavaScript" {
                    properties {
                        "source" "review_server.js"
                    }
                }
            }
            pages = container "Pages" "A review page in the browser, with the script that marks its items." "HTML and JavaScript in a browser" {
                properties {
                    "source" "make_review.py"
                }
            }
            reviewPage = container "Review page" "The page one build writes into the run directory." "HTML file" "Database" {
                properties {
                    "source" "make_review.py"
                }
            }
            reviewStatuses = container "Review statuses" "The mark of each item that is not pending, with the time of the last save." "JSON file" "Database" {
                properties {
                    "source" "review_server.js"
                }
            }
        }

        // Relationships
        agent -> scripts.python.makeReview "Runs it to build a review page" "Command line"
        agent -> scripts.node.reviewServer "Starts it, or asks whether it is up" "Command line"
        scripts.python.makeReview -> sourceFiles "Reads the four files" "File read"
        scripts.python.makeReview -> checkpoint "Reads the STE check's verdict" "File read"
        scripts.python.makeReview -> notes "Reads the review notes" "File read"
        scripts.python.makeReview -> workspaceConfig "Finds the workspace root" "File read"
        scripts.python.makeReview -> scripts.reviewStatuses "Reads the marks saved last" "File read"
        scripts.python.makeReview -> scripts.reviewPage "Writes the review page" "File write"
        user -> scripts.pages "Opens a review page and marks its items"
        scripts.pages -> scripts.node.reviewServer "Asks for the index, a page and its statuses, and sends the marks" "HTTP"
        scripts.node.reviewServer -> scripts.reviewPage "Reads the page to serve and its item keys" "File read"
        scripts.node.reviewServer -> scripts.reviewStatuses "Reads and writes the review statuses" "File read and write"
        scripts.node.reviewServer -> workspaceConfig "Finds the review root" "File read"

        // Deployment
        deploymentEnvironment "Local" {
            deploymentNode "User's computer" "The one computer on which the review page is built and served." "macOS, Windows or Linux" {
                deploymentNode "Web browser" "Loads a review page." "Web browser" {
                    containerInstance scripts.pages
                }
                deploymentNode "Node.js" "Runs the review server." "Node.js" {
                    containerInstance scripts.node
                }
                deploymentNode "Python" "Runs the scripts the agent starts." "Python" {
                    containerInstance scripts.python
                }
                deploymentNode "Run directory" "Holds what one run writes, the review page and the review statuses among it." "File system" {
                    containerInstance scripts.reviewPage
                    containerInstance scripts.reviewStatuses
                }
            }
        }
    }

    views {
        systemContext scripts "SystemContext" "The system context of ReviewPage" {
            include *
            include user
            autoLayout lr
        }

        container scripts "Containers" "The containers of ReviewPage" {
            include *
            autoLayout lr
        }

        component scripts.python "Components-python" "The components of Python scripts" {
            include *
            autoLayout lr
        }

        component scripts.node "Components-node" "The components of Node server" {
            include *
            autoLayout lr
        }

        dynamic scripts "Dynamic-reviewServer-index" "See every review and open one" {
            user -> scripts.pages "Opens the index and a review page from it"
            scripts.pages -> scripts.node "GET / and GET the review page"
            scripts.node -> scripts.reviewPage "Reads the review page"
            scripts.pages -> scripts.node "GET the review statuses"
            scripts.node -> scripts.reviewStatuses "Reads the marks saved last"
            autoLayout lr
        }

        dynamic scripts "Dynamic-reviewServer-status" "Mark an item" {
            user -> scripts.pages "Clicks the status box of an item"
            scripts.pages -> scripts.node "PUT the whole set of marks"
            scripts.node -> scripts.reviewPage "Reads the item keys"
            scripts.node -> scripts.reviewStatuses "Writes the review statuses"
            autoLayout lr
        }

        deployment scripts "Local" "Deployment-Local" "The deployment of ReviewPage" {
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
