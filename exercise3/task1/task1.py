import geo_features as gf


def load_geo_features(filename:str)->tuple:
    """
    This function will take a file name str path and return a map size and features dictionary 
    Parameter : filename path string
    Return a tuple of (map size ,features_dict dictionary of feature in the file name)
    """
    #Initate an empty dict to store all the geo features 
    features_dict = {}
    #Proccesing the geo feature file
    with open(filename,'r') as fileref:
        lines = fileref.readlines()

        # Get the overal number of rows and cols
        first_line = lines[0].strip()
        first_line_parts = first_line.split(',')
        show_map_size = gf.Size(height = int(first_line_parts[0]), width = int(first_line_parts[1]) )

        #This will loop through each line for each geo feature 
        for line in lines[1:]:
            value = line.strip()
            if not value:
                continue
            
            #Process the get the coordinate and name of the geo feature 
            line_parts = value.split(',')
            y_coordinate = int(line_parts[0])
            x_coordinate = int(line_parts[1])
            feature_type = line_parts[2]
            name = line_parts[3]
            measurement = int(line_parts[4])

            #Create location object 
            location = gf.Location(Y=y_coordinate,X=x_coordinate)

            #Get the feature object according to the feature_type
            if feature_type == 'mountain':
                feature = gf.Mountain(location,name,measurement)
            elif feature_type == 'lake':
                feature = gf.Lake(location,name,measurement)
            elif feature_type == 'crater':
                feature = gf.Crater(location,name,measurement)

            #Store in the dict key is (y,x)coordinate value is the geo feature line 
            features_dict[(y_coordinate,x_coordinate)] = feature    
    
    return show_map_size,features_dict

def show_map(show_map_size,features_dict:dict):
    """
    This function will display the map withe geo feature 
    Parameter : show_map_size size object 
    features_dict dictionary of feature to display -> then print out as a map 
    """

    #Create a map skeleton with "."
    map_grid = [['.' for _ in range(show_map_size.width)] for _ in range(show_map_size.height)]

    #This will loop through the coordinate (y,x) for each feature and mark m for mountain , l for lake and c for crater
    for (y,x),feature in features_dict.items():
        if isinstance(feature, gf.Mountain):
            map_grid[y][x] = 'm' #mountain
        elif isinstance(feature, gf.Lake):
            map_grid[y][x] = 'l' #lake
        elif isinstance(feature, gf.Crater):
            map_grid[y][x] = 'c' #crater
    
    #Print the map 
    for row in map_grid:
        print(''.join(row))

def show_info(y:int,x:int,features_dict:dict)->str:
    """
    This function will show information about a feature with specific given coordinate (y,x)
    Parameter : y,x int row and col coordiate 
    features_dict dictionary of all features 
    Return : str information about the feature 
    """
    #Check if the y,x coordinate is in the features_dict -> return value accordingly from features_dict
    if (y,x) in features_dict:
        feature = features_dict[(y,x)]
        #Check the 3 instances : mountain , lake and crater -> return its information
        if isinstance(feature, gf.Mountain):
            return f"mountain {feature.name}, height {feature.get_height()}"
        elif isinstance(feature,gf.Lake):
            return f"lake {feature.name}, depth {feature.get_depth()}"
        elif isinstance(feature, gf.Crater):
            return f"crater {feature.name}, perimeter {feature.get_perimeter()}"
    # Return no information for invalid location
    return "no information found"

def main():
    """
    Main function to excute user command
    User command :
    quit -> exit 
    show map -> display the map with the geo feature
    info y x -> show detail about the feature at (y,x) coordinate
    """
    #Load the geo feaures information and map size 
    show_map_size, features_dict = load_geo_features('geo_features.txt')    
    #Initiate a is_user_input_valid variable to check for user valid user command ans start a command loop
    is_user_input_valid = True

    while is_user_input_valid:
        user_input = input("> ")

        #User input quit -> print goodbye-> end loop
        if user_input == "quit":
            print("goodbye")
            is_user_input_valid = False
        
        #User input show map -> display map 
        elif user_input == "show map":
            show_map(show_map_size,features_dict)
        
        #User input info -> show geo feature info
        elif user_input.startswith("info "):
            user_input_part = user_input.split()
            y = int(user_input_part[1])
            x = int(user_input_part[2])
            print(show_info(y,x,features_dict))

        #Invalid command -> No information found 
        else:
            print("no information found")

if __name__ == "__main__":
    main()


