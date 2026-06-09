#Khai báo thư viên RÙA để có các đối tượng bút(pen), màn hình(screen),...
# t là một cách gọi nhanh thư viên turtle thay vì gọi turtle
import turtle as t
# t.Screen là gọi đối tượng màn hình trong thư viện turtle
window = t.Screen()

t.pencolor("Green") #đặt bút có màu xanh lá
t.pensize("1")      #nét bút rộng 1 pixel 
t.speed(0)          #tốc độ vẽ của bút nhanh
#-----------------CÔ GIÁO CÓ THỂ BỎ QUA ĐOẠN TRÊN---------------------------------

#VẼ HÌNH 1
t.fd(20)            #vẽ thẳng 20 pixel      (trong phần mềm cô giáo là  FD 20)
t.lt(90)            #quay sang trái 90 độ   (trong phần mềm cô giáo là  LT 90)
t.fd(20)            #vẽ thẳng 20 pixel 
t.lt(90)            #quay sang trái 90 độ
t.fd(20)            #vẽ thẳng 20 pixel 
t.lt(90)            #quay sang trái 90 độ
t.fd(20)            #vẽ thẳng 20 pixel 
t.lt(90)            #quay sang trái 90 độ

t.fd(40)            #vẽ thẳng 40 pixel      (trong phần mềm cô giáo là  FD 40)
t.lt(90)            #quay sang trái 90 độ   (trong phần mềm cô giáo là  LT 90)
t.fd(40)            #vẽ thẳng 40 pixel 
t.lt(90)            #quay sang trái 90 độ
t.fd(40)            #vẽ thẳng 40 pixel 
t.lt(90)            #quay sang trái 90 độ
t.fd(40)            #vẽ thẳng 40 pixel 
t.lt(90)

t.fd(60)            #vẽ thẳng 20 pixel      (trong phần mềm cô giáo là  FD 20)
t.lt(90)            #quay sang trái 90 độ   (trong phần mềm cô giáo là  LT 90)
t.fd(60)            #vẽ thẳng 20 pixel 
t.lt(90)            #quay sang trái 90 độ
t.fd(60)            #vẽ thẳng 20 pixel 
t.lt(90)            #quay sang trái 90 độ
t.fd(60)             #vẽ thẳng 20 pixel 
t.lt(90)
#Tăng giá trị đến khi có hình như mong muốn
# Lưu file sau khi vẽ xong
# Cô giáo có thể dùng lệnh CS, CLEAN, hoặc HOME để trở về trạng thái ban đầu


#---ĐOẠN NÀY CÓ THỂ BỎ QUA---
x=0                     #tọa độ x = 0
y=-150                  #tọa độ y = -150
t.penup()               #nhấc bút lên
t.goto(x,y)             #đặt đầu bút vào tọa độ (x,y)
t.pendown()             #hạ bút xuống

#----------------------------


#VẼ HÌNH 2
#Hình vuông lớn cạnh = 100 pixel
t.forward(100)   #đi thẳng 100    (FD 100)
t.left(90)       #rẽ trái 90 độ   (LF 90 )
t.forward(100)   #đi thẳng 100
t.left(90)       #rẽ trái 90 độ
t.forward(100)   #đi thẳng 100
t.left(90)       #rẽ trái 90 độ
t.forward(100)   #đi thẳng 100
t.left(90)       #rẽ trái 90 độ

#Di chuyển bút sang vị trí kế bên để vẽ hình vuông nhỏ
x= 150          #tọa độ x = 150
y= -150         #tọa độ y = -100 
t.penup()       #nhấc bút lên
t.goto(x,y)     #di chuyển đầu bút đến tọa độ (x,y) mới
t.pendown()     #hạ bút xuống

#Hình vuông nhỏ cạnh bằng 80
t.fd(80)   
t.lt(90)
t.fd(80)
t.lt(90)
t.fd(80)
t.lt(90)
t.fd(80)
t.lt(90)

#---ĐOẠN NÀY CÓ THỂ BỎ QUA---
x=0                     #tọa độ x = 0
y=-250                  #tọa độ y = -250
t.penup()               #nhấc bút lên
t.goto(x,y)             #đặt đầu bút vào tọa độ (x,y)
t.pendown()             #hạ bút xuống
#----------------------------

#VẼ HÌNH 3
#Hình tam giác cạnh = 50 pixel
t.lt(30)        #rẽ trái 60 độ  (LF 30 )
t.fd(50)        #đi thẳng 50    (FD 50)
t.lt(120)       #rẽ trái 120 độ (LF 120 )
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50

t.lt(30)        #rẽ trái 30 độ   (LF 30)
t.fd(50)        #đi thẳng 50     (FD 50)
t.lt(120)       #rẽ trái 120 độ  (LF 120)
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50 

t.lt(30)        #rẽ trái 30 độ   (LF 30)
t.fd(50)        #đi thẳng 50     (FD 50)
t.lt(120)       #rẽ trái 120 độ  (LF 120)
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50 

t.lt(30)        #rẽ trái 30 độ   (LF 30)
t.fd(50)        #đi thẳng 50     (FD 50)
t.lt(120)       #rẽ trái 120 độ  (LF 120)
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50 


#---ĐOẠN NÀY CÓ THỂ BỎ QUA---
x=0                     #tọa độ x = 0
y=-350                  #tọa độ y = -350
t.penup()               #nhấc bút lên
t.goto(x,y)             #đặt đầu bút vào tọa độ (x,y)
t.pendown()             #hạ bút xuống
#----------------------------

#VẼ HÌNH 4
#Hình tam giác cạnh = 50 pixel
t.lt(120)        #rẽ trái 60 độ  (LF 60 )
t.fd(50)        #đi thẳng 50    (FD 50)
t.lt(120)       #rẽ trái 120 độ (LF 120 )
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50

t.lt(47)        #rẽ trái 60 độ  (LF 60 )
t.fd(50)        #đi thẳng 50    (FD 50)
t.lt(120)       #rẽ trái 120 độ (LF 120 )
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50

t.lt(47)        #rẽ trái 60 độ  (LF 60 )
t.fd(50)        #đi thẳng 50    (FD 50)
t.lt(120)       #rẽ trái 120 độ (LF 120 )
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50

t.lt(47)        #rẽ trái 60 độ  (LF 60 )
t.fd(50)        #đi thẳng 50    (FD 50)
t.lt(120)       #rẽ trái 120 độ (LF 120 )
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50

t.lt(47)        #rẽ trái 60 độ  (LF 60 )
t.fd(50)        #đi thẳng 50    (FD 50)
t.lt(120)       #rẽ trái 120 độ (LF 120 )
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50

#---ĐOẠN NÀY CÓ THỂ BỎ QUA---
x=0                     #tọa độ x = 0
y=150                  #tọa độ y = -350
t.penup()               #nhấc bút lên
t.goto(x,y)             #đặt đầu bút vào tọa độ (x,y)
t.pendown()             #hạ bút xuống
#----------------------------

#VẼ HÌNH 5
#Hình tam giác cạnh = 50 pixel
t.lt(120)       #rẽ trái 120 độ  (LF 120 )
t.fd(50)        #đi thẳng 50    (FD 50)
t.lt(120)       #rẽ trái 120 độ (LF 120 )
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50

t.lt(60)        #rẽ trái 60 độ  (LF 60 )
t.fd(50)        #đi thẳng 50    (FD 50)
t.lt(120)       #rẽ trái 120 độ (LF 120 )
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50

t.lt(60)        #rẽ trái 60 độ  (LF 60 )
t.fd(50)        #đi thẳng 50    (FD 50)
t.lt(120)       #rẽ trái 120 độ (LF 120 )
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50

t.lt(60)        #rẽ trái 60 độ  (LF 60 )
t.fd(50)        #đi thẳng 50    (FD 50)
t.lt(120)       #rẽ trái 120 độ (LF 120 )
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50

t.lt(60)        #rẽ trái 60 độ  (LF 60 )
t.fd(50)        #đi thẳng 50    (FD 50)
t.lt(120)       #rẽ trái 120 độ (LF 120 )
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50

t.lt(60)        #rẽ trái 60 độ  (LF 60 )
t.fd(50)        #đi thẳng 50    (FD 50)
t.lt(120)       #rẽ trái 120 độ (LF 120 )
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50

t.lt(60)        #rẽ trái 60 độ  (LF 60 )
t.fd(50)        #đi thẳng 50    (FD 50)
t.lt(120)       #rẽ trái 120 độ (LF 120 )
t.fd(50)        #đi thẳng 50
t.lt(120)       #rẽ trái 120 độ
t.fd(50)        #đi thẳng 50

#---ĐOẠN NÀY CÓ THỂ BỎ QUA---
x=0                     #tọa độ x = 0
y=250                  #tọa độ y = -350
t.penup()               #nhấc bút lên
t.goto(x,y)             #đặt đầu bút vào tọa độ (x,y)
t.pendown()             #hạ bút xuống
#----------------------------

#VẼ HÌNH 6 
#Hình này khó lắm cô giáo ơi
for i in range (0,38):
    t.fd(i)  #lên 1         
    t.bk(i)  #xuống 1   
    t.rt(5)  #xoay phải 5 
"""
   Làm như thế 38 lần 
   nhưng lần sau sẽ là tiến 2 |lùi 2 |xoay phải 5
                       tiến 3 |lùi 3 |xoay phải 5
                       ...đến lần thứ 38
"""
t.rt(180)               # xoay phải 180 độ
for i in range (0,38):
    t.fd(i) #tiến 1
    t.bk(i) #lùi 1
    t.lt(5) #xoay trái 5
"""
   Làm như thế 38 lần 
   nhưng lần sau sẽ là tiến 2 |lùi 2 |xoay trái 5
                       tiến 3 |lùi 3 |xoay trái 5
                       ...đến lần thứ 38
"""

#---ĐOẠN NÀY CÓ THỂ BỎ QUA---
x=150                    #tọa độ x = 0
y=350                  #tọa độ y = -350
t.penup()               #nhấc bút lên
t.goto(x,y)             #đặt đầu bút vào tọa độ (x,y)
t.pendown()             #hạ bút xuống
#----------------------------

#VẼ HÌNH 7
t.fd(50)
t.lt(120)
t.fd(50)
t.lt(120)
t.fd(50)
t.lt(120)

t.fd(50)

t.fd(50)
t.lt(120)
t.fd(50)
t.lt(120)
t.fd(50)
t.lt(120)

t.fd(50)

t.fd(50)
t.lt(120)
t.fd(50)
t.lt(120)
t.fd(50)
t.lt(120)

#---ĐOẠN NÀY CÓ THỂ BỎ QUA---
t.clearscreen() 
t.speed(0)
#----------------------------

#VẼ HÌNH 35
for alp in range (0,12): #Lặp lại 12 lần thao tác sau
    t.lt(30)                #xoay trái 30 độ
    t.circle(50)            #vẽ hình tròn bán kính 50


#---ĐOẠN NÀY CÓ THỂ BỎ QUA---
t.clearscreen() 
t.speed(0)
#----------------------------

#HÌNH 23
t.fd(300)
t.rt(144)
t.fd(300)
t.rt(144)
t.fd(300)
t.rt(144)
t.fd(300)
t.rt(144)
t.fd(300)
t.rt(144)


#---ĐOẠN NÀY CÓ THỂ BỎ QUA-------------------------------------------------------
t.clearscreen() 
t.speed(0)
#--------------------------------------------------------------------------------


#VẼ HÌNH 22
for alp in range (0,12):        #Lặp lại 12 lần tất cả thao tác
    t.lt(30)                        #xoay trái 30 độ
    for i in range (0,12):          #Lặp lại 12 lần thao các thao tác sau 
        t.lt(30)                        #xoay trái 30 độ
        t.fd(50)                        #tiến tới 50 px


t.mainloop()