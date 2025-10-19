# input()的使用
name = input("请输入你的名字")
print(name)
age = input("请输入你的年龄")
#print(type(age))
#类型转换
age = int(age)
year = 2024
birth = year-age
print("你出生年份是",birth)
#print("你的出生年份是%d%（year - age）