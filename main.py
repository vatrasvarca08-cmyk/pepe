from cryptography.fernet import Fernet
import os


def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as f:
        f.write(key)


def load_key():
    with open("key.key", "rb") as f:
        key = f.read()
    return key


def add(): 
    login=input("введите логин: ")
    password=input("введите пароль: ")
    with open("password.txt", "w") as f:
        f.write(f"{login}|{fernet.encrypt(password.encode()).decode()}\n")


def view():
    with open("password.txt", "r") as f:
        for line in f.readlines():
            data=line.rstrip()
            login,password=data.split("|")
            print(f"логин: {login}|пароль:{fernet.decrypt(password.encode()).decode()} ")


def main():
    if not os.path.exists('key.key'):
        write_key()
    key=load_key()
    fernet=Fernet(key)
    while True:
        choice=input("хотите добавить новы пароль или посмотреть уже существующие 1. Посмотреть 2. Добавить нажмите 3 чтобы выйти: ")
        if choice=="1":
            view()
        elif choice=="2":
            add()
        elif choice=="3":
            break


if __name__=="__main__":
    main()