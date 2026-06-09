def Check(input):
    n = CountText(input)
    if(n>=6 and n<=20):
        print("user hợp lệ")
    else:
        print("user không hợp lệ")

def CountText(input):
    count = 0
    for i in input:
        count=count+1
    return count

def main():
    user = str(input("Enter Input: "))
    Check(user)
main()
