import sympy as sympy
print("------THUẬT TOÁN ĐẠO HÀM------")
x, y = sympy.symbols('x y', real=True)
z = x**2 + x*y + y**2
print("Phương trình: ",z); print(" ")

z_x = sympy.diff(z, x)
print("Đạo hàm cấp 1 theo x hàm",z," = ",z_x)
print(" ")

z_y = sympy.diff(z, y)
print("Đạo hàm cấp 1 theo y hàm",z," = ",z_y)
print(" ")

z_xx = sympy.diff(z_x,x)
print("Đạo hàm cấp 2 của x theo x hàm",z," = ",z_xx)
print(" ")

z_xy = sympy.diff(z_x, y)
print("Đạo hàm cấp 2 của x theo y hàm",z," = ",z_xy)
print(" ")

z_yy = sympy.diff(z_y,y)
print("Đạo hàm cấp 2 của y theo y hàm",z," = ",z_yy)
print(" ")

print("Biểu thức vi phân toàn phần: ")
print(z_x,"dx + ",z_y,"dy")
print("Biểu thức vi phân cấp 2: ")
print(z_xx,"dx^2 + ",2*z_xy,"dxdy + ",z_yy,"dy^2")