"""------------------------------------------------------------------------------------------------
REMINDER PROGRAM
The data module will load data from the csv file and append into three different database : 
reminders_database, reminders_active_database and reminders_dismissed_database.
Then it will find the most recent entry for active , dismissed and future reminder entry , 
purpose to compare and get the most recent entry when reminder_id is repeated in the database
Then it will be categorized into : active, past and future reminder.
There will be also four actions : dismiss, set reminder, renew reminder and write all the reminders 
in the database will be created.
------------------------------------------------------------------------------------------------"""

import csv
import datetime

now = datetime.datetime(2025,4,7,10,0,0)
reminders_database = {}
reminders_active_database = []
reminders_dismissed_database = []

def load_database(reminders_file, active_file, dismissed_file):
    """
    This function will receive input as reminder_file, active_file, dismissed_file and read their content and store in respective database
    Parameter: path to csv for reminder_file, active_file, dismissed_file
    """

    global reminders_database , reminders_active_database , reminders_dismissed_database

    #LOAD REMINDER DATABASE 

    reminders_database = {}
    with open(reminders_file,'r') as f:
        lines = f.readlines()
    headers = lines[0].strip().split(',')

    for line in lines[1:]:
        reminder_id, reminder_text = line.strip().split(',')
        reminders_database[int(reminder_id)] = reminder_text.strip('"')

    #LOAD ACTIVE REMINDER DATABASE 
    reminders_active_database = []
    with open(active_file,'r') as f:
        lines = f.readlines()
    
    for line in lines[1:]:
        entry_id, reminder_id, active_from = line.strip().split(',')
        entry = {
            'entry_id':int(entry_id),
            'reminder_id':int(reminder_id),
            'active_from': datetime.datetime.fromisoformat(active_from.strip('"'))
        }
        reminders_active_database.append(entry)

    # LOAD DISMISS REMINDER DATABASE

    reminders_dismissed_database = []
    with open(dismissed_file,'r') as f:
        lines = f.readlines()
    
    for line in lines[1:]:
        entry_id, reminder_id, dismissed_at = line.strip().split(',')
        entry = {
            'entry_id':int(entry_id),
            'reminder_id':int(reminder_id),
            'dismissed_at': datetime.datetime.fromisoformat(dismissed_at.strip('"'))
        }
        reminders_dismissed_database.append(entry)

def recent_active_entry(reminder_id:int)->dict:
    """
    This function will find the most recent active entry 
    Parameter : int reminder id that need to check 
    Return : dict of the most recent/latest active entry or None
    """
    #Initiate a active_entries list with all the entry that in the active database but it's not in the future
    active_entries = [entry for entry in reminders_active_database if entry['reminder_id'] == reminder_id and entry['active_from'] <= now ]
        
    if not active_entries:
        return None 
    
    max_active_date = max(entry['active_from'] for entry in active_entries)

    # Iterate through the active_entries list to find the most recent entry
    for entry in active_entries:
        if entry['active_from'] == max_active_date:
            return entry
    
    return None
    
def recent_dismissed_entry(reminder_id:int)->dict:
    """
    This function will find the most recent dismissed entry
    Parameter : int reminder id that need to check
    Return : dict of most recent/latest dismissed entry or None
    """
    dismissed_entries = [ entry for entry in reminders_dismissed_database if entry['reminder_id'] == reminder_id]
       
    
    if not dismissed_entries:
        return None
    
    max_dismissed_at_date = max(entry['dismissed_at'] for entry in dismissed_entries)

    # Iterate through the dismissed_entries list to find most recent (dismissed) entry
    for entry in dismissed_entries:
        if entry['dismissed_at'] == max_dismissed_at_date:
            return entry
    return None

def future_active_entry(reminder_id:int)->dict:
    """
    This function will find the active entry but the date is in the future comparing to now
    Parameter : int reminder id that need to check
    Return dict of the earliest (active) entry in the future
    """
    future_entries = [entry for entry in reminders_active_database if entry['reminder_id'] == reminder_id and entry['active_from'] > now]
    
    if not future_entries:
        return None
    
    min_active_date = min(entry['active_from'] for entry in future_entries)

    # Iterate through future_entries list to find the earliest (active) entry
    for entry in future_entries:
        if entry['active_from'] == min_active_date:
            return entry
    return None


def get_active_reminders()->list:
    """
    This function will check if the reminder is active and store into active reminder list. 
    Active reminder contrainst:
    a.has an active entry (that is less than now)
    b.not yet dismissed or the most recent/lastest active timestamp is after (> than) the most recent/latest dismissed at timestamp
    Return : list (of dict) of active reminder with keys are reminder_id, reminder_text, active_from,dismissed_at
    """

    # Initiate an empty list to store active reminders 
    active_reminders = []

    # Iterate through key and value in reminders_database and get the recent active and recent dismiss entry
    for reminder_id, reminder_text in reminders_database.items():
        recent_active = recent_active_entry(reminder_id)
    
        if recent_active is None:
            continue

        recent_dismissed = recent_dismissed_entry(reminder_id)

        #Initate a is_active variable with the appropriate contrainst
        is_active = recent_dismissed is None or recent_active['active_from'] > recent_dismissed['dismissed_at']

        if is_active:               
            active_reminders.append({
                'reminder_id': reminder_id,
                'reminder_text': reminder_text,
                'active_from' : recent_active['active_from'],
                'dismissed_at' : None
            })
    return active_reminders
        
    
                
def get_past_reminders()->list:
    """
    This function will check if the reminder is passed and store into a list of past reminders. 
    Past reminder constraint:
    a.dismissed reminders and not renewed ones
    b.reminder is dismissed after (>) its most recent/latest active
    Return : list (of dict) of past reminders with keys are reminder_id, reminder_text, active_from,dismissed_at
    """
    # Initate an empty list to store past reminders
    past_reminders = []
    
    # Iterate through key and value in reminders_database and get the recent active and recent dismiss entry
    for reminder_id, reminder_text in reminders_database.items():
        recent_active = recent_active_entry(reminder_id)

        if recent_active is None:
            continue

        recent_dismissed = recent_dismissed_entry(reminder_id)

        #Initiate a is_past variable with appropriate contrainst
        is_past = recent_dismissed is not None and recent_dismissed['dismissed_at'] > recent_active['active_from']

        if is_past:
            past_reminders.append({
                    'reminder_id':reminder_id,
                    'reminder_text' : reminder_text,
                    'active_from': recent_active['active_from'],
                    'dismissed_at': recent_dismissed['dismissed_at']
                })
    return past_reminders

                
def get_future_reminders()->list:
    """
    This function will check if the reminder is active but in the future and store in a future reminder list
    Return : list of (dict) future reminders with keys are reminder_id, reminder_text, active_from,dismissed_at
    """
    # Initiate an empty list to store future reminder
    future_reminders = []

    # Iterate through key and value in reminders_database and get the future entry ( earliest active entry)
    for reminder_id, reminder_text in reminders_database.items():
        future_active = future_active_entry(reminder_id)

        if future_active is None:
            continue

        recent_dismissed = recent_dismissed_entry(reminder_id)
        
        #Update the dismissed at timestamp with fromtimestamp(0) default 
        dismissed_at = recent_dismissed['dismissed_at'] if recent_dismissed else datetime.datetime.fromtimestamp(0)

        future_reminders.append({
            'reminder_id' : reminder_id,
            'reminder_text' : reminder_text,
            'active_from' : future_active['active_from'],
            'dismissed_at': dismissed_at
        })
    return future_reminders
    

def set_reminder(reminder_text:str, active_from:datetime):
    """
    This function will receive an input with a reminder text the time it is set to become ative , then create a new reminder 
    Parameter : 
    reminder_text : str : reminder text 
    active time : datetime : the datetime when the reminder become active
    """
    # Create a new entry in reminders_database continuing from existing reminder id 
    if reminders_database:
        new_reminder_id = max(reminders_database.keys()) + 1
    else:
        new_reminder_id = 0

    reminders_database[new_reminder_id] = reminder_text


    # Add the new entry for reminders_active_database 
    if reminders_active_database:
        entry_id_ls = [entry['entry_id'] for entry in reminders_active_database]
        new_entry_id = max(entry_id_ls) + 1
    else:
        new_entry_id = 0
    
    # Add the new reminder into reminder active database

    reminders_active_database.append({
        'entry_id': new_entry_id,
        'reminder_id': new_reminder_id,
        'active_from' : active_from
    })

def dismiss_reminder(reminder_id:int)->bool:
    """
    This function will dismiss the reminder id if it is active
    Parameter : int reminder id
    Return : bool if the reminder id is sucessfully dismissed
    """

    # 1 : Check if reminder is not in reminders_database -> return none , nothing changed

    if reminder_id not in reminders_database:
        return False
    
    # 2 : Check if reminder is not currently in reminders_active_database ->return none, nothing change

    recent_active = recent_active_entry(reminder_id)
    if recent_active is None:
        return False
    

    # 3 : Check if the reminder is already dismissed (the dismissed at date is more (>) than active from date)
    recent_dismissed = recent_dismissed_entry(reminder_id)

    if recent_dismissed is not None and recent_dismissed['dismissed_at'] >= recent_active['active_from']:
        return False

    # Ok to dismiss by adding the new entry to reminders_dismissed_database 
    if reminders_dismissed_database:
         entry_id_ls = [entry['entry_id'] for entry in reminders_dismissed_database]
         new_entry_id = max(entry_id_ls) + 1
    else:
        new_entry_id = 0
    
    
    reminders_dismissed_database.append({
        'entry_id': new_entry_id,
        'reminder_id': reminder_id,
        'dismissed_at' : now
    })

    return True       


def renew_reminder(reminder_id:int, active_from:datetime)->bool:
    """
    This function will set an existing reminder to become active in the future
    Parameter :
    reminder_id : int 
    active_from : datetime , the future date time when the reminder should become active
    Return bool if the reminder id is sucessfully renewed

    """
    
    # 1: Check if reminder is not in reminders_database -> return none, nothing changed

    if reminder_id not in reminders_database:
        return False
    
    # 2: Check if active_from is in the future, if it's not -> return none , nothing changed

    if active_from <= now:
        return False
    
    # Ok to renew by add the new reminder to reminders_active_database

    if reminders_active_database:
        entry_id_ls = [entry['entry_id'] for entry in reminders_active_database]
        new_entry_id = max(entry_id_ls) + 1
    else:
        new_entry_id = 0

    reminders_active_database.append({
        'entry_id': new_entry_id,
        'reminder_id': reminder_id,
        'active_from' : active_from
    })

    return True


def dump_database(database_file):
    """
    This function will write all past, future and active reminders to a csv file.
    Parameter : database file path to csv file
    """
    #write all reminder id, reminder text, active from, dismiss at 
    
    with open(database_file,'w') as f:
        f.write("reminder_id,reminder_text,active_from,dismissed_at\n")
        active_reminders = get_active_reminders()
        past_reminders = get_past_reminders()
        future_reminders = get_future_reminders()

        # Create a dictionary to store the most recent dismissed timestamp for each reminder
        dismissed_timestamps = {}
        for entry in reminders_dismissed_database:
            reminder_id = entry['reminder_id']
            if reminder_id not in dismissed_timestamps or entry['dismissed_at'] > dismissed_timestamps[reminder_id]:
                dismissed_timestamps[reminder_id] = entry['dismissed_at']

        # WRITE PAST REMINDERS FIRST        
        for reminder in past_reminders:
            reminder_id = reminder['reminder_id']
            reminder_text = reminder['reminder_text']
            active_from = reminder['active_from'].isoformat()
            dismissed_at = reminder['dismissed_at'].isoformat()

            f.write(f"{reminder_id},{reminder_text},{active_from},{dismissed_at}\n")

        # WRITE FUTURE REMINDERS NEXT
        for reminder in future_reminders:           
            reminder_id = reminder['reminder_id']
            reminder_text = reminder['reminder_text']
            active_from = reminder['active_from'].isoformat()

            # Use default timestamp for renewed reminders
            dismissed_at = datetime.datetime.fromtimestamp(0).isoformat()

            f.write(f"{reminder_id},{reminder_text},{active_from},{dismissed_at}\n")

        # WRITE ACTIVE REMINDERS LAST
        for reminder in active_reminders:
            reminder_id = reminder['reminder_id']
            reminder_text = reminder['reminder_text']
            active_from = reminder['active_from'].isoformat()

            # Use the dismissed timestamp from the dictionary if available, otherwise use the default timestamp
            if reminder_id in dismissed_timestamps:
                dismissed_at = dismissed_timestamps[reminder_id].isoformat()
            else:
                dismissed_at = datetime.datetime.fromtimestamp(0).isoformat()

            f.write(f"{reminder_id},{reminder_text},{active_from},{dismissed_at}\n")