# import math
# from turtle import *
#
# def heart_a(n):
#     return 15 * math.sin(n) ** 3
#         math.cos(2*n)
#         math.cos(3*n)
#         math.cos(4*n)
#
# def heart_b(n):
#     return 12 *math.cos(n)-5
# speed(0)
# bgcolor('black')
# penup()
# goto(-75,-80)
# pendown()
# color('white')
# style= ("arial", 70, "bold",)
# write("Seni sevaman",font=style,)
#
# for i  in range (370):
#     goto(heart_a(i)*15,
#          header_b(i)*15)
#     for j in range(1)
#         color("red")
# hideturtle()

import math
from turtle import *

def heart_a(n):
    return 15 * math.sin(n) ** 3

def heart_b(n):
    return 13 * math.cos(n) - 5 * math.cos(2 * n) - 2 * math.cos(3 * n) - math.cos(4 * n)

speed(0)
bgcolor('black')
penup()
goto(-75, -80)
pendown()
color('white')
style = ("Arial", 70, "bold")
write("13",  font=style)
penup()
goto(0, 0)
pendown()
color("red")

for i in range(370):
    goto( heart_a(i) * 15,
         heart_b(i) * 15)

hideturtle()
done()
