# CLI Password Locker	Store passwords with service name, basic encoding (Base64/Caesar), secure with master password
import base64

passcode = r"F:\Skyttus Internship\00. Skytus Intern Code Practice\0. Python Practice Work\Python Begineer to Advance Project\password_locker\service&passcode.txt"
master_password = "1234"

def master_checker():
     master = input("Enter Master Password : ")
     if master == "1234":
         print("Master password is correct")
         print("")
     else:
         print("Incorrect Password")
         exit()
     
def user_input():
    while True:
        print("++++++++++CLI PASSWORD LOCKER++++++++++") 
        print("")
        master_checker()
        print("1. Add service name and password")
        print("2. View password")
        print("3. Exit")
        print("")
        user = int(input("Enter your choice 1-3 : "))
        print("")
        if user == 1:
            input_password()
            print("")
        elif user == 2:
            view_password()
            print("")
        else:
            print("Goodbye !")
            exit()

def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char
    return result

def exit_protocol():
    print("do you want to continue to main menu or do you wish to exit :")
    print("1. Main menu")
    print("2. Exit")
    choose = int(input("Enter your choice : "))
    print("")
    if choose == 1:
        user_input()
        print("")
    else:
        print("Goodbye !")
        exit()

def input_password():
    service_name = input("ENTER YOUR SERVICE NAME : ")
    password = input(f"ENTER YOUR PASSWORD FOR {service_name} : ")
    with open(passcode, "a") as file:
        try:
            if service_name and password:
                print("Which type of encoding you want for your password :")
                print("1. Base64")
                print("2. CaesarCipher")
                print("")
                encoded_choice = int(input("Enter your choice of encoding : "))
                file.write(f"-- Service name : {service_name}" + "\n")
                if encoded_choice == 1:
                    encoded_base64 = base64.b64encode(password.encode())
                    file.write("-- Encoding : base64" + "\n")
                    file.write(f"-- Password : {encoded_base64.decode()}" + "\n")
                    file.write("\n")
                    print("base64 encoded password added")
                else:
                    shift = 3
                    encrypted = caesar_encrypt(password, shift)
                    file.write("-- Encoding : caesar cipher" + "\n")
                    file.write(f"-- Password : {encrypted}" + "\n")
                    file.write("\n")
                    print("caesar cipher encoded password added")
                print("service and password added to locker successfully")
                print("")
                exit_protocol()
            else:
                print("service and password field is empty, do you want to exit :")
                choice = input("do you want exit - 'y/n' : ")
                if choice == 'y':
                    print("Goodbye !")
                    exit()
                else:
                    input_password()
        except FileNotFoundError:
            print("file not found")
                
def view_password():
    master_checker()
    try:
        with open(passcode, "r") as file:
            lines = file.readlines()
            if not lines:
                print("File is empty.")
                print("")
                user_input()
            else:
                print("Stored passwords:\n")
                for line in lines:
                    print(line)
    except FileNotFoundError:
        print("service&password file not found.")
    exit_protocol()

user_input()     
