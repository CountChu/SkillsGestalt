# Types of Data

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-16`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: reader.

This document gives the three types of data, and the defects to look for when data moves through a system.
Each document that shows how data moves refers to this document, and tells only how it shows these items.
In this document, a writer is a part of the system that writes a data item, and a reader is a part that reads it.

# The Three Types

Each data item is of one of three types, and of only one:

- A **record**: data that a writer writes, and that the system keeps after the run that wrote it.
  A record is only data that the system keeps.
- An **external input**: data that comes from a source external to the system, and that stays when a run ends.
  An example is a file that the system only reads.
  No writer in the system writes an external input.
  A role external to the system can change it manually between runs.
  - **The exception: a record of a previous run.**
    A run can read a record that a previous run of the system wrote, for example to start from the result of that run.
    When the run only reads this record, the record is an external input for that run.
    No writer in the run writes it.
    The document that shows how the data moves must tell which writer of the previous run wrote the record, and how the run finds it.
- **One-run data**: data that is there only during one run.
  Its type does not depend on its source: it can be a request that a caller supplies, or a result that the system gives back.

# What Counts as a Defect

- **A record with more than one writer.**
  Each record has one writer, and only one.
  If necessary, divide a record into some records that each have one writer.
  If a record has two writers, one writer can operate again and erase the result of the other writer.
  The system does not tell you about this.
  - **The exception: a record that writers change in turn.**
    Some writers can change one record in turn.
    Then each writer after the first one reads the record and also writes it.
    Thus, each writer adds to the record that the previous writer left, and erases no part of it.
    This record is not a defect.

    When the first writer also reads the record, the record was there before the run started.
    A reader before the first writer can read the record.
    That reader reads the record in the condition that it found it, not the data that a subsequent writer writes.

    A record of this type causes one problem.
    When its first writer operates again, it does again the work of the other writers.
    Thus, the document that shows how the data moves must tell the procedure for this condition:
    - The first writer gets approval before it replaces the record.
    - Or, the other writers operate again.
- **Data with no source.**
  Each data item that a reader reads must have a source, as its type tells:
  - An external input: its source is external to the system.
  - A record: a writer in the system writes it.
  - One-run data: a writer in the system writes it, or a role external to the system supplies it.

  If a record or one-run data has no such source, no part of the system and no role makes it.
  You find this error only the first time that the data is missing.
