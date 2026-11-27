from enum import Enum

class StringTypes(Enum):
    String = 1
    Digit = 2
    Special = 3
    Other = 4


class Verification:
    def __init__(self,data :list=None,format:dict=None):
        if data == None:
            return "error verification called with no data"
        if format == None:
            return "error verification called with no format"

        self.data = data
        self.verified_data = []
        self.format = format
        # --- record ---
        # - Site_ID = type, Max_length/Min_length, is all digits
        # - Site_Name = type, Min_length, is_alpha
        # - Postcode = type, Max_length/Min_length, is all digits, is in formating e.g. LLXDD (L = letter, D = digit, X = space)
        # - Turbine_ID = type, Max_length/Min_length, is digit or alpha
        # - Date_Reading = type, Max_length/Min_length, formating e.g. YYYY-MM-DD
        # - Time_Reading = type, Max_length/Min_length, formating e.g. HH:MM:SS
        # - Value = type, Max_length/Min_length, is all digits

        # formating = [[Type , value],[digit, D]]

    def verification_process(self):
        for i in range(len(self.data)):
           for index, item in self.data[i]:
               pass
        return self.verified_data

    def check_type(self, item):
        return type(item)

    def check_length(self, item):
        return len(item)

    def check_string_contence(self, item: str):
        if item.isalpha():
            return StringTypes.String.name
        elif item.isdigit():
            return StringTypes.Digit.name
        return StringTypes.Other.name
    
    def Check_Formating(self, item : str, formating : list):
        """
        This is check for formating of data
        params
        - item = string of the item you are checking
        - formating = list from the formating dictionary
        """
        for Type, value in formating.items():
            if Type == self.check_string_contence(item):
                return value
        return None