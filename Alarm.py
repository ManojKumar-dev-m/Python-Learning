# Alarm Clock using python

import time
import datetime
import pygame


def set_alarm(alarm_time):
    print(f"The Alarm is set for {alarm_time}")
    sound_file = 'alarm.wav'
    is_running = True
    
    while is_running:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        
        if current_time == alarm_time:
            print("Wake Up ! 😩")
            
            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()
            
            while pygame.mixer.music.get_busy():
                time.sleep(1)
            is_running = False
            
        else:
            print(current_time)
            time.sleep(1)
            
            
            
if __name__ == '__main__' :
    # alarm_time = input("Enter the Time in (HR:SEC:MIN): ")
    set_alarm(input("Enter the Time in (HR:MIN:SEC): "))