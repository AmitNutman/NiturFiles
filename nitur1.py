import os
import win32file
import win32con
import logging


log_name = "log.log"
#StreamHandler - print msg on screen
logging.basicConfig(level = logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s",
                    handlers=[logging.FileHandler(log_name, encoding="utf-8"), logging.StreamHandler()])

Actions = {1: "Created",2: "Deleted",3: "Updated",4: "Renamed from",5: "Renamed to"}

path = input ("enter folder path: ")

file_list_directory = 1

if os.path.isdir(path):
    #path to watch, win32con.FILE_LIST_DIRECTORY - Access Permissions
    #allows other files to read, write and delete from this directory
    # ,CreationDisposition , which flags to light,
    hDir = win32file.CreateFile(path,file_list_directory,
        win32con.FILE_SHARE_READ | win32con.FILE_SHARE_WRITE | win32con.FILE_SHARE_DELETE,
        None,win32con.OPEN_EXISTING, win32con.FILE_FLAG_BACKUP_SEMANTICS, None)


    try:
        while True:
            #handle, BufferLength for results, include also directories in this directory,
            # notify when there are changes
            results = win32file.ReadDirectoryChangesW(hDir, 1024, True,
            win32con.FILE_NOTIFY_CHANGE_FILE_NAME |
            win32con.FILE_NOTIFY_CHANGE_SIZE |
            win32con.FILE_NOTIFY_CHANGE_LAST_WRITE)

            for action, file_name in results:
                logging.info(f"action: {Actions[action]}, file name: {file_name}")

    except Exception as e:
        print(e)

    finally:
        win32file.CloseHandle(hDir)

else:
    exit("not legal folder")