a = int(input("Enter Apple Amount: "))
s = " "

if a>1:
    s = 's'

print("You have {} apple{}".format(a,s))

print(f"You have {a} apple{s}")