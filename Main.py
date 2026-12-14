# Main

from Save_Import import Import,verify,Save
from DataStructure.DataBuild import *
from Interface import Interface_Main as Interface
from Analysis import Analysation




if __name__ == "__main__":
    # loading
    function_dict = {"Database_constructor":Dataconstruct, "Verification":verify.Verification, "format_key_enum":verify.StringTypes}
    data = Import.Boot_process(function_dict)


    # running the searching and analysation system
    interface_ob = Interface.Interface(Analysation,data)
    interface_ob.interface_loop_outer()

    # saving the data to a report
    Save.saveing_analysation_name(interface_ob.history)
    
#

#loaded_data = Import.Boot_process([function_dict["Database_constructor"], function_dict["Verification"], function_dict["format_key_enum"]])

# interface = Interface.Interface(loaded_data)
# interface.interface_loop_outer()



