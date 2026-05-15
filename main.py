# Project - CRUD Operations

"""
w  -  writw mode (1. agar file created nahi h to create ho jaygi, 2. agar purana data h to overwrite ho jayga)
a  -  append mode (the content added using a (append) mode)
r  -  read mode 
x  -  create mode """

"""  # exception handling
try
except
"""

from pathlib import Path
import os 
def readfileandfolder():
    try:
        p = Path("")
        items = list(p.rglob('*'))
        for index, file in enumerate(items):
            print(f"{index+1} - {file}")
    except Exception as e:
        print(e)


def create_file():
    readfileandfolder()
    try:
        # C:\Users\lenovo\OneDrive\Desktop\File Handling>
        file_name = input('enter your file name : ')
        p = Path(file_name)
        if p.exists():
            print('file exists')
        else:
            with open(file_name, 'w') as file:
                content = input('enter your file content : ')
                file.write(content)
                print('file added!')
    except Exception as e:
        print(e)


def read_file():
    readfileandfolder()
    try:
        file_name = input('enter your file name :- ')
        p = Path(file_name)
        if p.exists():
            with open(file_name, 'r') as file:
               print(file.read())
        else:
            print('file not exists')
    except Exception as e:
        print(e)


def update_file():
    try:
        readfileandfolder()
        file_name = input('enter your file name :- ')
        p = Path(file_name)
        if p.exists():
            print("Press 1 to overwrite the content")
            print("Press 2 to append new content")
            
            option = int(input("enter your choice for updating a file :- "))

            if option == 1:
                with open(file_name,'w') as file:
                    content = input('enter your content')
                    file.write(content)
                    print('content changed...')

            elif option == 2:
                 with open(file_name,'a') as file:
                    content = input('enter your content')
                    file.write(content)
                    print('content changed....')

            else:
                print("invalid input")
        else:
            print('file not exist')
    except Exception as e:
        print(e)


def deleting_file():
    try:
        readfileandfolder()
        file_name = input('enter your file name :- ')
        p = Path(file_name)
        if p.exists():
            os.remove(p)                # os file ko completly hata raha h from system
            print('FILE DELETING....')
        else:
            print('file not exists')
    except Exception as e:
        print(e)    


def rename_file():
    try:
        readfileandfolder()
        file_name = input('enter your file name :- ')
        p = Path(file_name)
        if p.exists():
            new_file_name = input('enter your new name :- ')
            p.rename(new_file_name)
            print('FILE RENAMED')
        else:
            print('FILE NOT FOUND')
    except Exception as e:
        print(e)


def create_folder():
    try:
        readfileandfolder()
        folder_name = input('enter name of your folder :- ')
        p = Path(folder_name)
        if p.exists():
            print('folder already exists !')    
        else:
            p.mkdir() # mkdir (make directry)
            newfolder_createfile()              
            print('Folder created')
    except Exception as e:
        print(e)

def newfolder_createfile():
    try:
        p = Path("folder_name")
        items = list(p.rglob('*'))
        for index, file in enumerate(items):
            print(f"{index+1} - {file}")
    except Exception as e:
        print(e)


def create_file():
    readfileandfolder()
    try:
        # C:\Users\lenovo\OneDrive\Desktop\File Handling>
        file_name = input('enter your file name : ')
        p = Path(file_name)
        if p.exists():
            print('file exists')
        else:
            with open(file_name, 'w') as file:
                content = input('enter your file content : ')
                file.write(content)
                print('file added!')
    except Exception as e:
        print(e)


def delete_folder():
    try:
        readfileandfolder()
        folder_name = input('enter name of your folder :- ')
        p = Path(folder_name)
        if p.exists():
            p.rmdir()                   #rmdir (remove directry)
            print('folder deleted !')    
        else:             
            print('Folder not found')
    except Exception as e:
        print(e)


while True:   # taki code ko bar bar run na karna padhe or zero pess karke stop karde

    print("Press 1 for creating a file")
    print("Press 2 for reading a file")
    print("Press 3 for updating a file")
    print("Press 4 for deleting a file")
    print("Press 5 for RENAME a file")
    print("Press 6 for creating a folder")
    print("Press 7 for deleting a folder")
    print("Press 0 for exiting....")

    option = int(input("enter your choice :- "))
    if option == 1:
        create_file()

    if option == 2:
        read_file()

    if option == 3:
        update_file()

    if option == 4:
        deleting_file()

    if option == 5:
        rename_file()

    if option == 6:
        create_folder()

    if option == 7:
        delete_folder()

    if option == 0:
        break



