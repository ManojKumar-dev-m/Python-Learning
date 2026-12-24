# Intro to data and time module in python

import datetime

# date = datetime.date(2006, 9, 18)
# today = datetime.date.today()
# date = datetime.date(2022,11,23)
# time = datetime.datetime.now()


# now = time.strftime("%H:%M:%S %d-%m-%Y")


# print(date)
# print(today)
# print(date)
# print(time)
# print(now)

target_date = datetime.datetime(2006, 12, 25, 12, 00, 00)
current_date = datetime.datetime.now()


if target_date > current_date:
    print("Target date is NOT passed yet")
else:
    print("Target date is passed")
