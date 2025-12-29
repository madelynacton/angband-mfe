# Test Plan - Monster File Editor

## Test Strategy

## Phase 1: Unit Testing
Test individual components in isolation before integration:

1. FileParser - Test reading monster.txt with sample data
2. FileWriter - Test writing to a test file before modifying monster.txt
3. Validator - Test validation rules for each attribute

### Phase 2: Integration Testing
Test components working together:
1. Load actual monster.txt and verify parsing
2.  Edit monsters and verify changes persist in memory
3. Save to new file and verify format matches original

### Phase 3: System Testing
Test complete user workflows end-to-end

### Phase 4: Acceptance Testing
Test with actual Angband to verify game accepts modified files

## Test Cases

python3 mfe.py ~/MFE-Team09

1. Basic Startup Tests

**1.1 Program Launch**
- Test: Run program with valid gamedata path
- Expected: Welcome displays
- Pass Criteria: No errors, welcome message appears
- STATUS: PASS (Welcome to the Monster File Editor (MFE)!)

**1.2 **Valid Directory Path**
- Test Provide non-existent directory path
- Expected: Error message displayed
- Pass Criteria: monster.txt and dependent files loaded
- STATUS: PASS (File not found: {file_path})

**1.4 Missing monster.txt**
- Test: Run with directory missing monster.txt
- Expected: Specific error about missing file
- Pass Criteria: Detects missing file
- STATUS: PASS (File not found: {file_path})

**1.5 Empty monster.txt**
- Provide monster.txt with 0 monsters
- Expected: Error message "No monsters found"
- Pass Criteria: Graceful handling, clear error
- STATUS: PASS (No monsters found!)

2. Navigation Tests

**2.1 Main Menu Display**
- Test: Complete startup successfully
- Expected: Main menu displays all options
- Pass Criteria: All menu items visible and numbers
- STATUS: PASS  (Loaded 624 monsters)

**2.2 Navigate to Monster Selection**
- Test: Select "Edit Monster" from main menu
- Expected: Monster selection screen appears
- Pass Criteria: Can see monster categories or search prompts
- STATUS: (PASS) Enter 's' to search, 'l' to list, or 'x' to save and exit: s


3. Monster Selection Tests

**3.1 Search and Select Monster**
- Test: Search for specific monster
- Expected: Monster found and selected
- Pass Criteria: Correct monster loaded for editing
- STATUS: PASS (Enter search term:)

**3.2 Browse by List**
- Test: Select list method of monster selection
- Expected: "Monster not found" message
- Pass Criteria: Error, message, return to search
- STATUS: PASS (1: filthy street urchin
2: scrawny cat
3: scruffy little dog
4: Farmer Maggot...)

4. Attribute Editing Tests

**4.1 Display Monster Attributes**
- Test: Select a monster
Expected: All current attributes displayed
Pass Criteria: Monster details shown
- STATUS: PASS (--- Monster Info ---
Name: scrawny cat
Base: feline, Color: U)

**4.2 Edit Speed - Valid**
- Test: Change monster speed from 120 to 140
- Expected: Speed updates successfully
- Pass Criteria: Monster shows updated speed
- STATUS: PASS (speed [123]: 127

--- Monster Info ---
Name: scrawny cat
Base: feline, Color: U
Speed: 127,)

**4.3 Edit Speed - Invalid Negative**
- Test: Try to set speed to -10
- Expected: Error message "Must be a number"
- Pass Criteria: Original speed unchanged, clear error
- STATUS: PASS (Invalid input! speed must be greater than 0.)


**4.4 Edit Speed - Invalid String**
- Test: Try to set speed to "abc"
- Expected: Error message "Must be a number"
- Pass Criteria: Original speed unchanged, clear error
- STATUS: PASS (Invalid input! speed must be an integer (example: 100))

**4.5 Edit Hit - Points - Valid**
- Test: Increase HP value by 5
- Expected: HP updates successfully
- Pass Criteria:  Shows updated HP value
- STATUS: PASS (hit_points [2]: 3 Speed: 127, HP: 3)

**4.6 Edit Hit - Points - Invalid**
- Test: Change HP to a negative or non-numeric value
- Expected: Error message, value rejected
- Pass Criteria:  Shows unchanged HP value
- STATUS: PASS (Invalid input! hit_points must be greater than 0.)


**4.7 Edit Experience Points**
- Test: Change XP value
- Expected: XP value updates successfully
- Pass Criteria:  Shows updated XP value
- STATUS: PASS (experience [0]: 100 Sleepiness: 10, Depth: 0, Rarity: 3, Exp: 100)

**4.8 Add Blow**
- Test: Add valid blow
- Expected: Blow added to monster's attacks
- Pass Criteria: Monster shows new attack
- STATUS: PASS (Would you like to add or remove a blow? (a/r): a
Enter new blow (format METHOD:EFFECT:DAMAGE): PUNCH, Blows: [('CLAW', 'HURT', '1d1'), ('PUNCH',)])

**4.9 Add Invalid Blow Method**
- Test: Try to add blow with method not in blow_methods.txt
- Expected: Error message, blow rejected
- Pass Criteria: Only valid methods accepted
- STATUS: PASS (Enter new blow (format METHOD:EFFECT:DAMAGE): BAN
Invalid input! Valid blow methods are:
BEG, BITE, BUTT, CLAW, CRAWL, CRUSH, DROOL, ENGULF, GAZE, HIT, INSULT, KICK, MOAN, PUNCH, SPIT, SPORE, STING, TOUCH, WAIL)


**4.10 Edit Flags**
- Test: Add/remove monster flags
- Expected: Description updates
- Pass Criteria: Full text stored correctly
- STATUS: PASS (Would you like to (a)dd or (r)emove a flag? a
Enter flag to add: 45
Added 45 to flags.)

**4.11 Edit Description**
- Test: Change multi-line description text
- Expected: Description updates
- Pass Criteria: Full text stored correctly
- STATUS: PASS (Enter attribute to edit (or 'done' to finish): desc       
desc [A skinny little furball with sharp claws and a menacing look.]: hello my name is kitten)


**4.12 Edit Custom Attributes**
- Test: Edit your 2-chosen attributes
- Expected: Attributes updates successfully
- Pass Criteria: changes are seen
- STATUS: PASS (speed [123]: 127, (hit_points [2]: 3 Speed: 127, HP: 3))

5. Data Integriy Tests

**5.1 Multiple Edits Same Monster**
- Test: Edit speed, HP, and description of one monster
- Expected: All changes seen
- Pass Criteria: All 3 edits visible when viewing monster
- STATUS: PASS (--- Monster Info ---
Name: scrawny cat
Base: feline, Color: U
Speed: 127, HP: 3, Hearing: 30, AC: 1
Sleepiness: 10, Depth: 0, Rarity: 3, Exp: 100
Blows: [('CLAW', 'HURT', '1d1'), ('PUNCH',)]
Flags: ['RAND_25', '45'], Flags Off: []
Description: hello my name is kitten)

**5.2 Edit Multiple Monster**
- Test: Edit Monster A, then Monster B in the same session
- Expected: All changes seen
- Pass Criteria: Both monsters show their respective edits
- STATUS: PASS (Edited scruffy cat (speed to 127) and scurffy dog to 122 in the same session. Both saved in the saved file)

**5.3 Cancel Edits**
- Test: Start editing, then cancel without saving
- Expected: Changes discarded
- Pass Criteria: Original values unchanged
- STATUS: PASS (Closed the program after edited scruffy cat (speed to 120). Change didn't appear in saved file)


6. Save/Export Tests

**6.1 Save to New Files**
- Test: Edit monsters, save with new filename
- Expected: New monster.txt file created
- Pass Criteria: File exits in gamedata directory
- STATUS: PASS (Monster file was updated after editing cat speed)

**6.2 Save With No Changes**
- Test: Load program, don't edit anything, save
- Expected: File saved (same as the original)
- Pass Criteria: No errors, file created successfully
- STATUS: PASS (File was identical to original file)

**6.3 Verify File Format**
- Test:Open saved file in text editor
- Expected: Format matches original monster.txt
- Pass Criteria: Proper syntax, readable structure
- STATUS: PASS (Format matched the original file after making changes)

**6.4 Verify Edited Data**
- Test: Edit monster, save, open file and search for that monster
- Expected: Changes reflected in saved file
- Pass Criteria: Edited values present in file
- STATUS: PASS (Saw the changes in the saved file for the cat)


7. Integration Tests (with Angband)

**7.1 Angband Loads Modified File**
- Test: Replace monster.txt with edited version, launch Angband
- Expected: Angband starts without errors
- Pass Criteria: No parsing errors, game loads to main menu
- STATUS: PASS (Angband boots up with no errors or crashes)


**7.2 Verify Changes in Game**
- Test: Edit specific monster (see change in-game)
- Expected: Monster displays speed = 200 in game
- Pass Criteria: Edits visible during actual gameplay
- STATUS: PASS (Edited monster seen in game)


Edge Cases

**E.1 Empty String for Monster Name**
- Test: Try to set monster name to empty string ""
- Expected: Default Behavior
Pass Criteria: Empty monster name is changed to ""
- STATUS: PASS (Name was changed to "")

**E.2 Special Characters**
- Test: Enter special characters
- Expected: Handles Case
- Pass Criteria: No crashes
- STATUS: PASS (Monster description contained special characters for the scruffy cat)