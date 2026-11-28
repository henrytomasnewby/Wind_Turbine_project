from enum import Enum

class StringTypes(Enum):
    String = 1
    Digit = 2
    space = 5
    Special = 3
    Other = 4


class Verification:
    def __init__(self,data :list=None,format:dict=None,formating_key:list=None):
        if data == None:
            return "error verification called with no data"
        if format == None:
            return "error verification called with no format"
        if formating_key == None:
            return "error verification called with no formating key"

        self.data = data
        self.verified_data = []
        self.format = format
        
        # --- record ---
        # - Site_ID = type, Max_length/Min_length, is all digits
        # - Site_Name = type, Min_length, is_alpha
        # - Postcode = type, Max_length/Min_length, is all digits, is in formating e.g. LLXDD (L = letter, D = digit, X = space, S = special character)
        # - Turbine_ID = type, Max_length/Min_length, is digit or alpha
        # - Date_Reading = type, Max_length/Min_length, formating e.g. YYYY-MM-DD
        # - Time_Reading = type, Max_length/Min_length, formating e.g. HH:MM:SS
        # - Value = type, Max_length/Min_length, is all digits
        
        self.formating_key = formating_key
        # formating_key = [[Type , value],[digit, D]]
        # formating = [D,D,X,L,L]

    def verification_process(self):

        for i in range(len(self.data)):
            for index in range(len(self.data[i])):
                item = self.data[i][index]
                format = self.format[index]
                if self.check_type(item) != format["Type"]:
                    try:
                        item = format["Type"](item)
                    except ValueError:
                        return f"error: {item} is not of type {format['Type']}"
                try:
                    if self.check_length(item) < format["Length"][0]:
                        return f"error: {item} is less than min length {format['Length'][0]}"
                    if self.check_length(item) > format["Length"][1]:
                        return f"error: {item} is greater than max length {format['Length'][1]}"
                except Exception as e:
                    pass
                if "Range" in format:
                    if float(format["Range"][0]) >= item > float(format["Range"][1] + 1):
                        return f"error: {item} is not in the correct range {format['Range']}"
                if "Formating" in format:
                    if not self.Check_Formating(item,format["Formating"]):
                        return f"error: {item} is not in the correct formating"

            self.verified_data.append(self.data[i])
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
        elif item.isspace():
            return StringTypes.space.name
        
        return StringTypes.Special.name
    
    def Check_Formating_char(self, char : str, formating : list):
        """
        This is check for formating of data
        params
        - char = string of the character you are checking
        - formating = list from the formating dictionary

        returns
        - format type
        - None
        """
        for Type, value in formating:
            if Type == self.check_string_contence(char):
                return value
        return None

    def Check_Formating(self, item : str,formating:list):
        for index in range(len(item)):
            char = item[index]
            format_type = self.Check_Formating_char(char, self.formating_key)
            if format_type is None:
                return None
            if format_type == formating[index]:
                pass
            else:
                return False
        return True
    






