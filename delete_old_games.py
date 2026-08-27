import os
import datetime

print(os.listdir("saved_games"))

for i in os.listdir("saved_games"):
    date = i.split(' ')[0].split('-')
    print(date)
    dt1 = datetime.date(int(date[0]), int(date[1]), int(date[2]))
    print(dt1)
    print(type(dt1))
    dt2 = datetime.date.today()
    print(dt2)
    print(type(dt2))
    datedelta = dt2 - dt1
    days_difference = datedelta.days
    print(days_difference)
    if days_difference > 90:
        os.remove(os.path.join("saved_games", i))