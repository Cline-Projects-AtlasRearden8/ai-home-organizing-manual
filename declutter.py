#!/usr/bin/env python3
"""Simple declutter session launcher.

Start a 15-minute declutter session for a specific room.
Uses local Ollama AI to generate a room-specific prompt.

Usage:
    python3 declutter.py kitchen
    python3 declutter.py bedroom
    python3 declutter.py "primary bedroom"
"""

import json
import subprocess
import sys
from pathlib import Path


ROOM_PROMPTS = {
    "kitchen": '''I have a kitchen with standard appliances (refrigerator, stove, microwave, dishwasher), a pantry, and counter space. My family is 4 people (2 adults, 2 children ages 5 and 8). We cook at home 5 nights per week. Generate a 15-minute decluttering plan for the kitchen that identifies: (1) which 3 maximum items should stay on counter, (2) which expired pantry items to toss, (3) which rarely-used appliances to move to a cabinet, (4) organization tips for plastic container lids. Keep it specific and actionable.''',
    
    "living_room": '''My living room is 15x20 feet with a sofa, two armchairs, a coffee table, and a TV stand. Family of 4 (parents and children ages 5, 8). We use this room for evening TV time and weekend activities. Generate a 15-minute decluttering plan that identifies: (1) which remotes to keep/recycle, (2) which magazines to keep vs toss, (3) which toys should move to children's rooms, (4) cable management for the TV stand area. Make it specific to a family living room.''',
    
    "bedroom": '''Primary bedroom of a couple, 30x15 feet room with queen bed, two nightstands, and a dresser. Morning and evening routine focus. Generate a 15-minute decluttering plan identifying: (1) which nightstand items are essential vs noise, (2) which dresser top items can be moved to a drawer, (3) clothing items to donate from the past month, (4) one quick win for floor clearance. Keep it specific to a couple's shared space.''',
}


def get_prompt(room_name):
    """Get the decluttering prompt for a room."""
    room_lower = room_name.lower().strip()
    if room_lower in ROOM_PROMPTS:
        return ROOM_PROMPTS[room_lower]
    
    # Generic fallback
    return f"""My {room_name} needs decltering. Generate a 15-minute decluttering plan identifying: (1) top 5 items to decide keep/toss/donate, (2) one organizational improvement for this room, (3) quick 5-minute win. Make it specific to this room's layout and usage."""


def query_llama(prompt):
    """Query local Llama via Ollama."""
    try:
        result = subprocess.run(
            ["ollama", "run", "llama2"],
            input=prompt,
            capture_output=True,
            text=True,
            timeout=60,
        )
        if result.returncode != 0:
            return None
        return result.stdout.strip()
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 declutter.py <room_name>", file=sys.stderr)
        print("Example: python3 declutter.py kitchen", file=sys.stderr)
        sys.exit(1)
    
    room_name = " ".join(sys.argv[1:])
    prompt = get_prompt(room_name)
    
    print(f"Generating decluttering prompt for: {room_name}")
    print("-" * 60)
    
    output = query_llama(prompt)
    
    if not output:
        print("Could not query Ollama. Is Ollama installed and running?")
        print("Falling back to generic prompt:")
        print(prompt)
        sys.exit(1)
    
    print(output)


if __name__ == "__main__":
    main()
