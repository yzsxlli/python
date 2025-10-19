# 整数的变量定义
# 整数为正
num1 = 10
print(num1)
print(type(num1))

# 整数为负数
num2 = -10
print(num2)
# 查看变量的数据类型
print(type(num2))

# 输入一个数字计算
num3 = input("请输入一个数字") #input输入的都是字符串格式 str
print(type(num3))
num3 = int(num3) + 10 #转换格式为整数 int
print(num3)