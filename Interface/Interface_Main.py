

commands = [
    ["Exit", "Quit the interface"],
    ["Help", "Show this help message"],
    ["Search", "Search for a site or turbine by ID or name"],
    ["Back", "Return to the main interface"],
    ["Most", "Show the most power in the site (average) or record in turbine"],
    ["Least", "Show the least power in the site (average) or record in turbine"],
    ["Average", "Show the average power in the site (average) or turbine (average)"],
    ["Sites", "prints the names of all sites"]
]

class Interface:
    def __init__(self, analysis, data_loaded):
        """
        Initializes the interface with the provided data.
        """
        self.data = data_loaded
        self.data_analysis = analysis
        self.history = f""""""

    def print_function(self,print_data: str)->None:
        """
        Prints the provided data to the console.
        params - print_data (str): The data to be printed.
        returns - None
        """
        print(print_data)

    def print_function_Hist(self, print_data: str) -> None:
        """
        Prints the provided data to the console and adds it to the history.
        params - print_data (str): The data to be printed and added to history.
        returns - None
        """
        self.print_function(print_data)
        self.history += print_data

    def interface_loop_outer(self):
        """
        Starts the interface loop, allowing the user to interact with the data.
        params - None
        returns - None
        """
        while True:
            user_input = input("Enter a site or turbine (or 'exit' to quit): ")
            comand = user_input.capitalize()
            if comand == commands[0][0]:
                print("Exiting the interface.")
                break
            elif comand == commands[1][0]:
                print("Available commands:")
                for item in commands[0:2]+commands[7:8]:
                    cmd, description = item
                    print(f"- '{cmd}': {description}")
            elif comand == commands[7][0]:
                self.print_function("Sites:")
                for site_id in self.data:
                    self.print_function(f"  - {site_id}")
            else:
                found_data = self.search(user_input)
                if type(found_data) is not str:
                    self.interface_loop_inner(found_data)
                else:
                    self.print_function(f"{found_data} or the input is an invalid command. Please try again. help for a list of commands.")

    def search(self, search_term: str):
        """
        Searches for the provided term in the data.
        params - search_term (str): The term to search for.
        returns - None
        """
        # Implement search logic here
        search_site = self.search_site_ID(search_term)
        search_site_name = self.search_site_name(search_term)
        search_turbine = self.search_turbine(search_term)
        if type(search_site) is not str:
            internal_data = search_site[list(search_site.keys())[0]]
            data = f"""
            Found site by name: {internal_data["Site Name"]}
            Site has Postcode of: {internal_data["Postcode"]}
            """
            
            for key in list(internal_data["Turbines"].keys()):
                if key != "Site Name" and key != "Postcode":
                    data += f"{key}\n"
            
            self.print_function_Hist(data)

            return search_site
        elif type(search_site_name) is not str:
            internal_data = search_site_name[list(search_site_name.keys())[0]]
            data = f"""
Found site by name: {internal_data["Site Name"]}
Site has Postcode of: {internal_data["Postcode"]}
"""
            
            for key in list(internal_data["Turbines"].keys()):
                
                data += f"{key}\n"

            self.print_function_Hist(data)

            return search_site_name
        
        else:
            
            if type(search_turbine) is not str:
                internal_data = search_turbine[list(search_turbine.keys())[0]]["Records"]
                data = f"""
Found turbine: {list(search_turbine.keys())[0]}
Number of records :{len(internal_data)}
"""

                self.print_function_Hist(data)
                return search_turbine
            else:
                return f"No results found for: {search_term}"

            
    def search_site_ID(self, site_id: str):
        """
        Searches for a site by its ID.
        params - site_id (str): The ID of the site to search for.
        returns - The site data if found, otherwise None.
        """
        # Implement site search logic here
        data = self.data
        while True:
            if site_id in data:
                Data = data[site_id]
                return {site_id: Data}
            else:
                return f"Site with ID {site_id} not found."
            
    def search_site_name(self, site_name: str):
        """
        Searches for a site by its name.
        params - site_name (str): The name of the site to search for.
        returns - The site data if found, otherwise None.
        """
        # Implement site search logic here
        data = self.data
        for site_id, site_data in data.items():
            if site_data.get("Site Name") == site_name:
                
                return {site_id:site_data}
        return f"Site with name {site_name} not found."

    def search_turbine(self, turbine_id: str):
        """
        Searches for a turbine by its ID.
        params - turbine_id (str): The ID of the turbine to search for.
        returns - The turbine data if found, otherwise None.
        """
        # Implement turbine search logic here
        data = self.data
        while True:
            for site in data.values():
                if turbine_id in site["Turbines"]:
                    Data = site["Turbines"][turbine_id]
                    return {turbine_id: Data}
            return f"Turbine with ID {turbine_id} not found."

    def interface_loop_inner(self, found_data):
        """
        Starts the inner interface loop, allowing the user to interact with the data.
        params - found_data: The data found by the search function.
        returns - None
        """
        while True:
            user_input = input("Enter a command (or 'back' to return): ")
            command = user_input.capitalize()
            if command == commands[3][0]:
                print("Returning to the main interface.")
                break
            elif command == commands[1][0]:
                print("Available commands:")
                local_commands = [commands[1]] + commands[3:6]
                # I have added [] around commands[1] to make it a list so that it can be concatenated with the other commands
                # only tempory need to come up with a better way to do this
                for item in local_commands:
                    cmd, description = item
                    print(f"- '{cmd}': {description}")
            elif command == commands[4][0]:
                # this is most power
                
                data_keys = list(found_data.keys())
                data = found_data[data_keys[0]]
                if "Turbines" in data:
                    analysis_result = self.data_analysis.Site_Most_Power(data)
                    self.print_function_Hist(f"Most power generated on average by turbine ID: {analysis_result[0]} with average power: {analysis_result[1]}\n")
                elif "Records" in data:
                    analysis_result = self.data_analysis.Turbine_Most_Power(data)
                    data = f"Most power generated by turbine: {analysis_result[1]} on the date of {analysis_result[0]}\n"
                    self.print_function_Hist(data)
                else:
                    self.print_function(f"Data structure not recognized for most power analysis.\n")
            elif command == commands[5][0]:
                #this is least power
                data_keys = list(found_data.keys())
                data = found_data[data_keys[0]]
                if "Turbines" in data:
                    analysis_result = self.data_analysis.Site_Least_Power(data)
                    self.print_function_Hist(f"Least power generated on average by turbine ID: {analysis_result[0]} with average power: {analysis_result[1]}\n")
                elif "Records" in data:
                    analysis_result = self.data_analysis.Turbine_Least_Power(data)
                    self.print_function_Hist(f"Least power generated by turbine: {analysis_result[1]} on the date {analysis_result[0]}\n")
                else:
                    self.print_function(f"Data structure not recognized for least power analysis.")

            elif command == commands[6][0]:
                # this is average power
                data_keys = list(found_data.keys())
                data = found_data[data_keys[0]]
                if "Turbines" in data:
                    analysis_result = self.data_analysis.Site_average_Power(data)
                    self.print_function_Hist(f"Average power generated on average by all turbines: {analysis_result}")
                elif "Records" in data:
                    analysis_result = self.data_analysis.Turbine_average_Power(data)
                    self.print_function_Hist(f"Average power generated by turbine: {analysis_result}")
                else:
                    self.print_function(f"Data structure not recognized for average power analysis.")
            else:
                self.print_function(f"Command '{user_input}' not recognized. Please try again. 'help' for a list of commands.")



class Interface_harness:
    """
    This class is a harness for the Interface class, allowing for testing and demonstration.
    """
    def __init__(self, analysis):
        self.interface = Interface(analysis=analysis ,data_loaded={'66808': {'Site Name': 'Windy Heights', 'Postcode': 'QX65Q 20YO', 'Turbines': {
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
                '20230918': {'Time': '05:00', 'Value': 3.42}}}
            }}})

    def run_from_outer(self):
        """
        Runs the outer interface loop.
        params - None
        returns - None
        """
        self.interface.interface_loop_outer()

    def run_from_inner(self, found_data):
        """
        Runs the inner interface loop with the provided found data.
        params - found_data: The data found by the search function.
        returns - None
        """
        self.interface.interface_loop_inner(found_data)


