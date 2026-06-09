def unique_char(str):
    count = 0
    listValue = list()
    for c in str:
        if c not in listValue:
            count+=1
            listValue.append(c)
        else:
            count-=1
    print(count)
            
def main():
    text = "Hello, World!"
    unique_char(text)
main()