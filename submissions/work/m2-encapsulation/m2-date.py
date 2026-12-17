class Date:
    def __init__(self, day, month, year):
        self.day = int(day)
        self.month = int(month)
        self.year = int(year)

    @classmethod
    def from_string(cls, text):
        day_str, month_str, year_str = text.split("-")
        return cls(int(day_str), int(month_str), int(year_str))

    @staticmethod
    def is_leap(year):
        return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

    def describe(self):
        return f"{self.day:02d}/{self.month:02d}/{self.year}"


d = Date.from_string("15-08-1947")
print(d.describe())        # 15/08/1947
print(Date.is_leap(2000))  # True
print(Date.is_leap(1900))  # False