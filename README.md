# Exam Timetable Generator - Greedy Algorithm in Ada

A mini project implementing an exam scheduling system using a greedy algorithm, written entirely in Ada.

## Project Overview

This project generates an optimized exam timetable by assigning exams to available timeslots using a greedy algorithm approach. The scheduler minimizes conflicts and ensures efficient use of resources.

## Features

- **Greedy Algorithm**: Assigns exams sequentially to earliest available timeslots
- **Conflict Detection**: Prevents:
  - Multiple exams in same room at same time
  - Same student taking multiple exams simultaneously
  - Same instructor proctoring multiple exams simultaneously
- **Resource Management**: Tracks rooms, timeslots, and instructor availability
- **Flexible Configuration**: Easy to modify exam and resource parameters

## Algorithm Description

The greedy algorithm works as follows:

1. Sort exams by priority (e.g., number of students, course level)
2. For each exam in order:
   - Find the earliest timeslot and available room
   - Check for conflicts with already scheduled exams
   - Schedule the exam if no conflicts exist
   - Mark resources as occupied
3. Generate the final timetable

## Project Structure

```
exam_timetable/
├── src/
│   ├── exam_timetable.adb          # Main program
│   ├── exam_timetable.ads          # Package specification
│   ├── scheduler.adb               # Scheduling algorithm implementation
│   ├── scheduler.ads               # Scheduler package spec
│   ├── data_types.ads              # Core data structures
│   └── utils.adb, utils.ads        # Utility functions
├── data/
│   └── input_data.txt              # Sample exam and resource data
├── output/
│   └── timetable.txt               # Generated timetable output
└── README.md

```

## Compilation

```bash
cd src
gnatmake exam_timetable.adb
```

## Execution

```bash
./exam_timetable
```

## Input Format

Exams and resources are defined in `data/input_data.txt`:
- Exams: Course code, Duration, Number of Students, Instructor
- Rooms: Room ID, Capacity
- Timeslots: Time, Date

## Output

The generated timetable is saved to `output/timetable.txt` with:
- Exam details
- Assigned timeslot and room
- Conflict status

## Example

See sample output in `output/timetable.txt` after first run.

## Complexity

- Time Complexity: O(n * m * k) where n = exams, m = timeslots, k = rooms
- Space Complexity: O(n + m + k)

## Future Enhancements

- Multi-objective optimization (minimize room changes, spread exams evenly)
- Constraint handling (professor availability, exam duration preferences)
- Backtracking to improve schedule quality
- GUI for timetable visualization
