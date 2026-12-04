# Main

from Save_Import import Import,verify
from DataStructure.DataBuild import *
from Interface import Interface_Main as Interface

function_dict = {"Database_constructor":Dataconstruct, "Verification":verify.Verification, "format_key_enum":verify.StringTypes}

loaded_data = Import.Boot_process([function_dict["Database_constructor"], function_dict["Verification"], function_dict["format_key_enum"]])


interface = Interface.Interface(loaded_data)
interface.interface_loop_outer()

# this is a test
