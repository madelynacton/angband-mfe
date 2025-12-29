## Changelog

---

- We changed the monster search function to allow the user to search directly for a monster instead of splitting the search process into 'base' and 'specific' monster types. If the user inputs a name that is included in multiple monster names, the program lists each monster and allows the user to input a number from the given list.
- We added a 'list' feature to the options screen in addition to the 'search' and 'save and exit' functions. This option numbers and lists every monster name in `monster.txt` and allows the user to choose one to edit.
- We changed the general flow of the program so that changes to monsters are only written to `monster.txt` when the program is terminated instead of every time the user specifies a change. This makes the logic for writing changes to the file easier.
- We made it so changes are written directly to the `monster.txt` file instead of a monster_new.txt file so that Angband can easily read the changes. The original contents of `monster.txt` will be copied into a separate file `monster_orig.txt` if it doesn't already exist. That file can be used as a backup in the event a user's changes need to be reverted back to the default settings. Writing directly back to monster.txt also allows user modifications to persist through program runs since that file is read in the load_monsters() method.
- We created a separate data structure to hold "static attributes" (attributes that cannot be modified with the program) within the Monster class so that they are not lost when the changes are written back to `monster.txt`