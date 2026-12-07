#!/usr/bin/env python3
"""Generate a personalized weekly cleaning schedule using local Ollama AI.

This script reads a household profile JSON and uses Llama via Ollama to
produce a customized cleaning schedule. No API keys, no cloud, everything
runs locally.

Usage:
    python3 generate_schedule.py household_profile.json

The output is written to weekly_schedule.json in the same directory.
"""

import json
import subprocess
import sys
import os
from pathlib import Path


def load_profile(profile_path):
    """Load the household profile from a JSON file."""
    with open(profile_path, "r") as f:
        return json.load(f)


def build_llama_prompt(profile):
    """Build the prompt for Llama to generate a cleaning schedule."""
    family_size = profile.get("family_size", 4)
    children_ages = profile.get("children_ages", [])
    available_evenings = profile.get("available_evenings", 3)
    available_weekends = profile.get("available_weekends", 2)
    rooms = profile.get("rooms", ["kitchen", "bathroom", "bedroom", "living_room"])

    children_str = ", ".join(children_ages) if children_ages else "no children"

    prompt = f"""Family profile:
- Family size: {family_size} people
- Children's ages: {children_str}
- Available evenings per week: {available_evenings}
- Available weekend days per week: {available_weekends}
- Rooms in home: {", ".join(rooms)}

Generate a weekly cleaning schedule for this family. The schedule should:
1. Distribute tasks across {available_evenings} evenings and {available_weekends} weekend days
2. Assign tasks to "parent1" and "parent2" each day
3. Focus on one room per day or time block
4. Keep each task to 15-30 minutes maximum
5. Rotate rooms so everything gets cleaned weekly
6. Consider children's ages - assign age-appropriate tasks
7. Output as valid JSON with this structure:
   {{
     "monday": {{
       "parent1": ["task1", "task2"],
       "parent2": ["task3", "task4"]
     }},
     "tuesday": ...
     ...
     "sunday": ...
   }}
8. Include at least 3 rooms in the weekly rotation
9. Make no task longer than 30 minutes
10. Ensure every room appears at least once per week

Keep the output as pure JSON only - no explanatory text, no markdown, just the JSON object."""
    return prompt


def query_llama(prompt):
    """Query the local Llama model via Ollama."""
    try:
        result = subprocess.run(
            ["ollama", "run", "llama2"],
            input=prompt,
            capture_output=True,
            text=True,
            timeout=120,
        )
        if result.returncode != 0:
            print(f"Llama error: {result.stderr}", file=sys.stderr)
            return None
        return result.stdout.strip()
    except subprocess.TimeoutExpired:
        print("Llama query timed out", file=sys.stderr)
        return None
    except FileNotFoundError:
        print("Ollama not found. Install from https://ollama.com", file=sys.stderr)
        return None


def parse_schedule(output):
    """Parse the JSON output from Llama."""
    try:
        # Llama might output with markdown code fences - strip if present
        text = output
        if text.startswith("```"):
            lines = text.split("\n")
            # Find the JSON content between fences
            in_fence = False
            json_lines = []
            for line in lines:
                if line.startswith("```"):
                    in_fence = not in_fence
                    if not in_fence and json_lines:
                        break
                elif in_fence:
                    json_lines.append(line)
            text = "\n".join(json_lines)

        schedule = json.loads(text.strip())
        # Validate structure
        if not isinstance(schedule, dict):
            raise ValueError("Schedule must be a dict")
        for day, tasks in schedule.items():
            if not isinstance(tasks, dict):
                raise ValueError(f"Day {day} tasks must be a dict")
            for parent, task_list in tasks.items():
                if not isinstance(task_list, list):
                    raise ValueError(f"Parent {parent} tasks must be a list")
        return schedule
    except json.JSONDecodeError as e:
        print(f"Failed to parse JSON from Llama: {e}", file=sys.stderr)
        print(f"Raw output (first 500 chars): {output[:500]}", file=sys.stderr)
        return None


def save_schedule(schedule, output_path="weekly_schedule.json"):
    """Save the schedule to a JSON file."""
    with open(output_path, "w") as f:
        json.dump(schedule, f, indent=2)
    print(f"Schedule saved to {output_path}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 generate_schedule.py <household_profile.json>", file=sys.stderr)
        sys.exit(1)

    profile_path = sys.argv[1]
    profile = load_profile(profile_path)
    prompt = build_llama_prompt(profile)

    print("Querying local Llama model for schedule generation...")
    output = query_llama(prompt)

    if not output:
        sys.exit(1)

    schedule = parse_schedule(output)
    if not schedule:
        sys.exit(1)

    save_schedule(schedule)


if __name__ == "__main__":
    main()
