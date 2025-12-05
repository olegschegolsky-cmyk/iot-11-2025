class TimeConverter:
    def __init__(self, hours=0, minutes=0, seconds=0, days=0):
        
        self.__hours = 0
        self.__minutes = 0
        self.__seconds = 0
        self.__days = 0
        
        total_input_seconds = (days * 86400) + (hours * 3600) + (minutes * 60) + seconds
        
        if not isinstance(total_input_seconds, int) or total_input_seconds < 0:
             raise ValueError("Час має бути додатнім цілим числом.")
        
        self.set_total_seconds(total_input_seconds)

    def set_hours(self, value):
        if not isinstance(value, int) or not (0 <= value < 24):
            raise ValueError("Години повинні бути в діапазоні [0, 23]")
        self.__hours = value

    def set_minutes(self, value):
        if not isinstance(value, int) or not (0 <= value < 60):
            raise ValueError("Хвилини повинні бути в діапазоні [0, 59]")
        self.__minutes = value

    def set_seconds(self, value):
        if not isinstance(value, int) or not (0 <= value < 60):
            raise ValueError("Секунди повинні бути в діапазоні [0, 59]")
        self.__seconds = value
    
    def set_days(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Дні повинні бути додатнім цілим числом")
        self.__days = value

    def get_hours(self):
        return self.__hours

    def get_minutes(self):
        return self.__minutes

    def get_seconds(self):
        return self.__seconds
    
    def get_days(self):
        return self.__days

    def get_total_seconds(self):
        return (self.get_days() * 86400) + (self.get_hours() * 3600) + (self.get_minutes() * 60) + self.get_seconds()

    def set_total_seconds(self, total_secs):
        if not isinstance(total_secs, int) or total_secs < 0:
            raise ValueError("має бути додатнім цілим числом")
        
        self.__days = total_secs // 86400
        remaining_after_days = total_secs % 86400
        self.__hours = remaining_after_days // 3600
        remaining_after_hours = remaining_after_days % 3600
        self.__minutes = remaining_after_hours // 60
        self.__seconds = remaining_after_hours % 60

    def outputConvertedTime(self, *args):
        if len(args) == 0:
            print(f"Дні: {self.get_days()}, Час: {self.get_hours():02}:{self.get_minutes():02}:{self.get_seconds():02}")
        elif len(args) == 1 and args[0] == 's':
            print(f"Загальна кількість секунд: {self.get_total_seconds()}")


t1 = TimeConverter(1, 30, 15)
t1.outputConvertedTime()
t1.outputConvertedTime('s')

t2 = TimeConverter()
t2.set_total_seconds(90061)
t2.outputConvertedTime()
t2.outputConvertedTime('s')

t3 = TimeConverter(24, 0, 1)
t3.outputConvertedTime()
t3.outputConvertedTime('s')

print("end")
