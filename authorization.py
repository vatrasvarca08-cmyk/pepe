from main import load_key
from cryptography.fernet import Fernet


def authorization(login, password, fernet):
    with open("password.txt", "r") as f:
        for line in f.readlines():
            data=line.rstrip()
            lgn,pwd=data.split("|")   
            if login==lgn and password==fernet.decrypt(pwd.encode()).decode():
                return True
    return False


def main():
    key=load_key()
    fernet=Fernet(key)
    while True:
        login=input("введите логин: ")
        password=input("введите пароль: ")
        if authorization(login, password, fernet):
            print("вы авторризованы")    
            break
        else:
            print("проверте логин и пароль")   

            
if __name__ == '__main__':
    main()