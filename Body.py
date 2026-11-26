class Body:
    def __init__(self, mass, heat_capacity, temperature):
        if mass <= 0:
            print("Invalid mass, setting to 1.0")
            mass = 1.0
        if heat_capacity <= 0:
            print("Invalid heat capacity, setting to 1.0")
            heat_capacity = 1.0
        if temperature < 0:
            print("Invalid temperature, setting to 0.0")
            temperature = 0.0

        self.mass = mass
        self.heat_capacity = heat_capacity
        self.temperature = temperature


    def add_heat(self, heat):
        delta_temp = heat / (self.mass * self.heat_capacity)
        self.temperature = self.temperature + delta_temp
        return self.temperature

if __name__ == "__main__":
    test_body = Body(100, 0.15, 200)
    print(test_body.add_heat(20))
    print(test_body.add_heat(-40))