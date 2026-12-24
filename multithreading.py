# Multithreading = Used to perform multiple tasks concurrently (multitasking)
#                  Good for I/O Bound tasks like reading files or fetching data from APIs
#                  threading.Thread(target = my_function)

import threading
import time

def watch_movie(title):
    time.sleep(8)
    print(f"You watch {title}")
    
def take_out_trash():
    time.sleep(2)
    print("You take out the trash")
    
def clean_room():
    time.sleep(4)
    print("You should clean the room")
    
    
# watch_movie()
# take_out_trash()
# clean_room()

chore1 = threading.Thread(target=watch_movie, args=("Doomsday",))
chore1.start()

chore2 = threading.Thread(target=take_out_trash)
chore2.start()

chore3 = threading.Thread(target=clean_room)
chore3.start()

chore1.join()
chore2.join()
chore3.join()

print("All chores are complete!")