#https://github.com/AmitNutman/NiturFiles
#עמית נוטמן ואורי קליין

import os
import win32file
import win32con
import logging
import webbrowser
import threading
import shutil
import time
from pathlib import Path

pic_endings = ["png", "jpeg", "bmp", "jpg"]

def enter_pic():
    """
    asks the user for a picture name and open that tab
    :return: None
    """
    while True:
        pic_name = input("enter your picture name: ")
        url = f"https://www.google.com/search?q={pic_name}&tbm=isch"
        webbrowser.open(url)



log_name = "log.log"
logging.basicConfig(level = logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s",
                    handlers=[logging.FileHandler(log_name, encoding="utf-8"), logging.StreamHandler()])

Actions = {1: "Created",2: "Deleted",3: "Updated",4: "Renamed from",5: "Renamed to"}

path_nitur = input ("enter folder path to nitur: ")
path_pics = input("enter folder path to copy pics to: ")

file_list_directory = 1

if os.path.isdir(path_nitur):
    hDirNitur = win32file.CreateFile(path_nitur,file_list_directory,
        win32con.FILE_SHARE_READ | win32con.FILE_SHARE_WRITE | win32con.FILE_SHARE_DELETE,
        None,win32con.OPEN_EXISTING, win32con.FILE_FLAG_BACKUP_SEMANTICS, None)
else:
    exit("not legal folder")


if os.path.isdir(path_pics):
    hDirPics = win32file.CreateFile(path_pics, file_list_directory,
                                win32con.FILE_SHARE_READ | win32con.FILE_SHARE_WRITE | win32con.FILE_SHARE_DELETE,
                                None, win32con.OPEN_EXISTING, win32con.FILE_FLAG_BACKUP_SEMANTICS, None)
else:
    exit("not legal folder")


try:
    threading.Thread(target=enter_pic).start()
    while True:
        #handle, BufferLength for results, include also directories in this directory,
        # notify when there are changes
        results = win32file.ReadDirectoryChangesW(hDirNitur, 1024, True,
        win32con.FILE_NOTIFY_CHANGE_FILE_NAME |
        win32con.FILE_NOTIFY_CHANGE_SIZE |
        win32con.FILE_NOTIFY_CHANGE_LAST_WRITE)

        for action, file_name in results:
            logging.info(f"action: {Actions[action]}, file name: {file_name}")

            if action == 1 and file_name.split('.')[-1].lower() in pic_endings:
                folder = path_pics
                file_names = []
                time.sleep(0.5)
                if not Path(path_pics + "\\" + file_name).is_file():
                    shutil.copy2(path_nitur + "\\" + file_name, path_pics + "\\" + file_name)




except Exception as e:
    print(e)

finally:
    win32file.CloseHandle(hDirNitur)
    win32file.CloseHandle(hDirPics)




