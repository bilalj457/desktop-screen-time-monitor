# Desktop Screen-Time & App Monitor

A beginner-friendly Python project that tracks active desktop windows, records screen time, and generates a simple daily usage report.

## About the Project

I created this project during my 18th week of learning Python.

The goal of this project is to understand how Python can interact with desktop windows, track time, store information in JSON files, and display useful reports.

## Features

- Detects the currently active desktop window
- Checks the active window every 5 seconds
- Tracks time spent on each window
- Saves daily screen-time data in a JSON file
- Displays a daily usage report
- Shows the total recorded screen time
- Saves data when the program is stopped
- Runs in the terminal without a graphical interface

## Technologies Used

- Python
- pywin32
- time
- datetime
- json
- os

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/desktop-screen-time-monitor.git
```

**2. Open the project folder**

```bash
cd desktop-screen-time-monitor
```

**3. Install the required library**

```bash
pip install -r requirements.txt
```

## How to Run

Start monitoring:

```bash
python monitor.py
```

The program will display the currently active window every 5 seconds.

Press `Ctrl+C` to stop monitoring.

To view today's screen-time report:

```bash
python reporter.py
```

## Example Output

**Monitor:**

```text
===== Desktop Screen-Time Monitor =====
Tracking your active windows...
Press Ctrl+C to stop.

Active Window: Visual Studio Code
Active Window: Google Chrome
Active Window: Google Chrome
```

**Daily Report:**

```text
===== Daily Screen-Time Report =====
Date: 2026-12-17

Window: Google Chrome
Time: 10 minutes 30 seconds
------------------------------
Window: Visual Studio Code
Time: 5 minutes 15 seconds
------------------------------
Total Screen Time: 15 minutes
```

The example values are for demonstration.

## Python Concepts Practiced

- Variables
- Functions
- Dictionaries
- While loops
- For loops
- If-else statements
- File handling
- JSON
- Importing libraries
- Exception handling
- Working with dates and time

## Limitations

- This version works on Windows.
- It tracks window titles rather than identifying individual application processes.
- Browser tabs are only distinguishable when their titles appear in the active window title.
- Screen time is estimated using 5-second checks.
- It does not detect idle time.
- The monitor must be running to collect data.

## Future Improvements

- I will try to add idle-time detection.
- I will add a weekly screen-time report.
- I will try to group windows by application name.
- I will add screen-time percentages.
- I will try to create a simple graphical interface.

## Author

Created as part of my Python learning journey — Week 18.