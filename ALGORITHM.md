# Greedy Algorithm Explanation

## Overview

The exam timetable generator uses a **greedy algorithm** to schedule exams into available timeslots and rooms. A greedy algorithm makes the locally optimal choice at each step, hoping to find a global optimum.

## Algorithm Details

### Greedy Strategy

1. **Process exams sequentially** - Each exam is considered one at a time
2. **Find earliest available slot** - For each exam, search for the earliest timeslot
3. **Check constraints** - Verify no conflicts exist:
   - Room is available and has sufficient capacity
   - Instructor is not already assigned to another exam
4. **Assign immediately** - If valid slot found, assign exam to it
5. **Mark as occupied** - Update room and instructor availability

### Pseudocode

```
GREEDY_SCHEDULE(exams, rooms, timeslots):
    for each exam in exams:
        scheduled = FALSE
        for each timeslot in timeslots (in order):
            if instructor_available(timeslot) then:
                for each room in rooms:
                    if room_available(timeslot) AND 
                       room_capacity >= exam.students then:
                        SCHEDULE(exam, timeslot, room)
                        scheduled = TRUE
                        break
            if scheduled then break
        
        if NOT scheduled then:
            MARK_AS_UNSCHEDULED(exam)
    
    return schedule
```

## Complexity Analysis

- **Time Complexity**: O(n × m × k)
  - n = number of exams
  - m = number of timeslots
  - k = number of rooms
  
- **Space Complexity**: O(n + m + k)
  - Stores exam, room, and timeslot information

## Advantages

✓ **Simple and fast** - Quick scheduling in O(n×m×k)
✓ **Deterministic** - Same input always produces same output
✓ **Easy to implement** - Straightforward logic
✓ **Local decision making** - No complex backtracking

## Disadvantages

✗ **Not optimal** - May not find the best possible schedule
✗ **Order-dependent** - Different input order yields different results
✗ **Limited conflict resolution** - Cannot move already scheduled exams
✗ **No optimization** - Doesn't minimize room utilization or exam distribution

## Conflict Detection

### Room Conflicts
```
Room is occupied if:
  - Another exam is scheduled in same room at overlapping time
```

### Instructor Conflicts
```
Instructor conflict if:
  - Same instructor assigned to multiple exams at same timeslot
```

### Capacity Conflicts
```
Room unsuitable if:
  - Room capacity < number of exam students
```

## Example Execution

**Input:**
- Exams: CS101 (50 students), CS102 (45 students)
- Rooms: Room-A (100 capacity), Room-B (60 capacity)
- Timeslots: Monday 9:00, Monday 14:00

**Execution:**
1. Process CS101 (50 students)
   - Try Monday 9:00 → Room-A available and has capacity → **Assign CS101 to Monday 9:00, Room-A**
   
2. Process CS102 (45 students)
   - Try Monday 9:00 → Room-A occupied
   - Try Monday 14:00 → Room-A available and has capacity → **Assign CS102 to Monday 14:00, Room-A**

**Output:**
- CS101: Monday 9:00, Room-A
- CS102: Monday 14:00, Room-A

## Improvement Opportunities

1. **Sort exams by priority** - Process high-priority exams first
2. **Room selection strategy** - Choose smallest sufficient room
3. **Backtracking** - Move already scheduled exams if needed
4. **Multi-objective optimization** - Balance multiple criteria
5. **Constraint propagation** - Pre-compute compatible assignments

## Implementation Details (Ada)

The Ada implementation includes:

- **Data_Types.ads** - Type definitions and structures
- **Scheduler.ads/adb** - Core greedy algorithm
- **Exam_Timetable.ads/adb** - High-level interface
- **Main_Program.adb** - Entry point

Key functions:
- `Schedule_Exams_Greedy()` - Main algorithm
- `Is_Room_Available()` - Check room availability
- `Check_Instructor_Conflict()` - Check instructor conflicts
- `Check_Student_Conflict()` - Check student conflicts

## References

- Greedy Algorithms: https://en.wikipedia.org/wiki/Greedy_algorithm
- Timetable Scheduling: https://en.wikipedia.org/wiki/Timetable
- Constraint Satisfaction: https://en.wikipedia.org/wiki/Constraint_satisfaction_problem
