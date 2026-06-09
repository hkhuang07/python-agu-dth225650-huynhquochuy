from random import *
import os
user_password = input("Enter a password: ")
password = ['0','1','2','3','4','5','6','7','8','9',
            'a','b','c','d','e','f','g','h','i',
            'j','k','l','m','n','o','p','q','r',
            's','t','u','v','w','x','y','z']

pw = ""
while(pw != user_password):
    pw = ""
    for letter in range(len(user_password)):
        guess_pw = password[randint(0,33)]
        pw=str(guess_pw)+str(pw)
        print(pw)
        print("Cracking password...Please wait!")
        os.system("cls")
        
print("Your pass word is: ",pw)
    
