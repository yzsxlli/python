# 转换为整数 int
# 字符串str--》 int
# 纯数字的字符串
print("-"*7,"转换为整数 int","-"*7)
s = "2024"
print(s)
n = int(s)
print(n)
print(type(s),type(n))
s1 = "223"
print(int(s1))
print("-"*7,"带字母的，有小数点的都不能转整数int，会报错，不能直接用","-"*7)
# 带字母的，有小数点的都不能转整数int，会报错，不能直接用
# print(int("aaa223"))
# print(int("2.23"))
#浮点数float --》整数
print("-"*7,"去掉引号,浮点数可以转整数","-"*7)
print(int(2.23))#去掉引号的浮点数可以转整数
# 布尔 bool --》整数
print("-"*7,"布尔 bool转整数，True-1，False-0","-"*7)
s2,s3 = True,False
print(int(s2))
print(int(s3))

# 转换为浮点数 float
print("-"*7,"转换为浮点数 float","-"*7)
#字符串str--》浮点数float
print(float(s))
#整数int--》浮点数float
print(float("324.6")) # 字符串中有没有小数点都行
print(float(n))
#布尔 bool--》浮点数float
print(float(s2),float(s3))

# 转换为布尔 bool
print("-"*7,"转换为布尔 bool","-"*7)
#字符串str--》布尔 bool
print("-"*7,"有内容就为真","-"*7)
print(bool("321www")) #有内容就为真
print("-"*7,"无内容就为假","-"*7)
# 空串
# 空格也是有内容
print(bool("")) #无内容就为假
#整数int--》布尔 bool
print("-"*7,"整数int--》布尔 bool","-"*7)
print(bool(1))
print(bool(0))
# 浮点数float--》布尔 bool
print("-"*7,"浮点数float--》布尔 bool","-"*7)
print(bool(1.0))
print(bool(0.0))
# 转换为字符串 str
print("-"*7,"转换为字符串 str","-"*7)
#整数int--》字符串 str
print(str(n))
print(type(str(n)))
# 浮点数float--》字符串 str
f = 5.3
print(str(f))
print(type(str(f)))
#布尔 bool--》字符串 str
print(str(s2))
print(type(str(s2)))
print(str(s3))
print(type(str(s3)))

# 进制的转换
s = "10"
print(int(s,2))
s = "1a"
print(int(s,16))


