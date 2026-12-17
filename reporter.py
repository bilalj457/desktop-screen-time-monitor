import json
import os
from datetime import date


def show_report():
    today = str(date.today())
    filename = "usage_" + today + ".json"

    if not os.path.exists(filename):
        print("No screen-time data found for today.")
        return

    with open(filename, "r") as file:
        usage = json.load(file)

    if not usage:
        print("No usage recorded yet.")
        return

    total_seconds = sum(usage.values())

    print("===== Daily Screen-Time Report =====")
    print("Date:", today)
    print()

    for app, seconds in sorted(
        usage.items(),
        key=lambda item: item[1],
        reverse=True
    ):
        minutes = seconds // 60
        remaining_seconds = seconds % 60

        print("Window:", app)
        print("Time:", minutes, "minutes", remaining_seconds, "seconds")
        print("------------------------------")

    total_minutes = total_seconds // 60

    print("Total Screen Time:", total_minutes, "minutes")


show_report()