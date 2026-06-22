"""
Space Adventure - Version 3.0
Final version. Adds: random events, hidden ending, external save log.
"""

import random # used to pick random events and random outcomes
import os # used to check if a previous log file exists

# ── Constants ────────────────────────────────────────────────────────────────
VALID_CHOICES = ("A", "B")
VALID_YN = ("Y", "N")
LOG_FILE = "run_log.txt"   # name of the external file runs are appended to
# Random event pool  one per run if triggered
RANDOM_EVENTS = [
    "A tremor shakes the ground. Dust falls from the cliffs above.",
    "Something large moves through the brush nearby, then goes quiet.",
    "Your comms crackle. Static. Then a voice — then nothing.",
    "The sky shifts color for a moment. You have no explanation.",
    "You find old boot prints in the dirt. Human. Not yours.",
]


danger_level = 0
inventory = []
choice_history = []
ending_log = []
run_count = 0
hidden_unlocked = False # tracks if hidden ending conditions were met
event_fired = False # ensures only one random event per run


# ── input helpers ─────────────────────────────────────────────────────────────
def get_choice(label, prompt="Enter A or B: "):
    """Prompt for A/B input, record the labeled choice, and return it."""
    while True: # keep asking until valid
        choice = input(prompt).strip().upper() # clean and normalize input
        if choice in VALID_CHOICES:
            choice_history.append(f"{label}: {choice}") # store scene + answer pair
            return choice
        print("Invalid input. Enter A or B.")


# ── show helpers ───────────────────────────────────────────────────────────
def show_instructions():
    """Print game instructions at the start of a session."""
    print("\nInstructions: Type A or B at each decision point.")
    print("Collect items to unlock paths. Watch your danger level.")
    print("There are 7 endings — one is hidden.")


def show_inventory():
    """Print the current inventory inline."""
    if inventory: # only join/print if non-empty
        print(f"[Inventory: {', '.join(inventory)}]")
    else:
        print("[Inventory: empty]")


def maybe_fire_event():
    """Randomly trigger one flavour event per run (30% chance per scene check)."""
    global event_fired
    if not event_fired and random.random() < 0.30: # only fires once, 30% chance each call
        event = random.choice(RANDOM_EVENTS) # pick one event text at random
        print(f"\n  >> {event}")
        event_fired = True # prevent firing again this run


def show_run_summary(ending_name):
    """Print a summary of the current run after it ends."""
    print("\n--- RUN SUMMARY ---")
    print(f"Ending:        {ending_name}")
    print(f"Danger level:  {danger_level}")
    print(f"Items found:   {len(inventory)}")
    print(f"Choices made:  {len(choice_history)}")
    if choice_history: # skip the path block if empty
        print("Path:")
        for c in choice_history: # print each labelled choice in order
            print(f"  {c}")


def show_session_stats():
    """Print overall stats for the session when the player quits."""
    print("\n--- SESSION STATS ---")
    print(f"Total runs: {run_count}")
    if ending_log:
        print("Endings reached this session:")
        for e in ending_log:
            print(f"  {e}")
        print(f"Unique endings: {len(set(ending_log))} / 7") # set() drops duplicates


# ── ext file ─────────────────────────────────────────────────────
def log_run_to_file(ending_name):
    """Append a one-line record of this run to run_log.txt."""
    items = ", ".join(inventory) if inventory else "none" # avoid empty join
    path_str = " > ".join(choice_history) if choice_history else "none"
    line = (
        f"Run {run_count} | Ending: {ending_name} | "
        f"Danger: {danger_level} | Items: {items} | Path: {path_str}\n"
    )
    try:
        with open(LOG_FILE, "a") as f: # "a" appends instead of overwriting the file
            f.write(line)
    except OSError:
        pass # silently skip if file can't be written


def record_ending(name):
    """Log the ending, print summary, and write to file."""
    ending_log.append(name) # session-wide history
    log_run_to_file(name) # persist to disk
    show_run_summary(name) # show the player this run's recap


# ── all endings option ─────────────────────────────────────────
def ending_escape():
    """Best ending — ship repaired with both components."""
    record_ending("ESCAPED")
    print("\n--- ENDING: ESCAPED ---")
    print("Both components in hand, the ship fired up on the first try.")
    print("You cleared the atmosphere before the patrol even knew you were gone.")


def ending_stranded():
    """Partial fail — ship won't start without all parts."""
    record_ending("STRANDED")
    print("\n--- ENDING: STRANDED ---")
    print("You got the engine running but it wouldn't hold thrust.")
    print("Beacon on repeat. Nothing to do but wait and hope.")


def ending_captured():
    """Fail — caught by patrol drones."""
    record_ending("CAPTURED")
    print("\n--- ENDING: CAPTURED ---")
    print("A drone locked your heat signature. You didn't even hear it coming.")
    print("Six months underground. Plenty of time to think about what you'd do differently.")


def ending_hero():
    """Sacrifice ending — blow the tower."""
    record_ending("HERO")
    print("\n--- ENDING: HERO ---")
    print("The tower went up like a torch. The shockwave knocked you flat.")
    print("Rescue teams found the blast site three days later. You were still there.")


def ending_lost():
    """Fail — swallowed by the forest."""
    record_ending("LOST")
    print("\n--- ENDING: LOST ---")
    print("The forest took you. Quietly, completely.")
    print("They found your pack two years later. The beacon had long since died.")


def ending_negotiate():
    """Diplomatic ending — translator required."""
    record_ending("FIRST CONTACT")
    print("\n--- ENDING: FIRST CONTACT ---")
    print("The translator crackled. The patrol leader stopped and listened.")
    print("Turns out they just wanted you gone. They gave you a lift to the nearest relay.")


def ending_hidden():
    """
    Hidden ending — requires all 4 items AND danger_level == 0.
    Only reachable by playing cautiously and exploring everything.
    """
    record_ending("ASCENSION [HIDDEN]")
    print("\n--- ENDING: ASCENSION ---")
    print("You had everything: the schematic, the tool, the translator, the rations.")
    print("And you'd moved through this world without leaving a mark.")
    print("At the tower, the alien interface lit up when you touched it.")
    print("It wasn't a weapon or a beacon. It was a door.")
    print("You walked through. Where it led — nobody knows.")


# ── all different scenes ───────────────────────────────────────────
def scene_signal_tower():
    """Final scene. Outcome depends on inventory and danger_level."""
    global danger_level, hidden_unlocked
    print("\nThe signal tower. Massive. Humming on a frequency you can feel in your teeth.")
    show_inventory()
    maybe_fire_event() # chance of a flavour event here too
    # hidden endng check: all 4 items, danger_level 0, translator in hand all needed for secret ending
    all_items = {"power cell schematic", "bypass tool", "translator device", "ration bars"}
    if all_items.issubset(set(inventory)) and danger_level == 0:  # every item present, zero risk
        hidden_unlocked = True # flag the achievement for stats
        print("\nSomething about the tower responds to you. A panel slides open.")
        print("A) Step through the opening")
        print("B) Use the tower to boost your distress signal instead")
        choice = get_choice("Signal Tower [hidden path]")
        if choice == "A":
            ending_hidden()
            return # skip the normal tower logic below

    print("A) Sabotage the tower")
    print("B) Use it to send a distress signal")
    choice = get_choice("Signal Tower")
    if choice == "A":
        danger_level += 1 # sabotage always counts as risky
        ending_hero()
    else:
        if "power cell schematic" in inventory and "bypass tool" in inventory:
            ending_escape() # both parts present -> escape
        else:
            ending_stranded() # missing a part -> stranded


def scene_ruins():
    """Player can search carefully (both items) or quickly (schematic only)."""
    print("\nRuins. Cracked walls, alien script, half-buried hardware.")
    show_inventory()
    maybe_fire_event()
    print("A) Search carefully")
    print("B) Grab what's visible and move")
    choice = get_choice("Ruins")
    if choice == "A":
        print("\nYou find a power cell schematic and a bypass tool. Both intact.")
        inventory.append("power cell schematic") # careful search finds both items
        inventory.append("bypass tool")
    else:
        print("\nYou snag the schematic. The bypass tool is buried too deep.")
        inventory.append("power cell schematic") # quick grab finds only one item
    scene_signal_tower()


def scene_patrol():
    """Patrol drones. Translator unlocks negotiation path."""
    global danger_level
    print("\nPatrol drones sweeping the valley. Slow grid pattern.")
    show_inventory()
    maybe_fire_event()
    if "translator device" in inventory: # translator changes the options shown
        print("A) Attempt communication with the translator")
        print("B) Sneak past them")
        choice = get_choice("Patrol (translator)")
        if choice == "A":
            ending_negotiate()
            return # skip the sneak logic below
    else:
        print("A) Slip through the grass")
        print("B) Take the canyon detour")
        choice = get_choice("Patrol")

    if choice == "A":
        # Random chance the sneak attempt raises danger
        if random.random() < 0.5: # 50/50 
            danger_level += 1
            print("\nA drone swings close. You freeze. It passes. That was too close.")
        else:
            print("\nClean pass. The drones never spotted you.")
    else:
        print("\nLonger route. Safer.") # canyon route, no danger roll at all
    scene_ruins()


def scene_bunker():
    """Optional detour. Grants translator + rations if explored."""
    print("\nA bunker. Human-made. Whoever built it left fast.")
    show_inventory()
    maybe_fire_event()
    print("A) Search inside")
    print("B) No time — keep moving")
    choice = get_choice("Bunker")
    if choice == "A":
        print("\nTranslator device and ration bars. Someone prepped for this.")
        inventory.append("translator device") # required, along with rations, for hidden ending
        inventory.append("ration bars")
    scene_patrol()


def scene_crash_site():
    """Player can attempt repairs now or explore for parts first."""
    print("\nYour ship. Wrecked but not hopeless.")
    show_inventory()
    maybe_fire_event()
    print("A) Attempt repairs now")
    print("B) Search the surrounding area first")
    choice = get_choice("Crash Site")
    if choice == "A":
        if "power cell schematic" in inventory and "bypass tool" in inventory:
            ending_escape()
        else:
            ending_stranded()
    else:
        scene_bunker() # explore further before repairing


def scene_forest():
    """Forest starting path. Following sounds leads to a dead end."""
    global danger_level
    print("\nThe forest is dense and strange. Bioluminescent plants line the floor.")
    show_inventory()
    maybe_fire_event()
    print("A) Follow the sounds")
    print("B) Head toward the light in the distance")
    choice = get_choice("Forest")
    if choice == "A":
        danger_level += 1
        ending_lost() # immediate fail ending
    else:
        print("\nThe light opens into a clearing with a sightline back to the crash.")
        scene_crash_site()


def scene_mountains():
    """Mountain starting path. Leads to patrol or crash site."""
    print("\nThe ridge. From here you can see the whole basin.")
    show_inventory()
    maybe_fire_event()
    print("A) Descend toward the signal in the valley")
    print("B) Follow the ridge toward smoke on the horizon")
    choice = get_choice("Mountains")
    if choice == "A":
        scene_patrol()
    else:
        print("\nThe smoke is your crash site. You recognize the landing strut.")
        scene_crash_site()


def choice_1():
    """Opening scene — sets the starting path."""
    print("\nYou pull yourself out of the wreckage.")
    print("The planet is quiet. That might not be a good thing.")
    print("A) Head toward the mountains")
    print("B) Head into the forest")
    choice = get_choice("Start")
    if choice == "A":
        scene_mountains()
    else:
        scene_forest()


# ── replay feature ────────────────────────────────────────────────────────────────
def play_again():
    """Ask the player if they want to replay. Returns True for Y."""
    while True:
        choice = input("\nPlay again? (Y/N): ").strip().upper()
        if choice in VALID_YN:
            return choice == "Y"
        print("Invalid input. Enter Y or N.")


# ── main game lop ─────────────────────────────────────────────
def main():
    """Main game loop. Resets state each run and handles replay."""
    global danger_level, inventory, choice_history, run_count, event_fired, hidden_unlocked
    print("\nSpace Adventure v3.0")
    show_instructions()
    # Print existing log file info if present
    if os.path.exists(LOG_FILE): # check disk for a log from a previous session
        print(f"(Previous run log found: {LOG_FILE})")
    while True: # outer loop supports replaying
        # Reset per-run state
        danger_level = 0
        inventory = []
        choice_history = []
        event_fired = False # allow a new random event this run
        hidden_unlocked = False
        run_count += 1 # tally this run for session stats
        choice_1() # play through the story

        if not play_again():
            show_session_stats() # final stats before quitting
            print(f"\nRun history saved to {LOG_FILE}")
            print("Thanks for playing.")
            break


main()   # start the game as soon as the script is run