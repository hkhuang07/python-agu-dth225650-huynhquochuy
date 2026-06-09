def Sumscore(m,l,e)->float:
    s =float(m+l+e)
    return s
def Enterscore(score):
    #score = int(input("Enter score: "))
    while score<0 or score>10:
        score = float(input("Ivalid Input, Enter score again,please: "))
    return score
def main():
    math = float(input("Enter Math Score: "))
    math = Enterscore(math)
    literature = float(input("Enter Literature Score: "))
    literature = Enterscore(literature)
    english = float(input("Enter English Score: "))
    english = Enterscore(english)
    s = Sumscore(math,literature,english)
    print(f"Score: {s}")
main()
    