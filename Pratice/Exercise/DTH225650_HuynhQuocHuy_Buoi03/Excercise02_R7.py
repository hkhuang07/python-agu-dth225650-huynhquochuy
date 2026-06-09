def ReverseFind(data, value):
    listKey = []
    for key in data:
        if data[key] == value:
            listKey.append(key)
    return listKey     

def main():
    frEn = {"le":"the", "la":"the", "livre":"book", "pome":"apple"}
    print(ReverseFind(frEn,"the"))
    print(ReverseFind(frEn,"apple"))
main()