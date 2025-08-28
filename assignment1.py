# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        print(f"Device: {self.brand} {self.model}")


# Child Class
class Smartphone(Device):
    def __init__(self, brand, model, storage, os):
        super().__init__(brand, model)  # call parent constructor
        self.storage = storage
        self.os = os

    def make_call(self, number):
        print(f"Calling {number}...")

    def take_photo(self):
        print(f"📸 Taking a photo with {self.brand} {self.model}")

    # overriding parent method
    def device_info(self):
        super().device_info()
        print(f"OS: {self.os}, Storage: {self.storage}GB")


# Main program
phone1 = Smartphone("Samsung", "S24", 256, "Android")
phone2 = Smartphone("Apple", "iPhone 15", 512, "iOS")

phone1.device_info()
phone1.take_photo()
phone1.make_call("0722222222")

print()
phone2.device_info()
phone2.make_call("0710100100")
