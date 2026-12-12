# Main

from Save_Import import Import,verify,Save
from DataStructure.DataBuild import *
from Interface import Interface_Main as Interface
from Analysis import Analysation




if __name__ == "__main__":
    found_data = {'66808': {'Site Name': 'Windy Heights', 'Postcode': 'QX65Q 20YO', 'Turbines': {
        'NC383': {'Records': {
            '20230504': {'Time': '11:00', 'Value': 3.22}, 
            '20230306': {'Time': '06:30', 'Value': 4.74}, 
            '20230324': {'Time': '22:30', 'Value': 2.24}, 
            '20230424': {'Time': '03:00', 'Value': 2.21}}}, 
        'AB233': {'Records': {
            '20231026': {'Time': '22:30', 'Value': 2.09}, 
            '20230701': {'Time': '01:00', 'Value': 3.96}, 
            '20230919': {'Time': '19:30', 'Value': 2.99}, 
            '20230614': {'Time': '06:00', 'Value': 3.84}}}, 
        'JG593': {'Records': {
            '20230914': {'Time': '21:00', 'Value': 3.06}, 
            '20230223': {'Time': '15:00', 'Value': 1.3}, 
            '20231113': {'Time': '18:00', 'Value': 3.62}, 
            '20230918': {'Time': '05:00', 'Value': 3.42}}}}}}
    interface_harness = Interface.Interface_harness(Analysation)
    interface_harness.run_from_outer()
#function_dict = {"Database_constructor":Dataconstruct, "Verification":verify.Verification, "format_key_enum":verify.StringTypes}

#loaded_data = Import.Boot_process([function_dict["Database_constructor"], function_dict["Verification"], function_dict["format_key_enum"]])




# interface = Interface.Interface(loaded_data)
# interface.interface_loop_outer()

Save.saveing_analysation_name(interface_harness.interface.history)


