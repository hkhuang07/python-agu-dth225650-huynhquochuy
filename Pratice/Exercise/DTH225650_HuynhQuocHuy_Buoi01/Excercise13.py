def checkX(x):
    if(x%2!=0):
        return True
    else:
        return False
    
def main():
    x = int(input("Enter x: ")) 
    if(checkX(x)==True):
       print("Có")
    else:
        print("Không")
main()