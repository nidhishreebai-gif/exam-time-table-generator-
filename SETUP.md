# Project Setup and Compilation Guide

## Prerequisites

You need to have the following installed:

1. **GNAT (GNU Ada Compiler)**
   - Windows: Download from [https://www.adacore.com/download](https://www.adacore.com/download)
   - Linux: `sudo apt-get install gnat-11` (or equivalent)
   - macOS: `brew install gnat`

2. **Text Editor or IDE**
   - VS Code (recommended)
   - GNAT Studio
   - Any text editor

## Project Structure

```
exam_timetable/
├── src/
│   ├── main_program.adb              # Entry point
│   ├── exam_timetable.ads            # Main package specification
│   ├── exam_timetable.adb            # Main package implementation
│   ├── scheduler.ads                 # Scheduler specification
│   ├── scheduler.adb                 # Scheduler implementation
│   └── data_types.ads                # Data type definitions
├── data/
│   └── input_data.txt                # Sample input data
├── output/
│   └── timetable.txt                 # Generated output (created at runtime)
├── build.bat                         # Windows build script
├── build.sh                          # Linux/macOS build script
├── README.md                         # Project overview
└── ALGORITHM.md                      # Algorithm documentation
```

## Windows Compilation

### Method 1: Using Build Script

1. Open Command Prompt
2. Navigate to project directory: `cd exam_timetable`
3. Run: `build.bat`
4. Executable will be created as `src/exam_timetable.exe`

### Method 2: Manual Compilation

```bash
cd src
gnatmake main_program.adb -o exam_timetable.exe
cd ..
```

## Linux/macOS Compilation

### Method 1: Using Build Script

1. Open Terminal
2. Navigate to project directory: `cd exam_timetable`
3. Make script executable: `chmod +x build.sh`
4. Run: `./build.sh`
5. Executable will be created as `src/exam_timetable`

### Method 2: Manual Compilation

```bash
cd src
gnatmake main_program.adb -o exam_timetable
cd ..
```

## Running the Program

### Windows

```bash
cd src
exam_timetable.exe
```

Or from project root:
```bash
src\exam_timetable.exe
```

### Linux/macOS

```bash
cd src
./exam_timetable
```

Or from project root:
```bash
./src/exam_timetable
```

## Output

The program will:

1. Load exam and resource data (from `data/input_data.txt` or use defaults)
2. Run greedy scheduling algorithm
3. Display results in console
4. Save detailed timetable to `output/timetable.txt`
5. Display scheduling statistics

## Expected Output

```
========================================
EXAM TIMETABLE GENERATOR
Using Greedy Algorithm
========================================

Step 1: Loading exam and resource data...
Sample data loaded successfully!

Step 2: Generating timetable with greedy algorithm...
Starting Greedy Scheduling Algorithm...
Processing  8 exams
Scheduled: CS101 on MONDAY in room Room-A1
...

Step 3: Displaying results...
Exam: CS101
  Duration:  120 minutes
  Students:  50
  Day: MONDAY, Time:  9: 0
  Room: Room-A1 (Capacity:  100)
...

Step 4: Scheduling statistics...
Total Exams:  8
Successfully Scheduled:  8
Success Rate:  100.000000%
...
```

## Modifying Input Data

Edit `data/input_data.txt` to:
- Add/remove exams
- Add/remove rooms
- Add/remove timeslots
- Change instructor availability

The program currently uses hardcoded sample data in the `Load_Sample_Data()` function. To parse the input file, modify:
```ada
procedure Load_Data (Filename : String) is
  -- Add file parsing logic here
```

## Troubleshooting

### Issue: "gnatmake not found"
**Solution**: Ensure GNAT is installed and in PATH

### Issue: Compilation errors
**Solution**: 
- Check Ada syntax
- Verify all files are in `src/` directory
- Ensure file names match in code

### Issue: "output/timetable.txt" not created
**Solution**:
- Ensure `output/` directory exists
- Check file permissions
- Verify disk space

### Issue: No output to console
**Solution**:
- Check if program ran successfully
- Review error messages in command prompt/terminal

## Extending the Project

1. **Implement file parser**: Parse `data/input_data.txt` format
2. **Add constraint handling**: More sophisticated conflict detection
3. **Implement sorting**: Sort exams by priority before scheduling
4. **Add bactracking**: Allow rescheduling already assigned exams
5. **Optimize room selection**: Choose smallest sufficient room
6. **Add student tracking**: Track which students are in which exams

## Ada Compilation Options

Additional `gnatmake` options:

```bash
# Generate optimized code
gnatmake main_program.adb -O2

# Enable debugging symbols
gnatmake main_program.adb -g

# Verbose output
gnatmake main_program.adb -v

# Generate assembly code
gnatmake main_program.adb -S
```

## Useful Ada Resources

- GNAT User's Guide: https://docs.adacore.com/gnat_ugn/
- Ada 2012 Reference Manual: https://www.adaic.org/
- AdaCore Learning: https://www.adacore.com/learn

## Support

For issues or questions:
1. Check ALGORITHM.md for algorithm explanation
2. Review code comments in source files
3. Check Ada documentation
4. Verify project structure matches expectations
