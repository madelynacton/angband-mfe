# PROCESS.md – Project Reflection

### Design vs. Reality
> Compare your final implementation to your original design. What was the most significant change you had to make, and why was your initial design insufficient?
The most significant change we made was in how the program displayed and handled monster data. Our original plan included multiple “screens” for navigation — a welcome menu, list view, and edit view — to simulate a GUI-style workflow. During development, we realized this structure was unnecessarily complex for a command-line interface.  
We simplified the design into a single **continuous command loop**, allowing users to view, search, and edit monsters directly from one interface. This approach made the program easier to use and test. Our initial design was insufficient because it didn’t consider how much easier and more intuitive a single interactive loop would be in a CLI setting.

---

### Estimation Accuracy
> Analyze your actual time spent vs. your estimates from Part 1. Which task had the biggest discrepancy? What does this tell you about the difficulty of estimating software tasks?
The task with the biggest discrepancy was **testing and debugging**. While we estimated 2–3 hours, it ended up taking closer to 5 hours. We needed more time to make sure all components — reading, editing, saving, and displaying monsters — worked correctly together.  This showed that estimating software development time is difficult, especially for integration and testing. Even small logic or input issues can take much longer to identify and fix than expected.

---

### Test Plan Effectiveness
> Did your original test plan successfully find bugs? Describe one bug you found during implementation that your original test plan did not account for.
Our original test plan caught several bugs related to file handling and user input validation. However, one issue that wasn’t covered was **when users entered invalid monster attributes** (for example, typing “hp” instead of “hit_points”). The program didn’t initially provide a helpful error message.  
We fixed this by adding better input validation and user feedback, which made the editing experience smoother and reduced confusion during testing.


### Lessons Learned
- Simplifying design often leads to better usability.  
- Testing always takes longer than planned.  
- Good documentation makes the project easier to understand and maintain.  
- Flexibility during implementation helps overcome design challenges.  

### Team Collaboration

- Core Logic & Data Model (Backend): Maddi Acton
- User Interface & Interaction (CLI): Justin Neblett
- QA, Testing, & Documentation Revision: Matthew Mindy
