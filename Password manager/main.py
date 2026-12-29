import os
from cryptography.fernet import Fernet

def write_key():
    key= Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)

def load_key():
    with open("key.key", "rb") as file:
        return file.read()

if not os.path.exists("key.key"):
    write_key()


key= load_key()
fer= Fernet(key)

def add():
    user_name= input("Name ")
    Password= input("Password ")
    with open("Password.txt", "a") as f:
        f.write(user_name + "|" + fer.encrypt(Password.encode()).decode() + "\n")

def view():
    with open("Password.txt", "r") as f:
        for line in f.readlines():
            data = line.rstrip()
            name, pwd= data.split("|")
            print("User:", name, "| Password:", fer.decrypt(pwd.encode()).decode())

while True:
    mode= input("Would you like to add the password or view the password(view, add) or press q to quit ").lower()
    if mode == "q":
        break

    if mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalidd mode")
    