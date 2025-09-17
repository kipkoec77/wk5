# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def power_on(self):
        print(f"{self.brand} {self.model} is powering on... 🔋")
    
    def move(self):
        # Generic method, overridden later
        print("This device can be moved.")

# Child class 1: Smartphone
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)  # Inherit brand & model
        self.os = os
        self.storage = storage
    
    def install_app(self, app_name):
        print(f"Installing {app_name} on {self.model} 📲")
    
    # Polymorphism: redefine move()
    def move(self):
        print(f"{self.model} is sliding into your pocket 👖📱")

# Child class 2: Smartwatch
class Smartwatch(Device):
    def __init__(self, brand, model, strap_color):
        super().__init__(brand, model)
        self.strap_color = strap_color
    
    def track_steps(self, steps):
        print(f"{self.model} tracked {steps} steps today 👟⌚")
    
    # Polymorphism: redefine move()
    def move(self):
        print(f"{self.model} is strapped on your wrist ⌚💪")

# Create objects
phone = Smartphone("Samsung", "Galaxy S25", "Android", "256GB")
watch = Smartwatch("Apple", "Watch Ultra", "Black")

# Use methods
phone.power_on()
phone.install_app("WhatsApp")
phone.move()

watch.power_on()
watch.track_steps(10234)
watch.move()
