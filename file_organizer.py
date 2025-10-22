import os 
import shutil

def file_mover():
    dir = os.listdir()
    for i in dir:
        if i.endswith((".png", ".jpg", ".jpeg", ".gif")):
            shutil.move(i, "Images")
        elif i.endswith((".pdf", ".docx", ".txt", ".xlsx")):
            shutil.move(i, "Documents")
def folder_checker():
    if ("Images" in os.listdir()) == False:
        os.mkdir("Images")
    elif ("Documents" in os.listdir()) == False:
        os.mkdir("Documents")
    else:
        print("No folders created.")
folder_checker()
file_mover()



