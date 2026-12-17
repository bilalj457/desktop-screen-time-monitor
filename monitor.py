import time
import json
import os
from datetime import date
import win32gui


def get_active_window():
    window = win32gui.GetForegroundWindow()
    title = win32gui.GetWindowText(window)

    if title == "":
        return "Unknown Window"

    return title


def load_data(filename):
    if os.path.exists(filename):
        with open(filename, "r") as file:
            return json.load(file)

    return {}


def save_data(filename, usage):
    with open(filename, "w") as file:
        json.dump(usage, file, indent=4)


def main():
    print("===== Desktop Screen-Time Monitor =====")
    print("Tracking your active windows...")
    print("Press Ctrl+C to stop.\n")

    usage = {}
    today = str(date.today())
    filename = "usage_" + today + ".json"

    usage = load_data(filename)

    try:
        while True:
            window = get_active_window()

            if window in usage:
                usage[window] += 5
            else:
                usage[window] = 5

            print("Active Window:", window)

            save_data(filename, usage)

            time.sleep(5)

    except KeyboardInterrupt:
        save_data(filename, usage)
        print("\nTracking stopped.")
        print("Your screen-time data has been saved.")


main()