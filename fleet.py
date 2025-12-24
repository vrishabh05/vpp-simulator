from home import Home  # This line imports the Home class from home.py

class VPPFleet:
    """Manages a group of homes (a Virtual Power Plant)."""
    
    def __init__(self, num_homes):
        """Create a fleet with num_homes homes."""
        self.homes = []  # Create an empty list to hold homes
        
        # Create each home and add it to the list
        for i in range(num_homes):
            # Create a new home
            home = Home(
                home_id=i,
                solar_capacity_kw=10,  # All homes have 10 kW solar
                battery_capacity_kwh=15  # All homes have 15 kWh battery
            )
            self.homes.append(home)  # Add the home to the list
        
        print(f"Created a fleet of {len(self.homes)} homes")
    
    def charge_all(self, amount_kwh):
        """Charge all homes in the fleet at the same time."""
        for home in self.homes:  # Go through each home
            home.charge_battery(amount_kwh)  # Charge it
    
    def discharge_all(self, amount_kwh):
        """Discharge all homes in the fleet at the same time."""
        for home in self.homes:  # Go through each home
            home.discharge_battery(amount_kwh)  # Discharge it
    
    def get_fleet_soc(self):
        """Return the average battery level of all homes."""
        total_soc = sum(home.soc_pct for home in self.homes)  # Add up all battery levels
        avg_soc = total_soc / len(self.homes)  # Divide by number of homes
        return avg_soc  # Return the average


# Test the fleet
if __name__ == "__main__":
    # Create a fleet with 5 homes
    fleet = VPPFleet(num_homes=5)
    
    # Check the average battery before charging
    print(f"Fleet average SOC before: {fleet.get_fleet_soc():.1%}")
    
    # Charge all homes by 3 kWh
    fleet.charge_all(3)
    
    # Check the average battery after charging
    print(f"Fleet average SOC after charging: {fleet.get_fleet_soc():.1%}")