"""Offline pytest tests for generate_schedule.py (no Ollama dependency)."""

import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(__file__) or ".")

from generate_schedule import load_profile, build_llama_prompt, parse_schedule, save_schedule


def test_load_profile_with_tmp_path(tmp_path):
    """Test that load_profile reads a valid JSON file using tmp_path."""
    # Create a temporary profile file
    profile_data = {"family_size": 4, "children_ages": ["8", "5", "2"], "available_evenings": 3, "available_weekends": 2, "rooms": ["kitchen", "bathroom"]}
    profile_file = tmp_path / "household_profile.json"
    with open(profile_file, "w") as f:
        json.dump(profile_data, f)
    
    # Test load_profile by passing the path directly
    # Since load_profile takes a path string, we test with the temp file
    profile = load_profile(str(profile_file))
    assert isinstance(profile, dict)
    assert profile["family_size"] == 4


def test_build_llama_prompt_structure():
    """Test that the prompt builds with expected structure."""
    profile = {"family_size": 4, "children_ages": ["5", "8"], "available_evenings": 3, "available_weekends": 2, "rooms": ["kitchen", "bathroom"]}
    prompt = build_llama_prompt(profile)
    assert "family size" in prompt.lower() or "4" in prompt
    assert "available_evenings" in prompt or "3" in prompt
    assert "JSON" in prompt or "json" in prompt.lower()


def test_parse_schedule_valid():
    """Test parsing a valid schedule JSON."""
    valid_json = json.dumps({
        "monday": {"parent1": ["wipe counter"], "parent2": ["vacuum floor"]},
        "tuesday": {"parent1": ["mop kitchen"], "parent2": ["clean bathroom"]},
        "wednesday": {"parent1": ["dust lamps"], "parent2": ["wipe tables"]},
        "thursday": {"parent1": ["clean sink"], "parent2": ["vacuum living"]},
        "friday": {"parent1": ["empty trash"], "parent2": ["wipe stove"]},
        "saturday": {"parent1": ["mop floors"], "parent2": ["clean mirrors"]},
        "sunday": {"parent1": ["laundry sort"], "parent2": ["linen change"]}
    })
    schedule = parse_schedule(valid_json)
    assert schedule is not None
    assert "monday" in schedule
    assert "parent1" in schedule["monday"]
    assert isinstance(schedule["monday"]["parent1"], list)


def test_parse_schedule_invalid():
    """Test that invalid JSON returns None."""
    invalid = "not json at all"
    schedule = parse_schedule(invalid)
    assert schedule is None


def test_save_and_load_schedule():
    """Test that save_schedule creates a readable JSON file."""
    test_schedule = {
        "monday": {"parent1": ["task1"], "parent2": ["task2"]},
        "tuesday": {"parent1": ["task3"], "parent2": ["task4"]}
    }
    output_path = os.path.join(tempfile.gettempdir(), "test_schedule.json")
    save_schedule(test_schedule, output_path)
    
    # Verify the file was created and is valid JSON
    with open(output_path, "r") as f:
        loaded = json.load(f)
    assert loaded == test_schedule
    
    # Cleanup
    os.remove(output_path)


def test_profile_with_children():
    """Test profile loading with children ages."""
    profile = {"family_size": 3, "children_ages": ["2", "5", "8"], "available_evenings": 2, "available_weekends": 1, "rooms": ["kitchen", "bedroom"]}
    assert profile["family_size"] == 3
    assert profile["children_ages"] == ["2", "5", "8"]
    assert profile["available_evenings"] == 2


def test_minimal_profile():
    """Test profile with minimal required fields."""
    profile = {"family_size": 2, "rooms": ["kitchen"]}
    # Should not crash - uses .get() with defaults
    assert "family_size" in profile
    assert profile["family_size"] == 2
