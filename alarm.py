import schedule
import time

def my_robot_task():
    print("beep beep! I am a robot. it is time to work")
    print("executing task")
    print("--------")

schedule.every(5).seconds.do(my_robot_task)
print("alarm is set.robot is waiting for 5 seconds...")

while True:
    schedule.run_pending()
    time.sleep(1)