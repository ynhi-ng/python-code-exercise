"""------------------------------------------------------------------------------------------------
REMINDER PROGRAM
This reminder program will import data module to load data and prompt user to input command and 
display result accordingly to command.
There will be functions to display active, past, future and reminders depending on user's command
------------------------------------------------------------------------------------------------"""

import data
import datetime


def get_reminder_id(reminder:dict)->int:
    """
    This function will get all the reminder id from corresponding dictionary
        Parameter : reminder : dictionary of reminder 
    Return 
        reminder_id : int 
    """
    return reminder['reminder_id']

def display_active_reminders()->list:
    """
    This function will call the function get_active_reminders from data module and display list of reminder
    Return : list of active reminder 
    """
    active_reminders = data.get_active_reminders()
    
    #Sort the order of the reminder id (lowest to highest )
    active_reminders.sort(key= get_reminder_id)

    print("ACTIVE REMINDERS")

    #Iterate through active_reminders to get the index display number(start with 1) and its reminder text
    for idx, reminder in enumerate(active_reminders,start = 1):
        print(f"{idx}. {reminder['reminder_text']}")
    return active_reminders

def display_future_reminders(starting_count:int)->list:
    """
    This function will call the function get_future_reminders from data module and display list of reminder
    Parameter
        starting_count int , it will continue the count from the active reminder 
    Return 
        list of future reminder 
    """
    future_reminders = data.get_future_reminders()
    
    #Sort the order of the reminder id (lowest to highest )
    future_reminders.sort(key=get_reminder_id)

    print("FUTURE REMINDERS")

    #Iterate through active_reminders to get the index display number(continue from the current active reminder) and its reminder text
    for idx, reminder in enumerate(future_reminders,start = starting_count):
        print(f"{idx}. {reminder['reminder_text']}")
    return future_reminders

def display_past_reminders()->list:
    """
    This function will call the function get_past_reminders from data module and display list of reminder
    Return
        list of past reminder 
    """
    past_reminders = data.get_past_reminders()
    
    #Sort the order of the reminder id (lowest to highest )
    past_reminders.sort(key=get_reminder_id)

    print("PAST REMINDERS")

    #Iterate through active_reminders to get the index display number(start from 1 but display -1) and its reminder text
    for idx, reminder in enumerate(past_reminders,start = 1):
        print(f"{-idx}. {reminder['reminder_text']}")
    return past_reminders

def main():
    "This is the main function for the reminder program"
    
    #Load the database from csv filepath
    data.load_database('test_data.csv')
    
    #Display active reminders
    active_reminders = display_active_reminders()

    #Initiate a loop for user's command, the loop will stop when user input quit
    
    is_user_input_valid = True

    while is_user_input_valid:
        user_input = input("> ").strip()
        
        if user_input == 'quit':
            print("goodbye")
            is_user_input_valid = False
        
        
        #CHECK FOR DISMISS COMMAND
        elif user_input.startswith("dismiss "):
            
            #store the user input dismiss in dismiss_number
            dismiss_number = int(user_input.split()[1])

            # Checking user input for dismiss command

            #user dismiss an active reminder ( positive value)
            if dismiss_number > 0:
                idx = dismiss_number -1 #this logic is to get back the index in the list
                
                # check whether the dismiss is valid -> if it's valid, call dismiss function, dismiss successfully
                if 0 <= idx < len(active_reminders):
                    reminder_id = active_reminders[idx]['reminder_id']
                    data.dismiss_reminder(reminder_id)
                    active_reminders = display_active_reminders()
                
                #user dismiss an invalid reminder -> print invalid
                else:
                    print(f"{dismiss_number} is not a valid item from the menu.")
            
            #user dismiss a past reminder -> nothing would change
            elif dismiss_number <0:
                display_active_reminders()
            
            #else,user input 0 -> print invalid 
            else:
                print(f"{dismiss_number} is not a valid item from the menu.")

        #CHECK FOR REMIND ME NOW COMMAND 
        elif user_input.startswith("remind me now "):
            
            #Initiate a variable to calculate "reminder me now " string length
            reminder_text_len = len("remind me now ")
            
            #Strip the string to get the reminder text input
            reminder_text = user_input[reminder_text_len:].strip()
            
            #Set the timestamp to now
            data.set_reminder(reminder_text, data.now)
            
            #Display active reminder
            active_reminders = display_active_reminders()


        #CHECK FOR REMIND AT COMMAND
        elif user_input.startswith("remind at "):

            #Split the part for : time and reminder text
            string_part_extract = user_input.split("'",2)
            
            #Assign the text to reminder_text variable and strip to remove white space
            reminder_text = string_part_extract[2].strip()
            
            #Assign the time to active_from variable and convert into datetime format
            active_from = datetime.datetime.fromisoformat(string_part_extract[1])
            
            #Set the timestamp to active_from
            data.set_reminder(reminder_text, active_from)

            #If the active_from timestamp is less than now, only display active reminder
            if active_from <= data.now:
                active_reminders = display_active_reminders()

        #CHECK FOR FUTURE REMINDER COMMAND
        elif user_input.lower() == "future reminders":
            
            #Get the last active reminder index in active_reminders and display future reminder with the continuous display number
            last_active_reminder_idx = len(active_reminders)
            display_future_reminders(last_active_reminder_idx +1)
            continue

        #CHECK FOR PAST REMINDER COMMAND
        if user_input.lower() == "past reminders":
            
            #Call display past reminder function
            display_past_reminders()
            continue



# WARNING!!! *DO NOT* REMOVE THIS LINE
# THIS ENSURES THAT THE CODE BELLOW ONLY RUNS WHEN YOU HIT THE GREEN `Run` BUTTON, AND NOT THE BLUE `Test` BUTTON
if "__main__" == __name__:
    main()
