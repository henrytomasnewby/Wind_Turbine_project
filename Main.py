# Main

from Save_Import import Import,verify
from DataStructure.DataBuild import *


function_dict = {"Database_constructor":Dataconstruct, "Verification":verify.Verification, "format_key_enum":verify.StringTypes}

loaded_data = Import.Boot_process([function_dict["Database_constructor"], function_dict["Verification"], function_dict["format_key_enum"]])

print(loaded_data)

# this is a tes

