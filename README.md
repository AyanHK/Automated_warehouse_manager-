# Automated_warehouse_manager-
Python console app that simulates an automated warehouse, managing workers, robots, inventory and timed tasks, with robust error handling.
Automated Warehouse Manager



Features
Staff management: add and remove workers and robots, with duplicate-ID checks. The program won't let you remove one that is busy or doesn't exist.
Inventory: load stock from a text file (item,quantity per line) and add or update item quantities. Corrupted lines are reported with their line number.
Task assignment: tasks are given a type and a duration, and each one is paired with an idle worker and an idle robot. If no pair is free, the user is told.
Status checks: shows each task's remaining time, which never drops below zero. Finished tasks are cleared and their staff are released.
Live display: shows live updates of what is happening in the warehouse.
End-of-simulation report: summarises all warehouse operations.
Error handling
try/except around file loading, including a UnicodeDecodeError for non-text files and a message for a missing file.
Input validation with isinstance(), for example rejecting negative or non-integer quantities and durations.
Checks for duplicate IDs, busy workers or robots, and empty task types.
Concepts demonstrated

Functions and parameters, lists and dictionaries, loops and conditionals, file handling with with open(), enumerate(), string splitting, the time module and input validation.

Run it
bash
python warehouse.py

Replace warehouse.py with your actual file name.

Suggested topics: python, procedural-programming, error-handling, file-handling, simulation, warehouse-management, university-project

I based this on your report, so check that the feature list matches your final code. In particular, confirm the run command, the inventory file format, and how the live display and report work.
