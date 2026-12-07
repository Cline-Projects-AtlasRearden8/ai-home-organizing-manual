# Cleaning Schedules: Local AI-Powered Home Maintenance

*Your complete guide to maintaining a clean home using local Ollama AI - no subscriptions, no cloud, no privacy concerns.*

## Why Local AI for Cleaning Schedules?

Traditional cleaning apps force you into three impossible choices:

1. **Pay monthly** - $5-15/month for apps that track your home data on someone else's servers
2. **Expose your privacy** - Let cloud services store floor plans, your family routines, and home habits
3. **Use paper** - Charts that get ignored, lost, or never updated

This guide shows you how to build a fully offline cleaning schedule system using local Llama models via Ollama. Once Ollama is installed, everything runs on your hardware - laptop, desktop, or even a Raspberry Pi. No internet required after initial setup. No API keys. No recurring costs.

## Getting Started with Ollama

If you don't already have Ollama installed:

```bash
# On macOS or Linux
curl -fsSL https://ollama.com/install.sh | sh

# Pull a model suitable for task planning
ollama pull llama2

# Verify it works
ollama run llama2 "List 5 common bathroom cleaning tasks"
```

## How This System Works

The system uses local AI to:

1. **Generate personalized schedules** based on your actual home size, family composition, and available time
2. **Adapt when life changes** - new baby, work schedule shift, seasonal deep cleaning
3. **Provide room-specific prompts** that are actually useful (not generic "clean the house")
4. **Track completion** locally in simple JSON files you can read anywhere

All processing happens on your device. The AI never sees your data leave your machine.

## Step 1: Assess Your Household

Create a simple household profile JSON file. This is the only input the system needs:

```json
{
  "family_size": 4,
  "children_ages": ["8", "5", "2"],
  "working_hours": {
    "parent1": "9-5",
    "parent2": "8-4"
  },
  "available_evenings": 3,
  "available_weekends": 2,
  "rooms": ["kitchen", "bathroom", "bedroom", "living_room", "hallway"]
}
```

Save this as `household_profile.json` in your project folder.

## Step 2: Generate Your First Schedule

Run the Python generator that uses local Llama:

```bash
python3 generate_schedule.py household_profile.json
```

What happens behind the scenes:

1. The script reads your household profile
2. It constructs a prompt for Llama2 with your specific constraints
3. Llama runs locally on your machine and outputs a personalized weekly schedule
4. The schedule is saved as `weekly_schedule.json` - readable, editable, portable

### Example Output

```json
{
  "monday": {
    "parent1": ["kitchen_counter", "table_wipe"],
    "parent2": ["bathroom_sink", "mirror"]
  },
  "wednesday": {
    "parent1": ["living_room_vacuum", "lamp_dust"],
    "parent2": ["kid1_room_tidy", "kid2_room_tidy"]
  },
  "saturday": {
    "parent1": ["floor_mop_kitchen", "appliance_wipe"],
    "parent2": ["laundry_sort", "linen_change"]
  }
}
```

The schedule considers:
- Which parent is available which evenings
- Children's ages and ability to help
- Realistic time blocks (15-30 min tasks)
- Rotation so no one area gets neglected

## Step 3: Customize and Iterate

The generated schedule is a starting point, not a prison. Edit `weekly_schedule.json` directly:

- Move tasks between days if evenings are too busy
- Add seasonal deep cleaning tasks in December or spring
- Adjust task duration based on what actually takes time
- Involve children with age-appropriate tasks

## Step 4: Automated Reminders Without Cloud

Create a simple cron job or task scheduler entry that reads your current day's tasks:

```bash
# Example: Linux crontab entry for daily check
0 7 * * * cd /path/to/ai-home-organizing-manual && python3 check_today.py >> cleaning_log.txt 2>&1
```

`check_today.py` simply reads the current day from your schedule and outputs today's tasks to a text file you can check on your phone or fridge display.

## Advanced: AI-Powered Task Breakdown

For larger tasks, use Llama to break them into manageable chunks:

```bash
ollama run llama2 "Break down 'deep clean kitchen' into 15-minute tasks with required supplies"
```

Example output:

```
1. Clear countertops (5 min) - Clear everything off counters
2. Wipe countertops (5 min) - Use all-purpose cleaner
3. Clean stovetop (5 min) - Remove grates, wipe with degreaser
4. Wash microwave interior (5 min) - Heat water bowl, wipe
5. Clean sink (5 min) - Scrub with baking soda
6. Mop floor (10 min) - Use Kitchen floor cleaner
```

Run this anytime you're facing a large task, and Llama gives you a personalized breakdown based on your specific kitchen layout and supplies.

## Seasonal Rotation System

Every 3 months, use Llama to suggest a seasonal rotation:

```
ollama run llama2 "Suggest 3 seasonal deep-cleaning tasks for winter based on a 2-story family home with 2 parents and 3 children ages 2, 5, 8"
```

This keeps the system fresh without requiring you to think from scratch each season.

## Troubleshooting Common Issues

### "The schedule feels too rigid"

Edit the household_profile.json available_evenings field. Even changing from 3 to 2 evenings makes a significant difference in daily load.

### "Tasks keep getting postponed"

The system works best when you review Sunday evening and move tasks around rather than skipping them entirely. The JSON format makes this trivial - just drag and drop in your editor.

### "I want more frequent small tasks instead of weekly deep cleaning"

Adjust the schedule generator prompt to output daily 10-minute tasks instead of weekly 30-minute ones. The prompt template is in `generate_schedule.py` - customize the "task_count_per_day" parameter.

### "Ollama is too slow on my old laptop"

Use a smaller model: `ollama pull mistral` or `ollama pull phi`. These are faster for task-planning prompts while still giving good results.

## Privacy and Data Security

**Everything stays on your device.**:

- `household_profile.json` lives on your laptop/desktop
- `weekly_schedule.json` is your file, your data
- No information leaves your machine
- No accounts to create
- No terms of service to agree to
- Safe for families concerned about data profiling

Your cleaning habits, family size, and home layout are yours alone.

## Extending the System

The Python scripts in this repository are deliberately simple so you can modify them:

- Add a "task difficulty" rating system
- Integrate with your existing calendar app (export .ics format)
- Create a visual dashboard with Mermaid.js diagrams
- Add supply tracking - "running low on dish soap" prompts

The only requirement is Ollama running locally. Beyond that, you're limited only by your creativity.

## Conclusion

You now have a cleaning schedule system that:

- ✅ Costs nothing after initial Ollama installation
- ✅ Works entirely offline
- ✅ Protects your family's privacy
- ✅ Adapts to your actual life, not the other way around
- ✅ Uses AI to take the "what should I clean today?" decision fatigue off your plate
- ✅ Runs on hardware you already own

The 20 minutes it takes to set this up saves you hours of decision-making, forgotten tasks, and money on subscription apps over the course of a year.

---

*Part of the AI Home Organizing Manual by Asclepiad Dynamics, LLC. Copyright (c) 2026 Asdale Dynamics, LLC.*
