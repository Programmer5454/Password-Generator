import string
import random

password=[]
# Save the password in variable
total=int(input("Enter the total number of characters in your password:"))

passw= string.ascii_letters  + string.digits + string.punctuation
length_password=random.choices(passw,k=total)

# Storage 'length_password' in 'password'
password.extend( length_password )

# Shuffled the password
random.shuffle(password)

x="".join(password)
print(f"\n    ---> The password is :{x}")