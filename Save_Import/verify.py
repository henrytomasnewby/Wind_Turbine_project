from enum import Enum

class StringTypes(Enum):
    String = 1
    Digit = 2
    space = 5
    Special = 3
    Other = 4


class Verification:
    """
    This class is used to verify the data that is imported from the csv file
    It will check the data against the format that is provided in the format dictionary
    It will also check the data against the formating key that is provided in the formating key list
    parmas
    - data = list of data to be verified
    - format = dictionary of the format that the data should be in
    - formating_key = list of the formating key that is used to check the data (in formating sub-category)

    external functions
    - verification_process = this function will run the verification process on the data and 
    return the verified data or an error message if the data is not in the correct format
    """

    def __init__(self,data :list=None,format:dict=None,formating_key:list=None, error_handler:callable=None) -> None:
        if data == None:
            return "error verification called with no data"
        if format == None:
            return "error verification called with no format"
        if formating_key == None:
            return "error verification called with no formating key"

        self.data = data
        self.verified_data = []
        self.format = format
        self.error_handler = error_handler

        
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

    def verification_process(self) -> list | str:
        """
        This function will run the verification process on the data and return the verified data
        or an error message if the data is not in the correct format

        params - none

        returns - verified data or error message
        """
        
        for i in range(len(self.data)):
            Continue = True
            for index in range(len(self.data[i])):
                if not Continue:
                    break
                item = self.data[i][index]
                format = self.format[index]
                if self.check_type(item) != format["Type"]:
                    try:
                        item = format["Type"](item)
                    except ValueError:
                        Continue = self.error_handler(f"error: {item} is not of type {format['Type']}", "ValueError", self.data[i])
                        
                try:
                    if self.check_length(item) < format["Length"][0]:
                        Continue = self.error_handler(f"error: {item} is less than min length {format['Length'][0]}", "ValueError", self.data[i])
                        
                    if self.check_length(item) > format["Length"][1]:
                        Continue = self.error_handler(f"error: {item} is greater than max length {format['Length'][1]}", "ValueError", self.data[i])
                        pass
                except Exception as e:
                    pass
                if "Range" in format:
                    if float(format["Range"][0]) >= item > float(format["Range"][1] + 1):
                        Continue = self.error_handler(f"error: {item} is not in the correct range {format['Range']}", "ValueError", self.data[i])
                        
                if "Formating" in format:
                    if not self.Check_Formating(item,format["Formating"]):
                        Continue = self.error_handler(f"error: {item} is not in the correct formating", "ValueError", self.data[i])
                        
                    
                
            if Continue:
                self.verified_data.append(self.data[i])
        return self.verified_data

    def check_type(self, item) -> type:
        """
        This function will check the type of the item and then return it
        parmas 
        - item = item to be checked
        returns - type of the item
        """
        return type(item)

    def check_length(self, item) -> int:
        """
        This function will check the length of the item and then return it
        parmas 
        - item = item to be checked
        returns - length of the item
        """
        return len(item)

    def check_string_contence(self, item: str) -> StringTypes:
        """
        This function will check the content of the string and return the type of the string (String, Digit, space, Special)

        params
        - item = string to be checked
        return Type of the string (String, Digit, space, Special)
        """
        if item.isalpha():
            return StringTypes.String.name
        elif item.isdigit():
            return StringTypes.Digit.name
        elif item.isspace():
            return StringTypes.space.name
        
        return StringTypes.Special.name
    
    def Check_Formating_char(self, char : str, formating : list) -> str | None:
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

    def Check_Formating(self, item : str,formating:list) -> bool | None:
        """
        This is check for formating of data
        params
        - item = string of the character you are checking
        - formating = list from the formating dictionary
        returns
        - True if the item is formatted correctly
        - False if the item is not formatted correctly
        """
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
    






