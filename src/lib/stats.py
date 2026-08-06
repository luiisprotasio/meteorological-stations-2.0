class Stats:
    def __init__(self):
        self.readings = []
        self.avg = 0
        self.variance = 0
        self.std_dev = 0
        self.min_value = 0
        self.max_value = 0
    def add_reading(self, reading):
        self.readings.append(reading)
    def calculate_stats(self):
        if len(self.readings) == 0:
            print("No readings available to calculate statistics.")
            return
        self.avg = sum(self.readings) / len(self.readings)
        self.variance = sum((x - self.avg) ** 2 for x in self.readings) / len(self.readings)
        self.std_dev = self.variance ** 0.5
        self.min_value = min(self.readings)
        self.max_value = max(self.readings)
    