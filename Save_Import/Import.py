
from cairo import Path
from ..DataStructure.DataBuild import Data_constructor

def Boot_process(Data_constructor_function):
    data = Boot_loading()
    if type(data) is list:
        
        Data_constructor_function(data)
        

def loading():
    import json
    
    with open('data.json', 'r') as file:
        data = json.load(file)
    return data

def Boot_loading():
    try:
        return loading()
    except FileNotFoundError:
        loader_error_handler("""File not found in internal storage going to load from downloads folder.""")
        try:
            data = loading_new()

            return data

        
        except FileNotFoundError:
            loader_error_handler("""File not found in internal storage or downloads folder.
Please ensure the data csv is present in Downloads folder.
            """)

    return None

def loading_new():
    import csv
    from pathlib import Path

    file_path = Path.home() / 'Downloads' / 'data.csv'

    with open(file_path, 'r') as file:
        data = csv.reader(file)
    return data

def loader_error_handler(Error):
    print(f"Error loading data: {Error}")
    print()

loaded_data = Boot_loading()