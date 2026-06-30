import pandas as pd

import csv

'''
f1=open("Family.csv","a",newline="")                                                    # (wont be executed , was used once to make headings of csv file)
f2=open("Colleague.csv","a",newline="")
f3=open("Friend.csv","a",newline="")
f4=open("Favourites.csv","a",newline="")
csvob=csv.writer(f1)
csvob.writerow(["name","phone_number","email","address"])
csvobb=csv.writer(f2)
csvobb.writerow(["name","phone_number","email","address"])
csvobbb=csv.writer(f3)
csvobbb.writerow(["name","phone_number","email","address"])
csvobbbb=csv.writer(f4)
csvobbbb.writerow(["name","phone_number","email","address"])
f1.close()
f2.close()
f3.close()
f4.close()
'''


def add_contact(y):                                                                                   # for adding records
    f1=open(y,"a",newline="")
    csvob=csv.writer(f1)
    name = input("Enter Name: ")
    while name=="":
        print("Invalid name!! , Don't enter blanks")
        name = input("Enter Name: ")      
    while any(str.isdigit() for str in name):        
        print("Invalid name!! ")
        print("It should not contain any digit!")
        name = input("Enter Name: ")
        
    phone_number = input("Enter Phone Number: ")
    while len(phone_number)!=10:
        print("Invalid phone no!!")
        phone_number = input("Enter Phone Number: ")
    while any(st.isalpha() for st in phone_number):
        print("Invalid phone no!!")
        print("It should not contain any string")
        phone_number = input("Enter Phone Number: ")
        
    email = input("Enter Email: ")      
    f=email.count("@")
    while f==0:
        print("Invalid Email !!")
        email = input("Enter Email: ")
        f=email.count("@")
        
    address = input("Enter Address: ")
    while address=="":
        print("Invalid address!! , Don't enter blanks")
        address = input("Enter Address: ")                                                             #entering all the details
        
    csvob.writerow([name,phone_number,email,address])
    print()
    print("Contact  added successfully!!.")
    o=input("Do you want to add them in favourites? Y/N")         #allowing user to add to favourite also at same time
    if o=="Y":
        f4=open("Favourites.csv","a",newline="")
        csvob=csv.writer(f4)
        csvob.writerow([name,phone_number,email,address])
        print("Contact added in favourites")
         

def display_contact(z):                                                                             # for displaying records
    f1=open(z,"r",newline="")
    csvob=csv.reader(f1)
    header=next(csvob)
    l=["Name","Phone_number","Email","Address"]
    print("\n")
    print("The file of  contacts:")
    for i in csvob:
        for index, element in enumerate(i):                                # Ensuring there's corresponding info for the element
            if index < len(l):
                print(l[index] , ":",element)
        print()
        
def update_contact(z):                                                                            #for updating records
    print("\n")
    names=input("Enter the name of the contact you want to update:")
    file=pd.read_csv(z)
    row = file[(file['name'] == names) ]
    while row.empty:
        print("Error! , no such record exist")
        names=input("Enter the correct name of the contact you want to update:")
        row = file[(file['name'] == names) ] 
    print("Available columns",list(file.columns))
    columnss=input("Which column do you want to update?") 
    n=input("Enter the new value for it:")
    file.loc[(file['name'] == names) , columnss] = n
    file.to_csv(z, index=False)                                                             # saving changes back to the file
    print("Contact updated sucessfully!!")
    

def remove_contact(z):                                                                            # for removing records
    print("\n")
    names=input("Enter name of contact you want to remove:")
    file=pd.read_csv(z)
    row = file[(file['name'] == names) ]
    while row.empty:
        print("Error! , no such record exist")
        names=input("Enter the correct name of the contact you want to remove:")
        row = file[(file['name'] == names) ]
    file=file[file['name']!=names]
    file.to_csv(z, index=False)                                                            # saving changes back to file
    print("Contact removed successfully!!")
    
def main():                                                                                                     # main 
    print("This is A contact management book allowing you to add & display contacts!!")
    print("*"*100)
    c="Y"
    while c=="Y":                                                                                      #options
        print("\nOptions:")
        print("1. Add a contact")
        print("2. Display contacts")
        print("3. Update contacts")
        print("4. Remove contacts")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")
        if choice == "1":
            print("\n")
            print("Choose the category")
            print("a. Family member")
            print("b. Coworker/Colleague")
            print("c. Friend")
            option=input("Enter your choice(a-c):")
            if option=="a":
                add_contact("Family.csv")          
            elif option=="b":
                add_contact("Colleague.csv")
            elif option=="c":
                add_contact("Friend.csv")
            else:
                print("Invalid choice!")
        elif choice == "2":
            print("\n")
            print("Choose the category")
            print("a. Family member")
            print("b. Coworker/Colleague")
            print("c. Friend")
            print("d. Favourites")
            option=input("Enter your choice(a-d):")
            if option=="a":
                display_contact("Family.csv")
            elif option=="b":
                display_contact("Colleague.csv")
            elif option=="c":
                display_contact("Friend.csv")
            elif option=="d":
                display_contact("Favourites.csv")
            else:
                print("Invalid choice!")
        elif choice == "3":
            print("\n")
            print("Choose the category")
            print("a. Family member")
            print("b. Coworker/Colleague")
            print("c. Friend")
            print("d. Favourites")
            option=input("Enter your choice(a-d):")
            if option=="a":
                update_contact("Family.csv")
            elif option=="b":
                update_contact("Colleague.csv")
            elif option=="c":
                update_contact("Friend.csv")
            elif option=="d":
                update_contact("Favourites.csv")
            else:
                print("Invalid choice!")
        elif choice == "4":
            print("\n")
            print("Choose the category")
            print("a. Family member")
            print("b. Coworker/Colleague")
            print("c. Friend")
            print("d. Favourites")
            option=input("Enter your choice(a-d):")
            if option=="a":
                remove_contact("Family.csv")
            elif option=="b":
                remove_contact("Colleague.csv")
            elif option=="c":
                remove_contact("Friend.csv")
            elif option=="d":
                remove_contact("Favourites.csv")
            else:
                print("Invalid choice!")
        elif choice == "5":
            c="N"
            print("THANK YOU,Closing the Contact Book...")
            break
        else:
            print("Invalid choice!!. Please enter a number between 1 and 5.")
            
main() 





