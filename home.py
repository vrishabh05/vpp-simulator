# This is a comment (it explains the code but doesn't run)
# We're creating a class called "Home" that represents a house with solar and a battery

class Home:
    """This represents one home with solar panels and a battery."""
    
    def __init__(self, home_id, solar_capacity_kw, battery_capacity_kwh):
        """Set up a home with these properties."""
        self.home_id = home_id  # Every home gets a number (1, 2, 3, etc.)
        self.solar_capacity_kw = solar_capacity_kw  # How much solar the home has (in kW)
        self.battery_capacity_kwh = battery_capacity_kwh  # How much battery storage (in kWh)
        self.soc_kwh = battery_capacity_kwh * 0.5  # Start at 50% charged
        self.soc_pct = 0.5  # That's 50%
    
    def charge_battery(self, amount_kwh):
        """Add energy to the battery."""
        self.soc_kwh = min(self.soc_kwh + amount_kwh, self.battery_capacity_kwh)
        self.soc_pct = self.soc_kwh / self.battery_capacity_kwh
        print(f"Home {self.home_id}: Battery now at {self.soc_pct:.1%}")
    
    def discharge_battery(self, amount_kwh):
        """Remove energy from the battery."""
        self.soc_kwh = max(self.soc_kwh - amount_kwh, 0)
        self.soc_pct = self.soc_kwh / self.battery_capacity_kwh
        print(f"Home {self.home_id}: Battery now at {self.soc_pct:.1%}")
    
    def get_status(self):
        """Return the home's current status."""
        return {
            'home_id': self.home_id,
            'battery_soc': self.soc_pct,
            'battery_kwh': self.soc_kwh
        }  


# Now let's USE the Home class to create a real home and test it
if __name__ == "__main__":
    # Create a home with 10 kW of solar and 15 kWh of battery
    home1 = Home(home_id=1, solar_capacity_kw=10, battery_capacity_kwh=15)
    
    print("Starting home status:", home1.get_status())
    
    # Charge the battery by 5 kWh
    home1.charge_battery(5)
    
    # Discharge by 3 kWh
    home1.discharge_battery(3)
    
    print("Final home status:", home1.get_status())