def perimeter(r: float) ->float:
    if(isinstance(r,int) or isinstance(r, float) and r>0):
        from math import pi
        per = 2*pi * r
        return per
    return -1

def main():
    r = float(input("Enter r: "))
    per = perimeter(r)
    print(f"Perimeter : {per}")
main()