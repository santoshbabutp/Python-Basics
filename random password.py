import random 
import string
n=int(input("Enter the length of the password: "))
password=''.join(random.choice(string.ascii_letters + string.digits + string.punctuation) for _ in range(n))
print("Generated password:", password)      