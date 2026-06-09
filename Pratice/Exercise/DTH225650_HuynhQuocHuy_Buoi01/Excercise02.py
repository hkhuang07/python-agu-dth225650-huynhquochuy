def Hour(s):
    h, d = divmod(s, 3600)
    return h, d
def Minute(d):
    m, s = divmod(d, 60)
    return m, s
def main():
    s = 3740
    h, d = Hour(s)
    m, s = Minute(d)
    print(h, m ,s)
main()