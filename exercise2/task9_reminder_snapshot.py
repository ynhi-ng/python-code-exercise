"""------------------------------------------------------------------------------------------------
REMINDER PROGRAM
This reminder program will import data module to load data and prompt user to input command and 
display result accordingly to command.
Since there might be a miss-matched between reminder id display ( to user ) and reminder id in each 
active and dismissed database, reminder_status_log dict is created to keep track with all the 
entries and there respective status.
------------------------------------------------------------------------------------------------"""

import data
import datetime

# Initiate a dictionary to combine and map the reminder_id display and reminder id in each active and dismiss database, and to track the reminder status
reminder_status_log = {}

def get_reminder_id(reminder:dict)->int:
    """
    This function will get all the reminder id from corresponding dictionary
        Parameter : reminder : dictionary of reminder 
    Return 
        reminder_id : int 
    """
    return reminder['reminder_id']

def display_active_reminders():
    """
    This function will call the function get_active_reminders from data module and display list of reminder
    Return : list of active reminder 
    """
    global reminder_status_log
    active_reminders = data.get_active_reminders()
    #Sort the order of the reminder id (lowest to highest )
    active_reminders.sort(key= get_reminder_id)

    print("ACTIVE REMINDERS")
    for idx, reminder in enumerate(active_reminders,start = 1):
        print(f"{idx}. {reminder['reminder_text']}")
        reminder_status_log[idx] = (reminder['reminder_id'],'active')
    
    return active_reminders

def display_future_reminders(starting_count:int)->list:
    """
    This function will call the function get_future_reminders from data module and display list of reminder
    Parameter : starting_count int , it will continue the count from the active reminder 
    Return 
        list of future reminder 
    """
    global reminder_status_log
    future_reminders = data.get_future_reminders()
    #Sort the order of the reminder id (lowest to highest )
    future_reminders.sort(key=get_reminder_id)

    print("FUTURE REMINDERS")
    for idx, reminder in enumerate(future_reminders,start = starting_count):
        print(f"{idx}. {reminder['reminder_text']}")
        reminder_status_log[idx] = (reminder['reminder_id'],'future')
    
    return future_reminders

def display_past_reminders():
    """
    This function will call the function get_past_reminders from data module and display list of reminder
    Return
        list of past reminder 
    """
    global reminder_status_log
    past_reminders = data.get_past_reminders()
    #Sort the order of the reminder id (lowest to highest )
    past_reminders.sort(key=get_reminder_id)

    print("PAST REMINDERS")
    for idx, reminder in enumerate(past_reminders,start = 1):
        display_idx = -idx
        print(f"{display_idx}. {reminder['reminder_text']}")
        reminder_status_log[display_idx] = (reminder['reminder_id'],'past')

    return past_reminders

def main():
    """
    This is the main function to run the reminder program
    """

    data.load_database('test_data.csv', 'test_active.csv', 'test_dismissed.csv')
    display_active_reminders()

    #Initiate a loop for user's command, the loop will stop when user input quit
    is_user_input_valid = True
    
    while is_user_input_valid:
        user_input = input("> ").strip()

        if user_input == 'quit':
            print("goodbye")
            is_user_input_valid = False

        # CHECK FOR DUMP DATABASE COMMAND
        elif user_input.startswith("dump to "):
            dump_to_text_len = len("dump to ")
            file_path_text = user_input[dump_to_text_len:].strip()
            data.dump_database(file_path_text)
            print(f"{file_path_text} has been written")

        
        #  CHECK FOR DISMISS COMMAND
        elif user_input.startswith("dismiss "):
            dismiss_number = int(user_input.split()[1])
            
            # If the dismiss number is in the combine reminder_status_log, there are 3 cases:
            #user dismiss an active reminder (positive number) -> dismiss
            #dismiss a past reminder (negative number) -> nothing change
            #and user input = 0 or any invalid -> print invalid 
            # If the dismiss number is not in combine reminder_status_log:
            # user input negative number (indicate past reminder) -> nothing change, 
            # user input out of range value -> print invalid
            if dismiss_number in reminder_status_log:
                reminder_id, reminder_status = reminder_status_log[dismiss_number]
                if reminder_status == 'active':
                    data.dismiss_reminder(reminder_id)
                    
                    #Clear the database to refresh the reminder id 
                    reminder_status_log.clear()
                    display_active_reminders()
                    
                # Handle logic when user dismiss a past reminder
                elif reminder_status == 'past':
                    display_active_reminders()
                else:
                    print(f"{dismiss_number} is not a valid item from the menu.")
            else:
                if dismiss_number <0:
                    display_active_reminders()
                else:
                    print(f"{dismiss_number} is not a valid item from the menu.")
        
        # CHECK FOR REMIND ME NOW COMMAND
        elif user_input.startswith("remind me now "):
            reminder_text_len = len("remind me now ")
            reminder_text = user_input[reminder_text_len:].strip()
            data.set_reminder(reminder_text,data.now)
            #Clear the database to refresh the reminder id 
            reminder_status_log.clear()
            display_active_reminders()
        
        # CHECK FOR REMIND AT COMMAND
        elif user_input.startswith("remind at "):
            string_part_extract = user_input.split("'",2)
            reminder_text = string_part_extract[2].strip()
            active_from = datetime.datetime.fromisoformat(string_part_extract[1])
            data.set_reminder(reminder_text, active_from)

            if active_from <= data.now:
                reminder_status_log.clear() #Clear the database to refresh the reminder id 
                display_active_reminders()
        
        # CHECK FOR RENEW COMMAND
        elif user_input.startswith("renew "):
            string_part_extract = user_input.split(" at ",1)

            if len(string_part_extract) == 2:
                reminder_number = int(string_part_extract[0].split()[1])
                
                #If the reminder number is in the combine reminder_status_log:
                #user renew past,active or future reminder -> renew 
                # If the reminder number is not in the combine reminder_status_log:
                #user input negative number -> nothing change
                #user input out of range value -> print invalid
                if reminder_number in reminder_status_log:
                    reminder_id, reminder_status = reminder_status_log[reminder_number]
                    active_from = datetime.datetime.fromisoformat(string_part_extract[1].strip())
    
                    if reminder_status in ['past', 'active', 'future']:
                        data.renew_reminder(reminder_id,active_from)
                        reminder_status_log.clear() #Clear the database to refresh the reminder id 
                        display_active_reminders()
                    else:
                        print(f"{reminder_number} is not a valid item from the menu.")
                else:
                    if reminder_number <0:
                        display_active_reminders()
                    else:
                        print(f"{reminder_number} is not a valid item from the menu.")


        # CHECK FOR FUTURE REMINDER COMMAND
        
        elif user_input.lower() == "future reminders":
            active_reminders = data.get_active_reminders()
            active_reminders.sort(key=get_reminder_id)
            display_future_reminders(len(active_reminders) +1)
            

        # CHECK FOR PAST REMINDER COMMAND

        elif user_input.lower() == "past reminders":
            display_past_reminders()

        # WHEN USER INPUT WRONG , PROMPT TO INPUT AGAIN
        else:
            continue

# WARNING!!! *DO NOT* REMOVE THIS LINE
# THIS ENSURES THAT THE CODE BELLOW ONLY RUNS WHEN YOU HIT THE GREEN `Run` BUTTON, AND NOT THE BLUE `Test` BUTTON
if "__main__" == __name__:
    main()
