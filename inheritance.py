# Superclass
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"

# Subclass
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)   # Inheriting from Device
        self.storage = storage
        self.battery = battery
        self.apps = []
    
    def install_app(self, app_name):
        self.apps.append(app_name)
        print(f"{app_name} installed on {self.device_info()}.")
    
    def battery_status(self):
        print(f"{self.device_info()} has {self.battery}% battery left.")
    
    def __str__(self):
        return f"{self.device_info()} | Storage: {self.storage}GB | Battery: {self.battery}%"

# Example usage
phone1 = Smartphone("Samsung", "Galaxy S23", 256, 85)
phone2 = Smartphone("Apple", "iPhone 15", 128, 92)

print(phone1)
phone1.install_app("WhatsApp")
phone1.battery_status()

print(phone2)
phone2.install_app("Instagram")
phone2.battery_status()