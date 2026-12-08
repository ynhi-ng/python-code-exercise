"""------------------------------------------------------------------------------------------------
REMINDER PROGRAM
The data module will load data from the csv file and append into reminders_database. 
Then it will be categorized into : active, past and future reminder.
There will be also two actions : dismiss and set reminder will be created.
------------------------------------------------------------------------------------------------"""

import csv
import datetime

now = datetime.datetime(2025,4,7,10,0,0)
reminders_database = []

def load_database(reminders_file):
    """
    The function will receive input as a reminder file then read the content and store in reminders_database
    Parameter 
    reminder_file : str : the path to the csv file which has the reminder data
    """

    global reminders_database

    #Initiate an empty list(of dict) to store reminder data
    reminders_database = []

    #Open reminders_file to read 
    with open(reminders_file, 'r') as f:
        lines = f.readlines()

    #Iterate through each line and get the reminder id , text , active from and dismissed at 
    for line in lines[1:]:
        values = line.strip().split(',') 
        reminder = {
                'reminder_id' : int(values[0]),
                'reminder_text' : values[1].strip('"'),
                'active_from' : datetime.datetime.fromisoformat(values[2].strip('"')),
                'dismissed_at' : datetime.datetime.fromisoformat(values[3].strip('"'))
            }

        reminders_database.append(reminder)


def get_active_reminders()->list:
    """
    This function will check if the reminder is active . 
    Active reminder constraint :
    a.active from timestamp is later than (> than) dismissed at timestamp
    b.active from timestamp is less than now 
    Return 
    active_reminders : list include all the reminders in the reminder database that are active, without modifying the original reminder database
    """
    
    #Initiate an empty list (of dict) to store active reminder 
    active_reminders = []

    for reminder in reminders_database:
        if (reminder['active_from'] > reminder['dismissed_at'] and reminder['active_from'] <= now):
            active_reminders.append(reminder.copy())
    return active_reminders

def get_past_reminders()->list:
    """
    This function will check if the reminder is past. 
    Past reminder constraint: 
    a.both active from and dismissed at timestamp is less than now 
    b.dismissed at timestamp is later (> than) than active from timestamp 
    Return
    past_reminders : list include all the reminders in the reminder database that are past, without modifying the original reminder database 
    """
    #Initiate an empty list (of dict) to store past reminder
    past_reminders = []

    for reminder in reminders_database:
        if (reminder['active_from'] <=  reminder['dismissed_at'] 
            and reminder['active_from'] <= now
            and reminder['dismissed_at']<= now):
            past_reminders.append(reminder.copy())
    return past_reminders    
    

def get_future_reminders()->list:
    """
    This function will check if the reminder is in the future.
    Future constraint:
    a.active from timestamp is later than (> than) now 
    Return
    past_reminders : list include all the reminders in the reminder database that are in the future, without modifying the original reminder database 
    """
    #Initiate an empty list (of dict) to store future reminder
    future_reminders = []

    for reminder in reminders_database:
        if reminder['active_from'] > now: 
            future_reminders.append(reminder.copy())
    return future_reminders  

def set_reminder(reminder_text:str, active_from:datetime):
    """
    This function will create a new reminder
    Parameter:
    reminder_text : str the text of the reminder
    active_from : datetime : the datetime when the reminder becomes active 
    """
    global reminders_database

    if reminders_database:
        max_id = max(reminder['reminder_id'] for reminder in reminders_database)
    else:
        max_id = -1 #This logic will make sure the first id start at 0 when it's incremented 

    new_id = max_id + 1
    new_reminder = {
        'reminder_id' : new_id,
        'reminder_text' : reminder_text,
        'active_from' : active_from,
        'dismissed_at' : datetime.datetime.fromtimestamp(0)
    }

    reminders_database.append(new_reminder)

def dismiss_reminder(reminder_id:int)->bool:
    """
    This function will dismiss the identified reminder by setting the dismissed_at value to now value
    Parameter
    reminder_id : int : the id of the reminder to dismiss
    Return : bool True if the reminder id is successfully dismissed
    """

    global reminders_database

    # Iterate through reminders_database to check get the reminder_id in the parameter, and check if the reminder is in the past -> return false ( nothing changed)
    for reminder in reminders_database:
        if reminder['reminder_id'] == reminder_id:
            if (reminder['active_from'] <= reminder['dismissed_at'] 
            and reminder['active_from'] <= now
            and reminder['dismissed_at']<= now):
                return False
            else :
                reminder['dismissed_at'] = now
                return True
    return False