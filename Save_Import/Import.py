
from cairo import Path
from enum import Enum

def Boot_process(Functions :list)-> list | str:
    """
    This function will run the boot process of the program and return the data that is loaded from the data.
    json file or the data.csv file in the downloads folder
    
    params
    - Functions = list of functions that are used in the boot process
    returns
    - data = list of data that is loaded from the data.json file or the data.csv file in the downloads folder
    """
    
    data = Boot_loading()
    if type(data) is dict:
        data_construct = Functions["Database_constructor"](pre_packaged_data=data)
    else:
        data_construct = Functions["Database_constructor"]()
    if type(data) is list:

        format = {0:{"Type":str, "Length":[5,5]}
            ,1:{"Type":str, "Length":[5,100]},
            2:{"Type":str, "Length":[5,10],"Formating":"LLDDLXDDLL"},
            3:{"Type":str, "Length":[5,100],"Formating":"LLDDD"},
            4:{"Type":str, "Length":[8,8],"Formating":"DDDDDDDD"},
            5:{"Type":str, "Length":[5,5],"Formating":"DDSDD"},
            6:{"Type":float, "Range":[1,10]}
            }
        # --- record ---
        # - Site_ID = type, Max_length/Min_length, is all digits
        # - Site_Name = type, Min_length, is_alpha
        # - Postcode = type, Max_length/Min_length, is all digits, is in formating e.g. LLXDD (L = letter, D = digit, X = space)
        # - Turbine_ID = type, Max_length/Min_length, is digit or alpha
        # - Date_Reading = type, Max_length/Min_length, formating e.g. YYYY-MM-DD
        # - Time_Reading = type, Max_length/Min_length, formating e.g. HH:MM:SS
        # - Value = type, Max_length/Min_length, is all digits


        
        format_key = [[Functions["format_key_enum"](2).name,"D"],[Functions["format_key_enum"](3).space.name, "X"],[Functions["format_key_enum"](1).String.name,"L"],[Functions["format_key_enum"](4).Special.name,"S"]]
        verification = Functions["Verification"](data, format, format_key, error_handler=loader_error_handler_Main)
        verified_data = verification.verification_process()
        
        return data_construct.data_constructor(verified_data)
    
    return data_construct.data
    

def loading()-> list:
    """
    This function will load the data from the data.json file and return the data that is loaded
    params
    - none
    returns - data = list of data that is loaded from the data.json file
    """
    import json
    from pathlib import Path
    current_directory = Path(__file__).resolve().parent
    parent_directory = current_directory.parent
    target_directory = parent_directory / "Save_Import"


    with open(target_directory / "constructed_data.json", 'r') as file:
        data = json.load(file)
    return data

def Boot_loading()-> list | str | dict | None:
    """
    This function will load the data from the data.json file or the data.csv file in the downloads folder and 
    return the data that is loaded from the data.json file or the data.csv file in the downloads folder
    params
    - none
    returns
    - data = list of data that is loaded from the data.json file or the data.csv file in the downloads folder
    - error message = if the data is not loaded from the data.json file or the data.csv file in the downloads folder
    """
    try:

        return dict(loading())
    except FileNotFoundError:
        loader_error_handler_Main("""File not found in internal storage going to load from downloads folder.""", "FileNotFoundError")
        try:
            data = loading_new()

            return data

        
        except FileNotFoundError:
            loader_error_handler_Main("""File not found in internal storage or downloads folder.
Please ensure the 'data.csv' file is present in Downloads folder.
            """, "FileNotFoundError")

    return None

def loading_new():
    """
    This function will load the data from the data.csv file in the downloads folder 
    and return the data that is loaded from the data.csv file in the downloads folder
    params
    - none
    returns
    - data = list of data that is loaded from the data.csv file in the downloads folder
    """
    import csv
    from pathlib import Path

    file_path = Path.home() / 'Downloads' / 'data.csv'

    with open(file_path, 'r') as file:
        data = csv.reader(file)
        data = list(data)
    return data

def loader_error_handler_Main(Error,Type :str,record : list = None):
    """
    This function will handle the error that is raised when the data is not loaded correctly
    params
    - Error = error message that is raised when the data is not loaded correctly
    - Type = type of error that is raised
    returns
    - none Yet 
    """
    if Type == "FileNotFoundError":
        error_handler(Error=Error)
    if Type == "ValueError":
        error_handler(Error=Error)
        database_record_print(record)
        return error_database_handler()

    # this needs to allow for user input to continue or exit the program for a super function for this handler

def database_record_print(record : list = None):
    """
    This function will print the database record that is being added to the database
    params
    - none
    returns
    - none
    """
    print("Database Record:")
    print("Site_ID, Site_Name, Postcode, Turbine_ID, Date_Reading, Time_Reading, Value")
    print("------------------------------------------------------------")
    print(record)

def error_database_handler():
    """
    This function will handle the error that is raised when the data is not in the correct format
    params
    - none
    returns
    - bool True for conitnue and False for throw"""
    while True:
        Response = input("what would you like to do with the error? (help): ").strip().lower()
        match Response:
            case "help":
                print("This is the help menu for the error handler")
                print("""
        continue formats
        Throw -The data row is not in the correct format and will not be added to the database
        continue - The data row is not in the correct format and will be added to the database as is (may cause issues with the database)
        
        exit format
        exit - The program will exit and the data will not be added to the database
                """)
            case "continue":
                print("The data row is not in the correct format and will be added to the database as is (may cause issues with the database)")
                return True
            case "throw":
                print("The data row is not in the correct format and will not be added to the database")
                return False

            case "exit":
                import sys
                print("The program will exit and the data will not be added to the database")
                sys.exit(0)
                
def error_handler(Error):
    """
    This function will print the error for the error handler
    - Error = error message that is raised when the data is not loaded correctly
    returns
    - none
    """
    print(f"Error loading data: {Error}")
    print()
    

