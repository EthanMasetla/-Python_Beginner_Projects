#Ask user for first and last name

name=input("Enter your name:")
surname=input("Enter your surname:")

#make both the name and surname lower case
new_name=name.lower()
new_surname=surname.lower()

#print the name and surname as one
print(f"Your new username is : {new_name}_{new_surname}")