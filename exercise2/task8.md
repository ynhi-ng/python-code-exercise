Task 8 - Remind Me Later
Background
Your friend is super grateful for the program you've written for them, it's helped them out a lot. Since they've been using it everyday they've come up with a few extra features they want to be included.
 They often make the same reminder several times. They would like to set a reminder to repeat several times without having to create several copies of the reminder, and to have a history of all the times a reminder has been created and dismissed.

To achieve this we will split the database up into several pieces:

A table which records the text of a reminder with its ID.
+-Reminder ID-+-Reminder Text-+
| 0           | buy milk      |
+-------------+---------------+
| 1           | book dentist  |
+-------------+---------------+

A table which records each time a reminder has been repeated.
+-Entry ID-+-Reminder ID-+-----Active From-----+
| 0        | 0           | 2025-03-27 05:11:11 |
+----------+-------------+---------------------+
| 1        | 1           | 2025-04-07 11:00:00 |
+----------+-------------+---------------------+
| 2        | 0           | 2025-04-20 10:00:00 |
+----------+-------------+---------------------+

A table which records each time a reminder has been dismissed.
+-Entry ID-+-Reminder ID-+----Dismissed At-----+
| 0        | 0           | 2025-03-27 12:00:00 |
+----------+-------------+---------------------+
| 1        | 0           | 2025-04-20 16:00:00 |
+----------+-------------+---------------------+

Notice that in the second two tables, the same reminder_id can be repeated several times. This way we can allow the same reminder to become active and be dismissed several times, just like your friend wanted.
 Additionally, now that the active_from and dismissed_at times are stored separately from the reminder_text itself, we no longer have to store 1970-01-01 10:00:00 to stand in for "never been dismissed at all"; instead if a reminder has never been dismissed, its reminder_id simply won't appear in the table storing dismissed_at at all.
entry_id only exists so that we can distinguish the times a reminder became active or was dismissed. It is otherwise, just a number.

Description
You are allowed to modify the import statements in the scaffold; but you are not allowed to import any modules which weren't originally imported in the scaffold.

Please complete the function scaffold provided with the necessary code and appropriate documentation. You are allowed to create additional functions in this file if you feel it appropriate.

Warning: WARNING: Do not delete or rename the global variables and functions provided in the scaffold.
                    Do not add or remove parameters from the functions provided.

Warning: Do not remove the line `if __name__ == "__main__":`. It ensures that the code below only runs when you use the `Run` button, and not when you use the `Test` button.

When considering if a reminder is "active" or "past" in this system, you look up the most recent timestamp which have already passed relative to the current time (now) in the respective database, i.e. active_from from the reminders_active_database and dimissed_at from the reminders_dismissed_database. Using those times, you decide if the reminder is "active" or "past" as in Task 7. A reminder with no entry in the reminders_dismissed_database is considered "active". Similarly, a reminder is considered "future" if it has an active_from value in the future to now. If there are multiple future active_from values, the one closest to now is used.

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

If a "future" reminder has no entry in reminders_dismissed_database, datetime.fromtimestamp(0)     is used as its `dismissed_at` value.

def set_reminder(reminder_text, active_from): receives as input a reminder_text string, and a active_from date/time. It creates a new reminder. A reminder is added to reminders_database with a new reminder_id, and reminder_text set to the corresponding argument. It becomes active at active_from with a new entry_id in reminders_active_database, and has no entry in reminders_dismissed_database.

The new reminder_id should be the largest reminder_id in reminders_database, plus one.

The new entry_id should be the largest entry_id in reminders_active_database, plus one.

def dismiss_reminder(reminder_id): receives as input a reminder_id identifier of the reminder to be dismissed. It dismisses the identified reminder. If reminder_id does not exist in reminders_database, nothing is changed. If the reminder identified is currently "past", no changes are made to the databases. Otherwise, a new entry is added to reminders_dismissed_database dismissing the reminder at now. Any previous entries in the database are left unchanged.

The new entry_id should be the largest entry_id in reminders_dismissed_database, plus one.

def renew_reminder(reminder_id, active_from): receives as input a reminder_id identifier, and a active_from date/time. It sets the identified reminder to become "active" at active_from. If reminder_id is not found in the reminders_database, nothing is changed. If active_from has not yet passed relative to now, the reminder identified is scheduled to become "active" at active_from in reminders_active_database with a new entry_id. Any previous entries in the database are left unchanged.

The new entry_id should be the largest entry_id in reminders_active_database, plus one.

# reminders.py
The reminders.py module provides user interaction with the reminders.

If the reminders module has "__main__" as it's __name__ value, it should load test_data.csv, test_active.csv, and test_dismissed.csv and display all active reminders in a numbered list (starting from 1 and counting up) before displaying a prompt for user input.

The user can input renew <X> at <TIME> where <X> is an integer (you can assume <X> will be a valid integer, but may not be one of the numbers from the "active", "past", or "future" reminder lists), and <TIME> is a valid ISO 8601 (opens in new tab) string. The program should set the selected reminder to become active at <TIME>.
 If <X> is not a valid selection from any of the "active", "past", or "future" lists an error is printed and the user is prompted for input again.

All other commands are as in Task 7.

A users input may not begin with a correct command name ("dismiss", "remind", "remind me", "renew", "future reminders", or "past reminders"). In this case your program should prompt for input again.

Note: You can assume that the inputs given to all your functions are of the correct type and that any ISO 8601 (opens in new tab) strings the user enters in the menu is correctly formatted.

Examples


Example 1:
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
> quit
goodbye

Example 2:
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
> quit
goodbye

Example 3:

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
> quit
goodbye


Example 4:
ACTIVE REMINDERS
1. buy milk
> future reminders
FUTURE REMINDERS
2. book dentist
> renew 10 at 2026-01-01 10:00:00
10 is not a valid item from the menu.
> quit
goodbye

