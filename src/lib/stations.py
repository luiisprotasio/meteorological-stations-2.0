from .stats import Stats
import uuid
class Station:
    def __init__(self, name, operator, sensor):
        self.id = str(uuid.uuid4())
        self.name = name
        self.operator = operator
        self.sensor = sensor
        self.stats = Stats()
    def show_info(self):
        print(f"Station Name: {self.name}")
        print(f"Operator: {self.operator}")
        print(f"Sensor: {self.sensor}")
        self.stats.calculate_stats()
        print(f"Average: {self.stats.avg}")
        print(f"Variance: {self.stats.variance}")
        print(f"Standard Deviation: {self.stats.std_dev}")
        print(f"Minimum Value: {self.stats.min_value}")
        print(f"Maximum Value: {self.stats.max_value}")
    def edit_info(self, name=None, operator=None, sensor=None):
        if name:
            self.name = name
        if operator:
            self.operator = operator
        if sensor:
            self.sensor = sensor
    def add_reading(self, reading):
        self.stats.add_reading(reading)
    def get_stats(self):
        self.stats.calculate_stats()
        return {
            "average": self.stats.avg,
            "variance": self.stats.variance,
            "std_dev": self.stats.std_dev,
            "min_value": self.stats.min_value,
            "max_value": self.stats.max_value
        }
    
