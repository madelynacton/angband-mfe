# MFE-Team09
## Overview
The Monster File Editor (MFE) is a command-line tool for viewing, editing, and saving monster data stored in the "monster.txt" file for the game Angband.  
It allows users to search for monsters, modify their attributes, and save the updated data. When first run, the program creates a backup file called "monster_orig.txt" which serves as a copy of the original monster data.

---

## Requirements
- Python 3.8 or higher  
- Standard Python libraries (`os`, `sys`, etc.)  
- No additional packages are required  

---
## Steps to Run the Program

1. Make sure you have Python installed on your system.  
   You can check your version using:
   ```bash
   python --version
2. Download or clone the project files and navigate into the project folder.
   cd mfe
3. Run the program by providing the path to your Angband gamedata directory.
   python mfe.py /path/to/gamedata


Example Usage :
$ python mfe.py ~/Angband-4.2.5/lib/gamedata
- Loading monsters from ./monster.txt...
- Loaded 623 monsters successfully.
- Welcome to the Monster File Editor (MFE)!
- Enter 's' to search, 'l' to list, or 'x' to save and exit: s
- Enter search term: cat
- 1: scrawny cat
- 2: wild cat
- 3: catoblepas
- 4: Scatha the Worm
- 5: Tevildo, Prince of Cats
- Select monster by number: 2
- 
- --- Monster Info ---
- Name: wild cat
- Base: feline, Color: U
- Speed: 120, HP: 9, Hearing: 40, AC: 14
- Sleepiness: 0, Depth: 2, Rarity: 2, Exp: 8
- Blows: [('CLAW', 'HURT', '1d3'), ('CLAW', 'HURT', '1d3')]
- Flags: ['BASH_DOOR'], Flags Off: []
- Description: fistful of needles.
- -------------------
- 
- Enter attribute to edit (or 'done' to finish): speed
- speed [120]: 100
- 
- --- Monster Info ---
- Name: wild cat
- Base: feline, Color: U
- Speed: 100, HP: 9, Hearing: 40, AC: 14
- Sleepiness: 0, Depth: 2, Rarity: 2, Exp: 8
- Blows: [('CLAW', 'HURT', '1d3'), ('CLAW', 'HURT', '1d3')]
- Flags: ['BASH_DOOR'], Flags Off: []
- Description: fistful of needles.
- -------------------
- 
- Enter attribute to edit (or 'done' to finish): done
- Enter 's' to search, 'l' to list, or 'x' to save and exit: x
- Saved 1 modified monster(s) to ./monster.txt
- Exiting the Monster File Editor. Goodbye!
