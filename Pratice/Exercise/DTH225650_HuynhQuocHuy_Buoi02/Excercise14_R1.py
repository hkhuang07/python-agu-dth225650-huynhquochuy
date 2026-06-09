def is_key_present(x):
    d={}
    val = 10
    for i in range (1,x):
        key = i
        d[key] = val
        val += 10 
    print(d)

d = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
is_key_present(5)
is_key_present(9)
