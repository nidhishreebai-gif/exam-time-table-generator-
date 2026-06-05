#!/bin/bash
# Build script for Exam Timetable Generator (Linux/macOS)

echo "========================================"
echo "Building Exam Timetable Generator"
echo "========================================"
echo

cd src

echo "Compiling Ada files..."
gnatmake main_program.adb -o exam_timetable

if [ $? -eq 0 ]; then
    echo
    echo "Build successful!"
    echo "Executable: exam_timetable"
    echo
    echo "To run: ./exam_timetable"
else
    echo
    echo "Build failed!"
    exit 1
fi

cd ..
