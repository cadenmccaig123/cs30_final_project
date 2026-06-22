Alpha Testing Checklist
Input Validation
A/B accepted at every prompt; lowercase and padded spaces normalized
Invalid input (C, 1, empty) prints error and re-prompts
Y/N play-again prompt works the same way
Opening choice correctly routes to Mountains or Forest
Mountains A Patrol, Mountains B  Crash Site
Forest A  Lost (immediate), Forest B  Crash Site
Crash Site A with no items Stranded; with both parts  Escaped
Crash Site B  Bunker  Patrol  Ruins  Signal Tower
Bunker A adds translator + rations; B skips them
Patrol with translator unlocks First Contact via A
Patrol sneak (no translator) has 50% chance of raising danger; canyon is always safe
Ruins A adds both items; B adds schematic only
Signal Tower A  Hero; B with both parts  Escaped; B missing parts  Stranded

All 7 Endings
Escaped, Stranded, Captured, Hero, Lost, First Contact, Ascension (hidden) all reachable and record correctly

Results Summary
The program is functional. All scenes route correctly and all endings record properly.
Fixed between v3.0 and v3.1:
random events changed from a 30% roll to one pre-assigned event per run
add_item() added to prevent duplicate inventory entries
File write errors now print a warning instead of failing silently
Inventory display now includes item count
Session stats now call out the hidden ending specifically
Event amount expanded from 5 to 7 entries