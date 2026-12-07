#!/usr/bin/env python3
"""Check today's cleaning tasks from the weekly schedule.

Reads the weekly_schedule.json and outputs today's tasks for the
designated parent or all family members.

Usage:
    python3 check_today.py              # Show today's tasks for all
    python3 check_today.py parent1      # Show today's tasks for parent1
    python3 check_today.py parent2      # Show today's tasks for parent2
"""

import json
import sys
from datetime import datetime
from pathlib import Path


def load_schedule(schedule_path="weekly_schedule.json"):
    """Load the weekly schedule from JSON file."""
    path = Path(schedule_path)
    if not path.exists():
        print(f"Schedule file {schedule_path} not found.", file=sys.stderr)
        sys.exit(1)
    with open(path, "r") as f:
        return json.load(f)


def get_current_day():
    """Get today's day name (monday, tuesday, etc.)."""
    return datetime.now().strftime("%.A").lower()


def get_tasks_for_day(schedule, day, parent=None):
    """Get tasks for a specific day and optional parent."""
    if day not in schedule:
        return f"No tasks scheduled for {day}."
    
    day_tasks = schedule[day]
    
    if parent:
        if parent in day_tasks:
            return day_tasks[parent]
        else:
            return f"No tasks assigned to {parent} for {day}."
    
    # Return all tasks for the day
    result = [f"{day.title()}:"]
    for parent, task_list in day_tasks.items():
        if task_list:
            result.append(f"  {parent}: {', '.join(task_list)}")
    return "\n".join(result)


def main():
    # Determine which parent to show (default: both)
    args = sys.argv[1:]
    target_parent = args[0] if args and args[0] in ("parent1", "parent2") else None

    schedule = load_schedule()
    today = get_current_day()

    tasks = get_tasks_for_day(schedule, today, target_parent)
    print(tasks)


if __name__ == "__main__":
    main()
