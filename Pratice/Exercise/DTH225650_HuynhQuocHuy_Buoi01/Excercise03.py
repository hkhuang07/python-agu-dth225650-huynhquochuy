def TongChan(n):
    count = 0
    for i in range (0,n):
        if i % 2 == 0:
            count += i
    return count
def TongLe(n):
    count =0
    for i in range (0,n):
        if i % 2 != 0:
            count += i
    return count
def main():
    n = 30
    print(TongChan(n))
    print(TongLe(n))
    n = 50
    print(TongChan(n))
    print(TongLe(n))
main()