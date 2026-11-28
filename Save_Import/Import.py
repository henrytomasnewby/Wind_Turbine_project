
from cairo import Path
from enum import Enum

def Boot_process(Functions):
    data = Boot_loading()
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


        
        format_key = [[Functions[2](2).name,"D"],[Functions[2](3).space.name, "X"],[Functions[2](1).String.name,"L"],[Functions[2](4).Special.name,"S"]]
        verification = Functions[1](data, format, format_key)
        verified_data = verification.verification_process()
        return Functions[0](verified_data)
    return data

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
        data = list(data)
    return data

def loader_error_handler(Error):
    print(f"Error loading data: {Error}")
    print()

