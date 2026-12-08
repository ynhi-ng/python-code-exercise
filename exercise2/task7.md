Task 7 - Forget Me Not
Background
A friend has asked you to make a small reminders program for them. Running the program will list the reminders your friend has left for themself. It's also important to them that they can create reminders for the future too. They have so many ideas for cool features!

An example of their reminders data is given below:

+-Reminder ID-+-Reminder Text-+-----Active From-----+----Dismissed At-----+
| 0           | buy milk      | 2025-03-27 05:11:11 | 1970-01-01 10:00:00 |
+-------------+---------------+---------------------+---------------------+
| 1           | book dentist  | 2025-04-07 11:00:00 | 2025-04-07 16:00:00 |
+-------------+---------------+---------------------+---------------------+

Each reminder has a unique identifier, some text saying what it is a reminder about, and the time 'active from' time when they need to be reminded. The 'dismissed at' time is the time when your friend no longer wants to be reminded.
The 'dismissed at' time of 1970-01-01 10:00:00 may seem out of place, that's because its standing in for "never been dismissed at all" for now in the ISO 8601 (opens in new tab) date/time format.

Description
You are allowed to modify the import statements in the scaffold; but you are not allowed to import any modules which weren't originally imported in the scaffold.

Please complete the function scaffold provided with the necessary code and appropriate documentation. You are allowed to create additional functions in this file if you feel it appropriate.

Warning: WARNING: Do not delete or rename the global variables and functions provided in the scaffold.
                    Do not add or remove parameters from the functions provided.

Warning: Do not remove the line if __name__ == "__main__":. It ensures that the code bellow only runs when you use the Run button, and not when you use the Test button.

# data.py
The data.py module provides access to your friend's reminders data.

The now global variable is to be considered the "current" date/time for the program. Its value should not change while the program is running, and be set to the date and time: 10AM the 7th of April 2025, at the start of the program.

The reminders_database global variable should be used to store the data of all the reminders.

def load_database(reminders_file): receives as input a reminders_file file path. It reads the contents of the reminders_file file as CSV data and stores the loaded reminders in reminders_database, replacing any previous database.

def get_active_reminders(): returns a list of all the reminders in the database which are "active". Modifying the result of get_active_reminders should make no change to the actual entries in the database.

A reminder is considered "active" if it's active_from field is more recent than its dismissed_at field, and active_from has already passed relative to now.

def get_past_reminders(): returns a list of all the reminders which are "past" in the database. Modifying the result of get_past_reminders should make no change to the actual entries in the database.

A reminder is considered "past" if it's dismissed_at field is equal to or more recent than its active_from field, and both the active_from and dismissed_at fields have already passed relative to now.

def get_future_reminders(): returns a list of all the reminders which will become "active" in the future. Modifying the result of get_future_reminders should make no change to the actual entries in the database.

A reminder is considered "future" if it's active_from field is in the future relative to now.

def set_reminder(reminder_text, active_from): receives as input a reminder_text string, and a active_from date/time. It creates a new reminder. A reminder is added to reminders_database with a new reminder_id, and reminder_text and active_from set to the corresponding arguments. The initial value for dismissed_at is datetime.fromtimestamp(0).

The new reminder_id should be the largest reminder_id in the database, plus one.

def dismiss_reminder(reminder_id): receives as input a reminder_id identifier of the reminder to be dismissed. It dismisses the identified reminder. If reminder_id is not found in the database, nothing is changed. If the reminder identified is currently "past", (as per get_past_reminders description) nothing is changed. Otherwise, the reminders dismissed_at value is set to now.

# reminders.py
The reminders.py module provides user interaction with the reminders.

If the reminders module has "__main__" as it's __name__ value, it should load test_data.csv and display all "active" reminders in a numbered list (starting from 1 and counting up) before displaying a prompt for user input.

When reminders are being displayed, they should be ordered by their reminder_ids. The reminder with the lowest reminder_id in the list should be printed first, then the reminder with the second lowest reminder_id, and so on.

The user can input dismiss <X> where <X> is a positive integer (you can assume <X> will be a valid positive integer, but may not be one of the numbers from the list of "active" reminders). The program should dismiss the selected "active" reminder, and display the "active" reminders again.
 If <X> is not a valid selection from the "active" reminders list an error is printed and the user is prompted for input again.

The user can input remind me now <TEXT> where <TEXT> is the remaining text of the line. The program should set a new reminder with content <TEXT> after it as been stripped of leading and trailing white-space which is "active" from now.
 The active reminders should then be displayed again.

The user can input remind at '<TIME>' <TEXT> where <TIME> is a valid ISO 8601 (opens in new tab) string and <TEXT> is the remaining text of the line. The program should set a new reminder with content <TEXT> after it as been stripped of leading and trailing white-space which will become "active" at <TIME>.
 The active reminders should then be displayed again.

The user can input future reminders. The program should display all "future" reminders in a numbered list (continuing the count from the displayed "active" reminders).
 The user is then prompted for input again.

The user can input past reminders. The program should display all "past" reminders in a numbered list (starting from -1 and counting down).
 The user is then prompted for input again.

The user can input "quit". The program should print "goodbye" and finish running normally.

A users input may not begin with a correct command name ("dismiss", "remind", "remind me", "future reminders", or "past reminders"). In this case your program should prompt for input again.

Note: You can assume that the inputs given to all your functions are of the correct type and that any ISO 8601 (opens in new tab) strings the user enters in the menu is correctly formatted.

Examples

Example 1:
ACTIVE REMINDERS
1. buy milk
> future reminders
FUTURE REMINDERS
2. book dentist
> quit
goodbye

Example 2:
ACTIVE REMINDERS
1. buy milk
> dismiss 10
10 is not a valid item from the menu.
> dismiss 1
ACTIVE REMINDERS
> past reminders
PAST REMINDERS
-1. buy milk
> quit
goodbye

Example 3:
ACTIVE REMINDERS
1. buy milk
> remind me now brush teeth
ACTIVE REMINDERS
1. buy milk
2. brush teeth
> dismiss 2
ACTIVE REMINDERS
1. buy milk
> dismiss 1
ACTIVE REMINDERS
> past reminders
PAST REMINDERS
-1. buy milk
-2. brush teeth
> quit
goodbye

Example 4:

ACTIVE REMINDERS
1. buy milk
> abcdefg
> not a command
> dismiss 1
ACTIVE REMINDERS
> quit
goodbye





