# 索引
# s = "hello，world"
#      012345   -2-1
s = "hello，world"
print("-"*7,"索引","-"*7)
print(s[0],s[-5])
print(s[1],s[-4])
print(s[2],s[-3])
# 切片 变量名[起始索引:结束索引 + 1:步数]
# 步数默认为1，可省略不写
# 起始索引默认为0，可省略不写。
print(s[0:4]) # 包头不包尾
# wor
print("-"*7,"wor","-"*7)
print(s[-5:-2])
print(s[6:9])

print(s[0:9:1])
print(s[0:9:2])
s2 = "0123456789"
print(s2[0:10:2])
print(s2[:10:2])
# 字符串反转
print("-"*7+"字符串反转"+"-"*7)
print(s2[-1:-11:-1])
print(s2[::-1])

