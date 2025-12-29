# import sys library for specific parameters
# import os for file tracking
import sys
import os
import shutil

# attribute mapping, saves current conventions and adds new more user-friendly terms
ATTR_MAP = {
    "name": "name",
    "base": "base",
    "color": "color",
    "speed": "speed",
    "hp": "hit_points",
    "hit points": "hit_points",
    "hit-points": "hit_points",
    "hearing": "hearing",
    "ac": "armor_class",
    "armor class": "armor_class",
    "armor-class": "armor_class",
    "sleepiness": "sleepiness",
    "depth": "depth",
    "rarity": "rarity",
    "experience": "experience",
    "exp": "experience",
    "desc": "desc",
    "blows": "blows",
    "flags": "flags",
    "flags off": "flags_off",
    "flags-off": "flags_off"
}

# Monster Class
# Represents a single monster object with all of its attributes
# Sets up methods to display and edit attributes
class Monster:
    def __init__(self):
        self.name = ""
        self.base = ""
        self.color = ""
        self.speed = 0
        self.hit_points = 0
        self.hearing = 0
        self.armor_class = 0
        self.sleepiness = 0
        self.depth = 0
        self.rarity = 0
        self.experience = 0
        self.blows = []
        self.flags = []
        self.flags_off = []
        self.desc = ""
        self.static_attrs = []
        self.modified = False  # tracks if a monster was modified

    # Function to print the attributes to be readable format
    def display(self):
        print("\n--- Monster Info ---")
        print(f"Name: {self.name}")
        print(f"Base: {self.base}, Color: {self.color}")
        print(f"Speed: {self.speed}, HP: {self.hit_points}, Hearing: {self.hearing}, AC: {self.armor_class}")
        print(f"Sleepiness: {self.sleepiness}, Depth: {self.depth}, Rarity: {self.rarity}, Exp: {self.experience}")
        print(f"Blows: {self.blows}")
        print(f"Flags: {self.flags}, Flags Off: {self.flags_off}")
        print(f"Description: {self.desc}")
        print("-------------------\n")

    # Function to ask user to enter a specific monster attribute to edit
    # Also validates integer input types and strings
    def edit_attribute(self, attr_name):
        current_value = getattr(self, attr_name)

        # Special handling for blows
        if attr_name == "blows":
            print(f"\nCurrent blows ({len(self.blows)}/4): {self.blows}")
            choice = input("Would you like to add or remove a blow? (a/r): ").lower().strip()

            if choice == "a":
                if len(self.blows) >= 4:
                    print("Maximum of 4 blows reached. Please remove one before adding another.")
                    return
                new_value = input("Enter new blow (format METHOD:EFFECT:DAMAGE): ")
                valid_methods = {
                    "HIT", "TOUCH", "PUNCH", "KICK", "CLAW", "BITE", "STING",
                    "BUTT", "CRUSH", "ENGULF", "CRAWL", "DROOL", "SPIT",
                    "GAZE", "WAIL", "SPORE", "BEG", "INSULT", "MOAN"
                }
                method = new_value.split(":", 1)[0].upper().strip()
                if method not in valid_methods:
                    print("Invalid input! Valid blow methods are:")
                    print(", ".join(sorted(valid_methods)))
                    return
                self.blows.append(tuple(new_value.split(":")))
                self.modified = True
                print("Blow added successfully.")

            elif choice == "r":
                if not self.blows:
                    print("No blows to remove.")
                    return
                for i, b in enumerate(self.blows):
                    print(f"{i + 1}: {b}")
                idx = input("Enter blow number to remove: ")
                try:
                    idx = int(idx) - 1
                    removed = self.blows.pop(idx)
                    self.modified = True
                    print(f"Removed blow: {removed}")
                except (ValueError, IndexError):
                    print("Invalid selection.")
            return

        # Normal attributes
        while True:
            new_value = input(f"{attr_name} [{current_value}]: ")
            if not new_value:  # empty input keeps original value
                return

            if attr_name in ["speed", "hit_points", "hearing", "armor_class",
                            "sleepiness", "depth", "rarity", "experience"]:
                try:
                    new_value_int = int(new_value)
                    if new_value_int <= 0:
                        print(f"Invalid input! {attr_name} must be greater than 0.")
                        continue
                    setattr(self, attr_name, new_value_int)
                    self.modified = True
                    return
                except ValueError:
                    print(f"Invalid input! {attr_name} must be an integer (example: 100)")

            else:
                # handle flag logic
                if attr_name == "flags":
                    print(f"Current flags: {self.flags}")
                    action = input("Would you like to (a)dd or (r)emove a flag? ").lower().strip()

                    if action == "a":
                        new_flag = input("Enter flag to add: ").strip().upper()
                        if new_flag in self.flags_off:
                            self.flags_off.remove(new_flag)
                            print(f"Removed {new_flag} from flags_off since it overrides flags.")
                        if new_flag not in self.flags:
                            self.flags.append(new_flag)
                            print(f"Added {new_flag} to flags.")
                        else:
                            print(f"{new_flag} already exists in flags.")
                        self.modified = True

                    elif action == "r":
                        flag_to_remove = input("Enter flag to remove: ").strip().upper()
                        if flag_to_remove in self.flags:
                            self.flags.remove(flag_to_remove)
                            print(f"Removed {flag_to_remove} from flags.")
                            self.modified = True
                        else:
                            print(f"{flag_to_remove} not found in flags.")

                elif attr_name == "flags_off":
                    print(f"Current flags_off: {self.flags_off}")
                    action = input("Would you like to (a)dd or (r)emove a flag_off? ").lower().strip()

                    if action == "a":
                        new_flag_off = input("Enter flag to turn off: ").strip().upper()
                        if new_flag_off in self.flags:
                            self.flags.remove(new_flag_off)
                            print(f"Removed {new_flag_off} from flags since flags_off has higher precedence.")
                        if new_flag_off not in self.flags_off:
                            self.flags_off.append(new_flag_off)
                            print(f"Added {new_flag_off} to flags_off.")
                        else:
                            print(f"{new_flag_off} already exists in flags_off.")
                        self.modified = True

                    elif action == "r":
                        flag_to_remove = input("Enter flag_off to remove: ").strip().upper()
                        if flag_to_remove in self.flags_off:
                            self.flags_off.remove(flag_to_remove)
                            print(f"Removed {flag_to_remove} from flags_off.")
                            self.modified = True
                        else:
                            print(f"{flag_to_remove} not found in flags_off.")

                else:
                    setattr(self, attr_name, new_value)
                    self.modified = True
                return

# loading monster data from monster.txt
# lines without a colon are ignored (ignores comments and invalid code lines)
def load_monsters(file_path):
    monsters = []
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            current = None
            for line in f:
                orig = line
                line = line.strip()
                if not line or ":" not in line:
                    continue  # skip empty or invalid lines

                key, value = line.split(":", 1)
                key = key.lower()
                value = value.strip()

                # start a new monster only when we see 'name:'
                if key == "name":
                    if current and current.name:
                        monsters.append(current)  # append previous monster if valid
                    
                    # Skip player
                    if value.lower() == "<player>":
                        current = None
                        continue  # don't start a new Monster for this entry
                    
                    current = Monster()
                    current.name = value
                    continue  # go to next line

                if not current:
                    continue  # ignore lines before the first 'name:'

                # assign other attributes
                if key == "base":
                    current.base = value
                elif key == "color":
                    current.color = value
                elif key == "speed":
                    current.speed = int(value)
                elif key == "hit-points":
                    current.hit_points = int(value)
                elif key == "hearing":
                    current.hearing = int(value)
                elif key == "armor-class":
                    current.armor_class = int(value)
                elif key == "sleepiness":
                    current.sleepiness = int(value)
                elif key == "depth":
                    current.depth = int(value)
                elif key == "rarity":
                    current.rarity = int(value)
                elif key == "experience":
                    current.experience = int(value)
                elif key == "blow":
                    current.blows.append(tuple(value.split(":")))
                elif key == "flags":
                    current.flags.append(value)
                elif key == "flags-off":
                    current.flags_off.append(value)
                elif key == "desc":
                    current.desc = value
                else:
                    current.static_attrs.append(orig)

            # append last monster if it has a name
            if current and current.name:
                monsters.append(current)

    except FileNotFoundError:
        print(f"File not found: {file_path}")
        sys.exit(1)

    return monsters


# Monster search function (case-insensitive)
# Will return the monster being searched for if there is a match or "None" if invalid
def search_monster(monsters, term):
    results = [m for m in monsters if term.lower() in m.name.lower()]
    if not results:
        print("No monsters found!")
        return None
    for i, m in enumerate(results):
        print(f"{i + 1}: {m.name}")
    choice = input("Select monster by number: ")
    try:
        index = int(choice) - 1
        return results[index]
    except (ValueError, IndexError):
        print("Invalid selection!")
        return None


# Choosing monster attribute to edit
# Loop for editing monster attributes
# User types 'done' when finished editing attributes
def edit_monster_cli(monster):
    while True:
        monster.display()
        attr_input = input("Enter attribute to edit (or 'done' to finish): ").lower().strip()
        if attr_input == "done":
            break

        attr = ATTR_MAP.get(attr_input)
        if not attr:
            print("Invalid attribute name! Try 'HP', 'speed', 'desc', 'blows', or 'flags'.")
            continue

        if hasattr(monster, attr):
            monster.edit_attribute(attr)
        else:
            print("Invalid attribute name! Please check spelling and try again.")


# main function (MFE loop)
# Functions: loads monsters from monster.txt
# allows users to search, list, edit, and save monsters
# saves to new file "monster_new.txt" instead of overwriting original monster.txt file
def main():
    if len(sys.argv) < 2:
        print("Usage: python mfe.py /path/to/gamedata")
        return

    gamedata_path = sys.argv[1]
    base_file = os.path.join(gamedata_path, "monster.txt")
    orig_file = os.path.join(gamedata_path, "monster_orig.txt")

    if os.path.exists(base_file):
        print(f"Loading monsters from {base_file}...")
        monsters = load_monsters(base_file)
        if not os.path.exists(orig_file):
            print(f"No backup file found. Copying contents from {base_file} into {orig_file}...")
            shutil.copyfile(base_file, orig_file)
    elif not os.path.exists(base_file) and os.path.exists(orig_file):
        print(f"{base_file} not found. Copying contents from {orig_file} into {base_file}...")
        shutil.copyfile(orig_file, base_file)
        monsters = load_monsters(base_file)
    else:
        print("Error: No monster files found in the specified path.")
        return

    print(f"Loaded {len(monsters)} monsters successfully.")
    if len(monsters) == 0:
        print("Error: No monsters found.")
        return
    print("Welcome to the Monster File Editor (MFE)!")

    while True:
        action = input("Enter 's' to search, 'l' to list, or 'x' to save and exit: ").lower()

        if action == "s":
            term = input("Enter search term: ")
            monster = search_monster(monsters, term)
            if monster:
                edit_monster_cli(monster)

        elif action == "l":
            for i, m in enumerate(monsters):
                print(f"{i + 1}: {m.name}")
            choice = input("Select monster number to edit (or press Enter to cancel): ")
            if choice:
                try:
                    index = int(choice) - 1
                    edit_monster_cli(monsters[index])
                except (ValueError, IndexError):
                    print("Invalid selection!")

        elif action == "x":
            with open(base_file, "w", encoding="utf-8") as f:
                # Manually write in player image to avoid errors
                f.write("name:<player>\nbase:player\ncolor:w\n\n")
                for m in monsters:
                    f.write(f"name:{m.name}\nbase:{m.base}\ncolor:{m.color}\n")
                    f.write(f"speed:{m.speed}\nhit-points:{m.hit_points}\nhearing:{m.hearing}\n")
                    f.write(f"armor-class:{m.armor_class}\nsleepiness:{m.sleepiness}\ndepth:{m.depth}\n")
                    f.write(f"rarity:{m.rarity}\nexperience:{m.experience}\n")
                    for blow in m.blows:
                        f.write(f"blow:{':'.join(blow)}\n")
                    for flag in m.flags:
                        f.write(f"flags:{flag}\n")
                    for flag_off in m.flags_off:
                        f.write(f"flags-off:{flag_off}\n")
                    for attr in m.static_attrs:
                        f.write(attr)
                    f.write(f"desc:{m.desc}\n\n")

            modified_count = sum(1 for m in monsters if m.modified)
            if modified_count > 0:
                print(f"Saved {modified_count} modified monster(s) to {base_file}")
            else:
                print(f"No changes detected, {base_file} was not updated.")

            print("Exiting the Monster File Editor. Goodbye!")
            break

        else:
            print("Invalid choice! Enter 's', 'l', or 'x'.")


if __name__ == "__main__":
    main()