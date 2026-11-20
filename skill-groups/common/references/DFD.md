# DFD

> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-13`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-15`  `d7c1ecdbb1c5`
> [[data-types]]  `2026-11-16`  `fd7ca95c5d9f`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: agent, black, blue, box, caller, catalog, cylinder, defect, diagram, document, dotted arrow, dotted line, double-edged box, flag, hexagon, legend, line, mermaid, operating system, parallelogram, parameter, query, section, setting, skill, table, two-headed arrow, user, writer.

A DFD (data flow diagram) shows how data moves through the processes of a flow.
This document gives the items that are the same in all DFDs.
These items are the shapes, the lines, and how a DFD shows the types of data and the two defects to look for.
[data-types.md](data-types.md) gives the types of data and the defects.
Thus, each document that shows a DFD refers to this document, and does not give these items again.
The section that gives the rules for a flow also tells the items that the flow must contain.

# Types of Data

Each data item that a DFD shows is of one of three types, and of only one: a record, an external input or one-run data.
[data-types.md](data-types.md) gives these types.

- The lines of a DFD show which data gets to a record.
  If a record can also be data that the system does not keep, the lines do not show which data the system keeps.
- No process writes an external input, and the DFD shows this.

# Shapes

- Each type of data has a different shape, and each **process** has a fourth shape.
  A process is a unit of work, not a process of the operating system.
- A role interacts with the system, but is not a part of it.
  Examples are the caller, and the person who changes an input manually.
  The DFD shows a role in a fifth shape, with the data that the role reads and the data that it supplies.
  If the DFD does not show the role, an output that goes to the role has no end on the diagram.
  Also, an input that the role supplies has no source on the diagram.
- **A process that runs a program of an RSDC system has a sixth shape.**
  An example is a step of a skill that runs a program of a system.
  The DFD does not show the data that the program reads and writes in the system.
  The RSDC of the system gives this data in its read/write table, and the legend refers to that table.

# Lines

- A solid line moves data.
  A two-headed arrow is data that one process reads and also writes.
- Solid lines have two colors, one for each of these two types of data:
  1. Data that a process writes into a record, or uses to make a part of a record.
  2. Data that stops at the process or the role that gets it.
     An example is the data that a check reads, when the check writes no data.

  Data that only controls how a process operates is of the second type.
  For example, a parameter or a setting is data of the second type.
  This rule also applies when that process writes a record.
- A dotted line moves no data.
  It shows only a sequence, or a change that a person makes manually.
- A line is data that moves while the flow operates.
  When one document refers to a different document, no data moves.
  Thus, the DFD shows no line between the two documents.
  If the DFD shows a line there, the line tells that a process reads data, but no process reads it.
  Then the person or the agent that reads the DFD looks for data that is not there.
- Below the diagram, a legend identifies each shape and each type of line.

# Example

The example is a system that finds data in a catalog.
The system finds the results for the query of a user in the catalog.
The system also counts each query.
The diagram that follows uses mermaid, with the shapes and the colors of all DFDs:

```mermaid
flowchart TB
    USER{{"User"}}
    EDITOR{{"Editor"}}
    QUERY>"Query"]
    CAT[/"Catalog"/]
    SET[/"Settings"/]
    RES>"Results"]
    HITS[("Search counts")]

    USER --> QUERY
    QUERY --> S1(["Search"])
    CAT --> S1
    S1 --> RES
    RES --> USER
    QUERY --> S2(["Count the search"])
    SET --> S2
    S2 <--> HITS
    EDITOR -.-> CAT

    linkStyle 0,5,7 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- Parallelograms are external inputs: Catalog and Settings.
- Flags are one-run data: Query and Results.
- The cylinder, Search counts, is a record.
- Rounded boxes are processes: Search, and Count the search.
- A process that runs a program of an RSDC system is a double-edged box, `[["…"]]`, and the example has no such process.
- Hexagons are roles external to the system.
  The User supplies the Query and reads the Results.
  The Editor changes the Catalog manually.
- Solid arrows move data.
  The two-headed arrow is Search counts, which Count the search reads and also writes.
- Blue arrows move data that goes into a record.
  The Query goes from the User into Count the search, and becomes a part of Search counts.
  Black arrows move data that stops at the process that gets it.
  One black arrow moves the same Query into Search, which keeps no data.
  The other black arrow moves Settings, which only controls how Count the search operates.
  This arrow is black, although Count the search writes a record.
- The dotted arrow moves no data.
  It is the change that the Editor makes manually.

# What Counts as a Defect

[data-types.md](data-types.md) gives the two defects to look for.
A DFD shows them as follows:

- **A record with more than one writer**: lines from two or more processes write into the record.
  It is not a defect when a two-headed arrow is between the record and each process after the first writer.
  Then the processes change the record in turn.
- **Data with no source**: a process reads data that is not an external input, and no line goes into that data from a role or a process.
