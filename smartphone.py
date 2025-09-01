# 📱 Base Class: Smartphone
class Smartphone:
    def __init__(self, brand, model, storage, battery_life):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery_life = battery_life  # in hours

    def make_call(self, number):
        print(f"{self.model} is calling {number}...")

    def browse_web(self):
        print(f"{self.model} is browsing the internet.")

    def show_specs(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB, Battery: {self.battery_life}hrs")


# 🎮 Subclass: GamingPhone (Inheritance + Polymorphism)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery_life, cooling_system, refresh_rate):
        super().__init__(brand, model, storage, battery_life)
        self.cooling_system = cooling_system
        self.refresh_rate = refresh_rate  # in Hz

    def play_game(self, game_name):
        print(f"{self.model} is playing {game_name} at {self.refresh_rate}Hz with {self.cooling_system} cooling.")

    # Polymorphism: overriding browse_web
    def browse_web(self):
        print(f"{self.model} loads web pages lightning-fast with {self.refresh_rate}Hz refresh rate.")


# 🧪 Example Usage
phone1 = Smartphone("Samsung", "Galaxy S22", 128, 20)
phone2 = GamingPhone("Asus", "ROG Phone 6", 256, 18, "Liquid Cooling", 144)

phone1.make_call("123-456-7890")
phone1.browse_web()
phone1.show_specs()

print("\n---\n")

phone2.make_call("987-654-3210")
phone2.browse_web()  # Polymorphic behavior
phone2.play_game("PUBG Mobile")
phone2.show_specs()