line = 'the quick brown fox jumped over a lazy dog'
print("demo",line.find('fox'))
print("demo",line.rfind('fox'))
print("demo",line.index('fox'))
print("demo",line.rindex('fox'))
print("demo",line.startswith('fox'))
print("demo",line.endswith('og'))
print("demo",line.replace('brown','red'))

s = 'Khoa công nghệ thông tin'
khoa = s.split()
print('khoa= ',khoa)
khoa = s.split(' ',2)
print('khoa=',khoa)


