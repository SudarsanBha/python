#step 1- install python module pip install schedule
# step 2-  import modules
import os
import shutil
import datetime
import schedule
import time

# step 3- specify source directory which we wanna backup, and the destination dir
source_dir = "C:/Users/Sudarsan/OneDrive/Desktop/python/projects/1-quiz-game"
destination_dir = "C:/Users/Sudarsan/OneDrive/Desktop/python/projects/18-Automated_file_backup/backup"

# step 4- create function
def copy_folder_to_directory(source, dest):
    today = datetime.date.today()
    dest_dir = os.path.join(dest, str(today)) # getting the current date and combining with destination directory so that inside the directory we gonna have new directory which contains backup which will name todays date.

    try:
        shutil.copytree(source, dest_dir) # copytree() : copies everything inside the directory from source to destination directory not dest because dest_dir is the new directory we just set up.
        print(f"Folder copied to: {dest_dir}")
    except FileExistsError:
        print(f"Folder already exist in: {dest}")



# step 5- schedule everyday at certain time consistantly.
'''
def l():
    copy_folder_to_directory(source_dir, destination_dir)

schedule.every().day.at("11:30").do(l) 
'''
schedule.every().day.at("11:39").do(lambda: copy_folder_to_directory(source_dir, destination_dir))
# lambda() : inline annonomous function
# copy_folder_to_directory(source_dir, destination_dir)

# step 6- inside of while loop infinitely we are going consistantly run schedule.run_pending() command which will look for any schedule task that have been scheduled havent yet ran and will run them. and going to sleep for 60 seconfs  so we just dont constantly calling this but in every one minute 
while True:
    schedule.run_pending()
    time.sleep(60) 