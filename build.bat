@echo off
REM Build script for Exam Timetable Generator

setlocal enabledelayedexpansion

echo ========================================
echo Building Exam Timetable Generator
echo ========================================
echo.

cd src

echo Compiling Ada files...
gnatmake main_program.adb -o exam_timetable.exe

if %errorlevel% equ 0 (
    echo.
    echo Build successful!
    echo Executable: exam_timetable.exe
    echo.
    echo To run: exam_timetable.exe
) else (
    echo.
    echo Build failed!
    exit /b 1
)

cd ..
pause
