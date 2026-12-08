Task 9 - Take A Snap
Background
Your friend wants to be able to take a snapshot of the current database and export it for their own projects. They've asked you to add this functionality to your program.

Description
You are allowed to modify the import statements in the scaffold; but you are not allowed to import any modules which weren't originally imported in the scaffold.

Please complete the function scaffold provided with the necessary code and appropriate documentation. You are allowed to create additional functions in this file if you feel it appropriate.

Warning: WARNING: Do not delete or rename the global variables and functions provided in the scaffold.
                    Do not add or remove parameters from the functions provided.

Warning: Do not remove the line if __name__ == "__main__":. It ensures that the code below only runs when you use the Run button, and not when you use the Test button.

# data.py
The data.py module provides access to your friend's reminders data.

The now global variable is to be considered the "current" date/time for the program. Its value should not change while the program is running, and be set to the date and time: 10AM the 7th of April 2025, at the start of the program.

The reminders_database global variable should be used to store the reminder text of all reminders.

The reminders_active_database global variable should be used to store the times that each reminder in reminders_database became active.

The reminders_dismissed_database global variable should be used to store the times that each reminder in reminders_database was dismissed.

def load_database(reminders_file, active_file, dismissed_file): receives as input a reminders_file file path, a active_file file path, and a dismissed_file file path. It reads the contents of the reminders_file, active_file, and dismissed_file files as CSV data and stores the loaded reminders in the respective *_database global variables, replacing any previous databases.

def get_active_reminders(): returns a list of all the reminders in the database which are "active". Modifying the result of get_active_reminders should make no change to the actual entries in the database.

def get_past_reminders(): returns a list of all the reminders which are "past" in the database. Modifying the result of get_past_reminders should make no change to the actual entries in the database.

def get_future_reminders(): returns a list of all the reminders which will become "active" in the future. Modifying the result of get_future_reminders should make no change to the actual entries in the database.

If a "future" reminder has no entry in reminders_dismissed_database, datetime.fromtimestamp(0) is used as its dismissed_at value.

def set_reminder(reminder_text, active_from): receives as input a reminder_text string, and a active_from date/time. It creates a new reminder. A reminder is added to reminders_database with a new reminder_id, and reminder_text set to the corresponding argument. It becomes active at active_from with a new entry_id in reminders_active_database, and has no entry in reminders_dismissed_database.

The new reminder_id should be the largest reminder_id in reminders_database, plus one.

The new entry_id should be the largest entry_id in reminders_active_database, plus one.

def dismiss_reminder(reminder_id): receives as input a reminder_id identifier of the reminder to be dismissed. It dismisses the identified reminder. If reminder_id does not exist in reminders_database, nothing is changed. If the reminder identified is currently "past", no changes are made to the databases. Otherwise, a new entry is added to reminders_dismissed_database dismissing the reminder at now. Any previous entries in the database are left unchanged.

The new entry_id should be the largest entry_id in reminders_dismissed_database, plus one.

def renew_reminder(reminder_id, active_from): receives as input a reminder_id identifier, and a active_from date/time. It sets the identified reminder to become "active" at active_from. If reminder_id is not found in the reminders_database, nothing is changed. If active_from has not yet passed relative to now, the reminder identified is scheduled to become "active" at active_from in reminders_active_database with a new entry_id. Any previous entries in the database are left unchanged.

The new entry_id should be the largest entry_id in reminders_active_database, plus one.

def dump_database(database_file): receives as input a database_file file path. It writes all reminders "past", "present", and "future" to the file. The database should be written to database_file in a CSV format. The columns and headers to be included are reminder_id, reminder_text, active_from, and dismissed_at in that order. Each past/active/future reminder should appear in the output file, with its current dismissed/active/future values as returned by get_active_reminders, get_past_reminders, and get_future_reminders. If a reminder_id is both "active" and "future", an entry should be added to the output file for the "active" instance, but not the "future" instance. If a reminder_id has never been dismissed it's dismissed_at value is datetime.fromtimestamp(0).

Note: The order of the rows is unassessed.

# reminders.py
The reminders.py module provides user interaction with the reminders.

If the reminders module has "__main__" as it's __name__ value, it should load test_data.csv, test_active.csv, and test_dismissed.csv and display all "active" reminders in a numbered list (starting from 1 and counting up) before displaying a prompt for user input.

The user can input dump to <TEXT> where text is the remaining text of the line. The program should write a snapshot of the current database, using <TEXT> stripped of leading and trailing white-space as the path to the file to be written to. You can assume <TEXT> will be a valid file path.
 The message "<TEXT> has been written" is displayed and the user is then prompted for input again.

The user can input "quit". The program should print "goodbye" and finish running normally.

All other commands are as in Task 8.

A users input may not begin with a correct command name ("dismiss", "remind", "remind me", "renew", "future reminders", "past reminders", or "dump to"). In this case your program should prompt for input again.

Note: You can assume that the inputs given to all your functions are of the correct type and that any ISO 8601 (opens in new tab) strings the user enters in the menu is correctly formatted.

Examples

Example 1:
ACTIVE REMINDERS
1. buy milk
> dump to temp_db.csv
temp_db.csv has been written
> quit
goodbye

# Content temp_db.csv
# reminder_id,reminder_text,active_from,dismissed_at
# 0,buy milk,2025-03-27 05:11:11,1970-01-01 10:00:00
# 1,book dentist,2025-04-07 11:00:00,2025-04-07 16:00:00


Example 2:
ACTIVE REMINDERS
1. buy milk
> dismiss 1
ACTIVE REMINDERS
> past reminders
PAST REMINDERS
-1. buy milk
> renew -1 at 2026-01-01 10:00:00
ACTIVE REMINDERS
> future reminders
FUTURE REMINDERS
1. buy milk
2. book dentist
> past reminders
PAST REMINDERS
-1. buy milk
> dump to temp_db.csv
temp_db.csv has been written
> quit
goodbye

# Content temp_db.csv
# reminder_id,reminder_text,active_from,dismissed_at
# 0,buy milk,2025-03-27 05:11:11,2025-04-07 10:00:00
# 1,book dentist,2025-04-07 11:00:00,2025-04-07 16:00:00
# 0,buy milk,2026-01-01 10:00:00,1970-01-01 10:00:00


Example 3:
ACTIVE REMINDERS
1. buy milk
> future reminders
FUTURE REMINDERS
2. book dentist
> renew 1 at 2026-01-01 10:00:00
ACTIVE REMINDERS
1. buy milk
> future reminders
FUTURE REMINDERS
2. buy milk
3. book dentist
> dump to temp_db.csv
temp_db.csv has been written
> quit
goodbye

# Content temp_db.csv
# reminder_id,reminder_text,active_from,dismissed_at
# 0,buy milk,2025-03-27 05:11:11,1970-01-01 10:00:00
# 1,book dentist,2025-04-07 11:00:00,2025-04-07 16:00:00

Example 4:
ACTIVE REMINDERS
1. buy milk
> future reminders
FUTURE REMINDERS
2. book dentist
> renew 2 at 2026-01-01 10:00:00
ACTIVE REMINDERS
1. buy milk
> future reminders
FUTURE REMINDERS
2. book dentist
> dump to temp_db.csv
temp_db.csv has been written
> quit
goodbye

# Content temp_db.csv
# reminder_id,reminder_text,active_from,dismissed_at
# 0,buy milk,2025-03-27 05:11:11,1970-01-01 10:00:00
# 1,book dentist,2025-04-07 11:00:00,2025-04-07 16:00:00

