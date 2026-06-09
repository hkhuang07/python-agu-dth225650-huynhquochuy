def Compute(h,m):
    if h == 9:
        if m < 30:
            print("vé bình thường")
        else:
            print("vé tiết kiệm")
    elif h == 19:
        if m <30:
            print("vé bình thường")  
        else:
            print("vé tiết kiệm")
    elif h < 9:
        print("vé bình thường")
    elif h>9 and h<16:   
        print("vé tiết kiệm")  
    elif h>16 and h<19:
        print("vé bình thường")
    elif h>=20 and h<=23:
        print("vé tiết kiệm")  
    elif h==24:
        if m>0:
            print("Hour Or Minute Is Invalid")
        else:
            print("vé tiết kiệm")
    elif h>24 or h<0:
        print("Hour Or Minute Is Invalid")
         
def main():
    time = str(input("Enter your time (hh:mm:ss): "))
    tmp = time.split(":")
    hour=int(tmp[0])
    minute=int(tmp[1])
    second=int(tmp[2])
    
    Compute(hour,minute)
main()