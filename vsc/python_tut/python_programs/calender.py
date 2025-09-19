import calendar
def print_calendar(year):
    print(calendar.calendar(year))
year = int(input("Enter a year: "))
print_calendar(year)