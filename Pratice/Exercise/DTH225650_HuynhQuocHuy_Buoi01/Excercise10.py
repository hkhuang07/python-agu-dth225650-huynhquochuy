def TotalIncome(a,b,c):
    t = 150000*a + 120000*b + 90000*c 
    return t
def Entert(ticket):
    while(ticket<0):
        ticket = int(input("Enter again tickets sold: "))
    return ticket

def main():
    tA = int(input("Enter nmber of tickets A sold: "))
    tA = Entert(tA)
    tB = int(input("Enter nmber of tickets B sold: "))
    tB = Entert(tB)
    tC = int(input("Enter nmber of tickets C sold: "))
    tC = Entert(tC)
    t = TotalIncome(tA,tB,tC)
    print(t)
main()