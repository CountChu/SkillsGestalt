# C4 Modeling Rules

These rules tell the c4 skill how to read the source of an app as a C4 model, and how to write that model in Structurizr DSL.
Step 1 reads the section "From the Source to a C4 Model".
Step 2, Step 3 and Step 4 read the section "Writing the DSL".

Most rules of "Writing the DSL" come from the `AGENTS.md` of the AI-Driven Architecture workshop of Hello World 2026.
The rules that only that workshop's Lab needs are not here: its step order, its ADR file names, and its remote MCP server.

## Terminology

The names of the C4 model and of Structurizr DSL.
Each one is also a keyword of the DSL or a type that Structurizr shows, thus a 繁體中文 twin keeps it in English.

- **person** — a human who uses the software system, declared with `person`.
- **software system** — the app, or a system that it calls or that calls it, declared with `softwareSystem`.
- **external system** — a software system that the app does not own.
- **container** — one runtime of the software system, or one store of its data, declared with `container`.
- **component** — one part of a container that has one job, declared with `component`.
- **element** — a person, a software system, a container, a component or a deployment node.
- **relationship** — an arrow from one element to a different element, declared with `->`, with a verb phrase and an optional technology.
- **technology** — the runtime, the format or the protocol of an element or of a relationship.
- **property** — a key and a value on an element, declared in a `properties` block; the key `source` gives the file of the app that the element comes from.
- **view** — one diagram of the model, declared in the `views` block with a key and a title.
- **dynamic view** — a view that shows the steps of one action in their order, declared with `dynamic`.
- **deployment environment** — one place where the software system runs, declared with `deploymentEnvironment`.
- **deployment node** — a computer, a runtime or a folder of a deployment environment, declared with `deploymentNode`.
- **tag** — a name on an element that a style or a theme selects, for example `"External System"`.
- **theme** — a file of colors and shapes for tags, which the DSL names by its URL.

## From the Source to a C4 Model

- **The model comes from the source of the app only.**
  Read its entry points, its configuration files, its modules and its pages, and its README when it has one.
  Do not read an RSDC or its twin: an RSDC embeds the views of this model, and a model read from the RSDC would only copy the RSDC back into it.
  The one exception is model.yaml of a previous run of the c4 skill on the same app: Step 1 can start from it when the code diff that the prompt gives has no structural change, and then it reads again, whole, each file that the code diff touches.
  The source gave that model.yaml, and the files that the code diff touches give each change: thus a change that keeps the structure costs a read of only the files that it changes, and not of the whole source.
  For a skill, the system is the programs that its `SKILL.md` runs, not its steps: read `SKILL.md` only to find these programs and the commands that run them.
- **Each item cites the file it comes from.**
  Its `source` is the path of that file from the root of the app, also when the C4 Dir is in a different directory, for example `scripts/fetch_report.py`, or two or more paths separated by `, `.
  An item that no file gives is not in the model.
- **The software system is the app.**
  Its name is the name that the app gives itself in its README, its package or its configuration, or else the name of its directory.
  Its description is one sentence on what the app does, and its source is `.`, the root of the app.
- **A container is one runtime of the app, or one store of its data.**
  The code that runs in the same runtime is one container: for example, all the pages in the browser, the Node process that `server.js` starts, or the Python processes that the server starts.
  The source of a runtime is the folder of its code, for example `scripts/`, or its files when they are at the root of the app.
  A store is a file or a folder of files that the code writes, wherever it lies, a file in the app's directory that the code only reads and a person edits, or the storage of the browser that the pages write.
  It has the tag `"Database"`: for example, a data folder, a record file, a configuration file or the local storage of the pages.
  The source of a store is the path that the code gives it, for example `data/{key}.yaml` or `app.config.json`, or the files that write the storage of the browser.
  The technology of a container is its runtime, for example `Node.js`, or its format, for example `YAML files`.
- **A component is one module of a container.**
  A module is a source file, or a page with the scripts that only it loads.
  A file that two or more pages load is a component of its own; a style sheet or an image is not a component.
  A container that holds only one module has that module as its one component.
  The description of a component is its one job, its technology is its language, for example `Python`, and its source is its file or files, the page first.
- **A person is a human that the source serves or names.**
  Examples are the user of the pages or of the commands, and a person who edits a file that the app only reads, when the source or the README tells that a person edits it.
- **An external system is a system that the app calls or reads, or that calls the app, and that the app does not own.**
  Find it in the addresses and the paths that the code or its configuration gives: a site that the code fetches, a file of the user outside the app's directory that it only reads, a directory of the user, a program that loads the app's module, or a caller of its routes that the source or the README names.
  Its source is the file that gives its address, its path or its interface.
- **A configuration key is part of a source.**
  When a configuration file gives the address or the path of an item, its source is that file and the key, separated by `#`, for example `app.config.json#quotes.tpex.url`.
- **A relationship is a call, a read or a write that the code makes.**
  Find it in the imports, the HTTP requests, the processes that the code starts, the files that it opens and the network requests that it makes.
  Write each relationship between the most detailed elements: between components when the code names the components.
  Structurizr shows the relationships between containers from them.
  Its source is the file that makes the call, the read or the write.
- **A dynamic view is one action that a person starts.**
  An action is the use of a control of a page, for example a form, a button or a field, or the opening of a page, when it calls the server, and the server calls or starts a different container, reads or writes data, or reaches an external system for that call.
  For a skill, an action is a command of a program that its `SKILL.md` runs.
  Two actions of one component that make the same calls are one action.
  Its control is the element that holds the controls of the two actions, for example their form, and the title of its view names each control, for example "Convert or Swap".
  The first step goes from the person to the container where the action starts, and the next steps are the calls of the action, in the order that the code makes them.
  An action that stays in its page, for example a choice that only draws the answer again, has no dynamic view.
- **The deployment comes from the source only when the source tells where the system runs.**
  Examples are a Dockerfile, a compose file, a Kubernetes manifest, a cloud template, or a start script that starts the app on one computer.
  If the source does not tell where the system runs, do not supply a deployment.
- **Ids come from the source, so that every run gives the same id to the same item.**
  Structurizr local keeps the layout of each view by these ids, and a later run keeps the name of each element by its id.
  Write each id in lowerCamelCase:
  - the software system: its name, for example `invFinSight`.
  - a runtime container: the name of the folder of its code, for example `public` or `scripts`, or else its runtime, for example `node`.
  - a store: its file name without the extension, for example `magicHistory` from `data/magic-history.yaml`; for files named by a value, the name of their folder, for example `data` from `data/{key}.yaml`; for a path that the configuration gives, the key of its object, for example `recordExport` from `recordExport.file`; for the storage of the browser, `localStorage`.
  - a component: the name of its first file without the extension, for example `fetchReport` from `scripts/fetch_report.py`, or `index` from `public/index.html`.
  - an external system: the key of the configuration object that holds its address or its path, for example `tpex` from `quotes.tpex.url`, or else the first label of its host.
    An external system that loads the app's module or calls its routes takes the role that the source gives it, for example `host`.
  - a person: the role that the source gives, for example `user` or `maintainer`.

  When two items with the same parent get the same id, put the name of the folder before it, for example `scriptsConfig`.
- **The name of an element comes from the source, in English.**
  - a component: the name of its first file without the extension, in words, for example `Fetch report`.
  - a runtime container: what runs in it, for example `Pages`, `Node server` or `Python scripts`.
  - a store: the name of its file, its folder or its configuration key, in words, for example `Magic history`, `Data` or `Record export`.
  - an external system: the English name that the code or its configuration gives it, for example `MOPS`, or else its id in words.
  - a person: the role, for example `User`.

  The descriptions and the verb phrases are in English, one sentence each.

## Writing the DSL

### Syntax

- Put the opening `{` at the end of the declaration line, never on a line of its own.
- A view key contains only `a-zA-Z0-9_-`.
- `autoLayout` always has a direction, for example `autoLayout lr`.
- With `include *`, a system context view or a container view shows only the elements that connect directly to the system in scope.
  A person who reaches the system only through an external system needs `include <person>`.
- Use `!identifiers hierarchical`, and refer to a container as `<system>.<container>`.
- Give the workspace `configuration { scope softwaresystem }`, because it describes one software system.

### Content

- Each element has a description of one sentence: a person, a software system, a container, a component and a deployment node.
- Each container and each component has a technology.
- Each person, software system, container and component has a `properties` block with the key `source`, the `source` of its item in model.yaml: `properties { "source" "scripts/fetch_report.py" }`.
  A deployment node has none.
- When the user selects no Deployment view, the software system also has the property `deployment` with the value `none`.
- Write a relationship as a verb phrase.
  Between two machines, put the protocol in the last quoted string: `a -> b "Reads the settings" "HTTPS"`.
  Never put the protocol in the verb phrase.
- A relationship from a person to a system usually has no protocol.
  Add one only when it gives information that the verb phrase cannot give.
  Never supply a protocol only to stop a finding of `inspect`.
- The descriptions, the verb phrases, the titles of the views and the comments are in English.
- Give each system that the app does not own the tag `"External System"`, with these exact words.
- The `styles` section has one entry for the tag `"External System"`: `background #999999` and `color #ffffff`.
  When the model has a container with the tag `"Database"`, add one entry for it: `shape cylinder`.
  The theme gives all other colors and shapes.

### Updating a Workspace File

- When workspace.dsl is already there, an element whose id it has keeps the name that it has there.
  The user can have given the element the name that an RSDC uses for it, so that the RSDC and its embedded views agree.
- When the source gives no deployment, the deployment environment of workspace.dsl that is there stays, and so does the property `deployment` of its software system: the user gave them in an earlier run.
- When the elements of workspace.dsl have no property `source`, an earlier c4 drew it from an RSDC: its deployment does not stay, because it names the containers by ids that the source does not give.
- All the rest comes from model.yaml again: the descriptions, the technologies, the sources, the relationships and the views.
- `check_dsl.py --previous` lists what changed: the elements added, removed and renamed, and the relationships added and removed.

### Themes

- Refer to a theme only by its raw GitHub URL.
  Never use `theme default` or a bare theme name, because they do not resolve.
  Never write a theme file.
- The default theme is `https://raw.githubusercontent.com/structurizr/themes/master/default/theme.json`.
- A deployment on a cloud uses `themes <default theme URL> <cloud theme URL>`.
  The cloud theme URL is `https://raw.githubusercontent.com/structurizr/structurizr/v2026.09.19/structurizr-themes/<directory>/theme.json`.
  `<directory>` is `amazon-web-services-2025.07`, `microsoft-azure-2025.11`, `google-cloud-platform-2025.09`, `oracle-cloud-infrastructure-2023.04` or `kubernetes`.
  Use the release tag, never `main`.

### Views

- Write the views in this order, with these keys:
  - `SystemContext`: a system context view of the software system.
  - `Containers`: a container view of the software system.
  - `Components-<container>`: a component view of each container that has components, with the id of the container, for example `Components-scripts`.
  - `Dynamic-<component>-<action>`: a dynamic view of each action, with the id of the component where the action starts, and the id of its control in the page or `load` for the opening of the page, for example `Dynamic-index-fetchForm`.
  - `Deployment-<environment>`: a deployment view of each deployment environment.
- A dynamic view has the software system as its scope, thus each step goes between two containers, or between a container and a person or an external system.
  Each step is a relationship that the model has, or that Structurizr shows from the relationships between components.
  A call between two components of one container is not a step.
- In a deployment view, the relationships between containers come from the model.
  Do not write them again between the deployment nodes.
  Write only a relationship that the model does not have.
- On a cloud, give each deployment node the exact tag of the cloud theme, for example `Amazon Web Services - Region` or `Amazon Web Services - Fargate`.

### Before the Run Ends

- `validate` gives `OK`, and the run says each finding of `inspect`.
- A finding of `inspect` about a relationship from a person, to a system, a container or a component, without a technology is expected.
  Say it, and keep the relationship as it is.
- A finding that the software system has containers but no documentation is also expected: an RSDC documents the app, and this model does not read it.
  Say it, and do not add `!docs`.
- A finding that the software system has containers but no decisions is also expected: this skill writes no ADR.
  Say it, and do not add `!adrs`.
- Each person, software system, container and component has its source: `check_dsl.py` lists each one that does not, as `no_source`.
- Count the elements and the relationships of each view from the export of the workspace, not by estimate.
