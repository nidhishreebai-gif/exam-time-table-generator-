# Test Cases and Examples

## Test Case 1: Basic Scheduling

**Description**: Simple case with few exams and rooms

**Input**:
```
Exams: 3
  - CS101: 50 students, 120 min
  - CS102: 45 students, 120 min
  - MATH101: 60 students, 120 min

Rooms: 2
  - Room-A: 100 capacity
  - Room-B: 80 capacity

Timeslots: 3
  - Monday 9:00 (120 min)
  - Monday 14:00 (120 min)
  - Tuesday 9:00 (120 min)
```

**Expected Output**:
```
CS101 → Monday 9:00, Room-A
CS102 → Monday 14:00, Room-A (or Room-B)
MATH101 → Tuesday 9:00, Room-A (or Room-B)
Success Rate: 100%
```

## Test Case 2: Instructor Conflict

**Description**: Multiple exams with same instructor

**Input**:
```
Exams: 2
  - CS101: 50 students, Instructor-1
  - CS102: 45 students, Instructor-1

Timeslots: 2
  - Monday 9:00
  - Monday 14:00
```

**Expected Output**:
```
CS101 → Monday 9:00
CS102 → Monday 14:00
Note: Exams scheduled at different times (instructor conflict avoided)
```

## Test Case 3: Insufficient Rooms

**Description**: More exams than available rooms/slots

**Input**:
```
Exams: 10
Rooms: 2
Timeslots: 3
Total slots: 2 × 3 = 6

Expected: Some exams cannot be scheduled
```

**Expected Output**:
```
Successfully Scheduled: 6
Failed to Schedule: 4
Success Rate: 60%
```

## Test Case 4: Room Capacity Constraint

**Description**: Exam exceeds room capacity

**Input**:
```
Exams: 1
  - LargeExam: 150 students, 120 min

Rooms: 2
  - Room-A: 100 capacity
  - Room-B: 80 capacity

Timeslots: 1
  - Monday 9:00
```

**Expected Output**:
```
LargeExam: NOT SCHEDULED
Reason: No room with sufficient capacity (need 150, max available is 100)
```

## Test Case 5: All Slots Full

**Description**: Perfect resource utilization

**Input**:
```
Exams: 6
Rooms: 2
Timeslots: 3

All exams have:
- Different instructors (no conflicts)
- Students ≤ room capacity
- 120 minute duration
```

**Expected Output**:
```
Successfully Scheduled: 6/6
Success Rate: 100%
Room Utilization: 100%
```

## Test Case 6: Priority-Based Scheduling

**Description**: Exams with different priorities

**Input**:
```
Exams:
  1. FinalExam: Priority 10 (highest)
  2. Midterm: Priority 5
  3. Quiz: Priority 1 (lowest)

Limited Slots: 2
```

**Note**: Current implementation processes in order.
To implement priority-based scheduling, modify Sort_Exams() function.

**Expected**: After sorting by priority, FinalExam should be scheduled first.

## Test Case 7: Multiple Days

**Description**: Exam scheduling across multiple days

**Input**:
```
Days: Monday to Friday
Timeslots per day: 4 (9:00, 11:30, 14:00, 16:30)
Total slots: 5 × 4 = 20

Exams: 15
```

**Expected Output**:
```
Successfully Scheduled: 15/15
Exams spread across Monday-Friday
```

## Test Case 8: Edge Case - Single Exam

**Description**: Minimal test with one exam

**Input**:
```
Exams: 1 (CS101, 50 students)
Rooms: 1 (Room-A, 100 capacity)
Timeslots: 1 (Monday 9:00)
```

**Expected Output**:
```
Successfully Scheduled: 1/1
CS101 → Monday 9:00, Room-A
```

## Test Case 9: No Available Slot

**Description**: No valid timeslot for exam

**Input**:
```
Exams: 1 (duration: 240 minutes)
Timeslots: 1 (120 minute slot)
```

**Expected Output**:
```
NOT SCHEDULED - Insufficient time slot duration
```

## Test Case 10: Complex Scenario

**Description**: Real-world complexity

**Input**:
```
Exams: 20
Rooms: 5
Timeslots: 15
Instructors: 10
Student assignments: Complex

Constraints:
- Multiple instructors
- Varying capacities
- Different durations
- Conflicting time preferences
```

**Expected Output**:
```
Successfully Scheduled: 18-20 (depends on constraints)
Utilization: 70-90%
Some exams may fail due to tight constraints
```

## Performance Metrics to Track

1. **Success Rate**: (Successfully Scheduled / Total Exams) × 100%
2. **Room Utilization**: (Used Slots / Total Slots) × 100%
3. **Time Complexity**: O(n × m × k) where n=exams, m=timeslots, k=rooms
4. **Execution Time**: Measure in milliseconds

## Running Tests

To run a specific test:

1. Modify `Load_Sample_Data()` in `exam_timetable.adb`
2. Change the exams, rooms, and timeslots to match test case
3. Recompile: `gnatmake main_program.adb`
4. Run and verify output

## Example Test Case Implementation

```ada
procedure Load_Test_Case_1 is
begin
  Scheduler.Initialize_Scheduler;
  
  -- Add exams
  Scheduler.Add_Exam ("CS101", 120, 50, 1, 5);
  Scheduler.Add_Exam ("CS102", 120, 45, 2, 4);
  Scheduler.Add_Exam ("MATH101", 120, 60, 3, 3);
  
  -- Add rooms
  Scheduler.Add_Room ("Room-A", 100);
  Scheduler.Add_Room ("Room-B", 80);
  
  -- Add timeslots
  Scheduler.Add_Timeslot (Monday, 9, 0, 120);
  Scheduler.Add_Timeslot (Monday, 14, 0, 120);
  Scheduler.Add_Timeslot (Tuesday, 9, 0, 120);
end Load_Test_Case_1;
```

## Validation Checklist

- [ ] All exams either scheduled or marked as unscheduled
- [ ] No room double-booking (same room, overlapping times)
- [ ] No instructor double-booking (same time)
- [ ] Room capacity >= exam students for all scheduled exams
- [ ] Output file generated successfully
- [ ] Statistics computed correctly
- [ ] No memory leaks or runtime errors
