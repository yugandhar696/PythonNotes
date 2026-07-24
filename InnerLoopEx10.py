#InnerLoopEx10.py
import calendar
year=int(input("Enter the Year for Generating Month-wise Calendar:"))
if(year in range(2000,2026)):
    for monthno in range(1,13):
        print("----------------------------------------")
        print("Year:{}:Month:{}".format(year,monthno))
        print("----------------------------------------")
        print(calendar.month(year,monthno))
    print("----------------------------------------")
else:
    print("{} is out-off Specified Calebdar Years".format(year))

