s = ["5.5","5","123","1e5"]
for i in s:
    print("isDecimal: ", i.isdecimal())
    print("isNumberic: ", i.isnumeric())
    print("isAlnum: ",i.isalnum())
    print("isDigit: ", i.isdigit())
    print()
    try:
        print(float(i))
    except Exception as e:
        print(e)
