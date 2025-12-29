## Additional Attributes
- **Rarity**  
- **Color**
- **Hearing**
- **Armor Class**
- **Sleepiness**
- **Depth**

---

## Monster Selection Method
- **Name search or number select**

---

## Screens
- **Welcome screen**  
- **Options screen (search, list, save and quit)**
- **Monster search screen**
- **Edit attribute screen**
- **Changes saved screen**

---

## Use Cases

### 1. Monster Edit File
**Actor:** User  

**Pre-conditions:**
- Have `gamedata` directory installed with Angband  
- User has write access to `gamedata` directory  

**Description:**
1. Launch Angband with `gamedata`
2. Loads `monster.txt` or `monster_orig.txt` if `monster.txt` does not exist
3. Search for a monster
4. Select specific monster from listed options
5. System displays current attributes
6. Edit attributes
7. System validates input
8. User saves changes to new monster file
9. Relaunch Angband to see the new changes  

**Post-conditions:**
- New `monster.txt` file is created  
- Angband reflects changes when launched  

---

### 2. Wrong Path
**Actor:** User  

**Pre-conditions:**
- Have `gamedata` directory installed with Angband  
- User has write access to `gamedata` directory  

**Description:**
1. User provides wrong path  
2. System shows an error  
3. User corrects path  

---

### 3. Monster Search
**Actor:** User  

**Pre-conditions:**
- Have `gamedata` directory installed with Angband  
- User has write access to `gamedata` directory  

**Description:**
1. User enters “Dragon”  
2. System lists matching results  
3. User selects one option

---

## Class Diagrams

- Show flow of Python program asking for user input and storing it as a variable  
- Show flow to documentation files and how those are updated  
- **Main class diagram:**  
  - Python method takes input  
  - Reads from `monster.txt`
  - If `monster_orig.txt` doesn't exist, copy `monster.txt` contents into new file
  - Writes to `monster.txt`  
  - Updates original documentation files  
  - Game files use the new monster file  

**Relationships to represent:**
- Composition  
- Inheritance  
- Aggregation  

---

## Major Tasks

- Write Python file to take user input and write to `monster.txt`
- Test user input to ensure correct writing and reading between files  
- Documentation  
- Test cases and edge cases:
  - What if a monster doesn’t exist?  
  - Big vs small numerical values?  
  - Different monster types?  
  - Does the algorithm handle all cases correctly?  

---

## Test Plan

1. **Test the user input Python file**  
   - Verify correct read/write behavior using a test file  
   - If successful, test directly on `monster.txt`

2. **Test dependent files**  
   - Ensure updated monster edits are reflected in the game  

3. **Edge Cases & Gameplay Flow**
   - User saves data with no changes → should proceed normally  
   - `monster.txt` has 0 monsters → should return an error  
   - User enters an empty player name → should default to “Player”

**Valid results:**  
- Successful user input between files  
- Dependent files updated properly  
- Gameplay reflects new monster data  

---

## Work Division

| Team Member | Responsibilities |
|--------------|------------------|
| **Maddi** | Wrote initial Python logic and helped with documentation |
| **Johnny** | Polished logic and fixed bugs identified in testing |
| **Matthew** | Worked on documentation and Python logic |
| **Justin** | Ran test cases and wrote testing documentation |
| **Disha** | Wrote process and README documentation |

---

## Time Estimate

| Task | Estimated Time |
|-------|----------------|
| Set up environment | 1 hour |
| Create & validate Python user input system | 4–5 hours |
| Check dependent files | 2–3 hours |
| Testing | 3 hours |
