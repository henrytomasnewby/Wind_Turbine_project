
commands = [
    ["exit", "Quit the interface"],
    ["help", "Show this help message"],
    ["search", "Search for a site or turbine by ID or name"],
    ["back", "Return to the main interface"],
    ["most", "Show the most power in the site or record in turbine"],
    ["least", "Show the least power in the site or record in turbine"],
    ["average", "Show the average power in the site or record in turbine"]
]

class Interface:
    def __init__(self, data_loaded):
        """
        Initializes the interface with the provided data.
        """
        self.data = data_loaded

    def print_function(self,print_data: str)->None:
        """
        Prints the provided data to the console.
        params - print_data (str): The data to be printed.
        returns - None
        """
        print(print_data)

    def interface_loop_outer(self):
        """
        Starts the interface loop, allowing the user to interact with the data.
        params - None
        returns - None
        """
        while True:
            user_input = input("Enter a site or turbine (or 'exit' to quit): ")
            if user_input == commands[0][0]:
                print("Exiting the interface.")
                break
            elif user_input == commands[1][0]:
                print("Available commands:")
                for cmd, description in commands[0:2]:
                    print(f"- '{cmd}': {description}")
            else:
                found_data =self.search(user_input)
                self.interface_loop_inner(found_data)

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
            self.print_function(f"Found site: {search_site}")
            return search_site
        elif type(search_site_name) is not str:
            self.print_function(f"Found site by name: {search_site_name}")
            return search_site_name
        else:
            
            if type(search_turbine) is not str:
                self.print_function(f"Found turbine: {search_turbine}")
                return search_turbine
            else:
                self.print_function(f"No results found for: {search_term}")

            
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
                
                return data[site_id]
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
                
                return site_data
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
                    return site["Turbines"][turbine_id]
            return f"Turbine with ID {turbine_id} not found."

    def interface_loop_inner(self, found_data):
        """
        Starts the inner interface loop, allowing the user to interact with the data.
        params - found_data: The data found by the search function.
        returns - None
        """
        while True:
            user_input = input("Enter a command (or 'back' to return): ")
            if user_input == commands[2][0]:
                print("Returning to the main interface.")
                break
            elif user_input == commands[1][0]:
                print("Available commands:")
                print(f"- '{commands[2][0]}': {commands[2][1]}")
                print(f"- '{commands[1][0]}': {commands[1][1]}")
                for cmd, description in commands[1] + commands[3:6]:
                    print(f"- '{cmd}': {description}")
            elif user_input == commands[4][0]:
                pass
            else:
                self.print_function(f"Command '{user_input}' not recognized. Please try again.")

    def most_power(self, data):
        """
        Finds the record with the most power in the provided data.
        params - data: The data to search through.
        returns - The record with the most power.
        """
        # Implement logic to find the record with the most power
        max_power_record = None
        max_power_value = float('-inf')
        for record in data:
            if record["Value"] > max_power_value:
                max_power_value = record["Value"]
                max_power_record = record
        return max_power_record