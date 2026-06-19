import random
import string
import csv
def generate_password(length):
    chars = string.ascii_letters+string.digits+string.punctuation
    password = ""
    for i in range(length):
        password += random.choice(chars)
    return password
def check_strength(password):
    score = 0
    if len(password) >=8:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score +=  1
    if score <= 2:
        return "Weak Password"
    elif score <= 4:
        return "Medium Password"
    else:
        return "Strong Password!!" 
def save_password():
    website = input("Enter website Name: ")
    username = input("Enter Username: ") 
    password = input("Enter Password ")
    with open("passwords.csv","a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([website,username,password])   
    print("Password Saved Successfully!!!")    
def view_passwords():
    try:
        with open("passwords.csv","r") as file:
            reader = csv.reader(file)
            print("\Saved Passwords") 
            print("-"*40)   
            for row in reader:
                print(f"Website:{row[0]},Username :{row[1]},Password:{row[2]}")
    except FileNotFoundError:
        print("No passwords saved yet")
while True:
    print("\n=======Password Manager =======")      
    print("1.Generate Password")  
    print("2.Save Password")
    print("3.View Password")
    print("4.Exit")
    choice = input("Enter your Choice:")
    if choice == "1":
        length = int(input("Enter Password Length: ")) 
        password = generate_password(length)  
        strength = check_strength(password)
        print("\nGenerated Password : ",password)
        print("\nPassword Strength :",strength)
    elif choice == "2":
        save_password()
    elif choice == "3":
        view_passwords()
    elif choice == "4":
        print("Thank You!")    
        break      
    else:
        print("Invalid Choice")

       
           