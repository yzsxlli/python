# 浮点数的计算
num1 = 1
num2 = 3
num3 = num1/num2
print(num3)
print(type(num3))

# 四舍五入round
print("-"*7+"四舍五入round"+"-"*7)
num3 = round(num3,2)
print(num3)
print(type(num3))

import math
# 向上取整 ceil
num4 = math.ceil(num3)
print("-"*7+"向上取整 ceil"+"-"*7)
print("向上取整的结果是",num4)

# 向下取整 floor
num5 =math.floor(num3)
print("-"*7+"向下取整 floor"+"-"*7)
print("向下取整的结果是",num5)


# 布尔类型只有True、False
# 只做真假判断，首字母大写
print("-"*7+"布尔类型只有True、False"+"-"*7)
a = True
b = False
print(bool(a))
print(bool(b))

