
import json


class Dataconstruct:
    """
    Dataconstruct holds the datastructure and also builds/imports it at the beginning of the program running 

    params none

    returns none
    """
    def __init__(self):
        self.data = {}
        self.file_path = None
        
    def json_import(self, file_path:str="constructed_data.json"):
        """
        Imports data from a JSON file and initializes the data structure.

        params
        - file_path = the path to the JSON file containing the data

        returns
        - none
        """
        with open(file_path, "r") as f:
            self.data = json.load(f)

    def prepackaged_data(self) -> str:
        """
        Initializes the data structure with prepackaged data from given json, should only
        change filepath if completely certian that data is verified as it skips verifcation
        params
        - none

        returns
        - string for status
        """
        try:
            if self.file_path is not None:
                data = self.json_import(self.file_path)
            else:
                data = self.json_import()
            self.data = data
            return "Prepackaged data initialized successfully"
        except Exception as e:
            return f"Error initializing prepackaged data: {e}"
        # I don't expect many errors here as the packages location is already known


    def data_constructor(self, data:list=None) -> str:
        if data is None:
            return f"error: No data provided"
        """
        data constructor is a system which builds the datastructure for the dataconstruct.

        params
        - data = the list of data records to construct

        reutrns
        - a status message indicating the data construction status
        """

        # Placeholder for the actual data construction logic
        for record in data:
            if record[0] not in list(self.data.keys()):
                self.site_constructor(record=record)
            elif record[3] not in list(self.data[record[0]]["Turbines"].keys()):
                self.turbine_constructor(record=record)
            else:
                self.records(record=record)
        with open("constructed_data.json", "w") as f:
            json.dump(self.data, f)
        return f"Data constructed successfully and saved to system"

    def site_constructor(self,record:list):
        """
        site_constructor is a system which builds the site structure for the dataconstruct.

        params
        - record = a list containing the site information

        returns
        - none
        """
        site_id = record[0]  # Assuming the first element is a unique identifier
        
        self.data.update({site_id:{"Site Name":record[1],"Postcode":record[2],"Turbines":{}}})
        self.turbine_constructor(record)

    def turbine_constructor(self, record:list):
        """
        Turbine constructor creates the turbines for the sites in the datastructure

        params
        - current record
        
        """
        turbine = record[3]
        self.data[record[0]]["Turbines"].update({turbine:{"Records":{}}})
        self.records(record)

    def records(self, record:list):
        """
        Records constructor creates the records for the turbines in the datastructure

        params
        - current record

        """
        self.data[record[0]]["Turbines"][record[3]]["Records"].update({record[4]:{"Time":record[5],"Value":record[6]}})

        

    
