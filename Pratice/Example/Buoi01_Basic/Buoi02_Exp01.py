def Sum(a: float, b: float) ->float:
    if(isinstance(a, float) or isinstance(a, int) and isinstance(b, float) or isinstance(b, int) ):
        s = a+b
        print(s)
    else:
        print("Invaid")

Sum(3, 4)
Sum(10, -4.5)

Sum("abc", "def")

#Write find max function
