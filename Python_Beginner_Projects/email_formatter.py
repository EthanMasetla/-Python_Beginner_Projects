
#ask user for name and surname
name= input("Enter your name:")
surname= input("Enter your surname:")

#make everything lowercase
new_name= name.lower()
new_surname= surname.lower()

#print an email using their name and surname
print(f"{new_name}{new_surname}@gmail.com")