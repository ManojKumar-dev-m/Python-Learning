# Countdown Timer Program

import time

timer = int(input("Enter the time in Seconds: "))

# for i in range(timer, 0, -1):
#     print(i)
#     time.sleep(1)
# print("Time's Up")

for i in range(timer, 0, -1):
    seconds = i % 60
    minutes = (i % 3600) // 60
    hours = i // 3600

    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)
print("Time's Up")

# time.sleep(3)
# print("Time's Up")