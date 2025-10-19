# 任务1:打印数字2024
print(2024)

# 任务2:打印字符串 我是mia 【字符串必须放引号里】
print("我是mia")

# 任务3:创建变量year，值为2024，打印变量year【一次定义，多次使用】
year = 2024
print(year)
print(year)
print(year)

'''
任务4:打印
我是mia
2024年，我要减肥

2024年，我要读100本书

2024年，我要去10个城市旅游

今天是 2024 年 02 月 02 日,星期 一 ,今天的天气 晴 ,气温 15.4 度


'''
#print(*objects, sep=' ', end='\n', file=None, flush=False)
#sep='' 设置打印多个内容的分隔符
#end='\n' 设置执行打印后换行
print("我是mia")
print(year,"年，我要减肥",sep='',end="\n\n")
print(year,"年，我要读100本书",sep='',end="\n\n")
print(year,"年，我要去10个城市旅游",sep='',end="\n\n")

year = 2024
month = 2
day = 2
week = "一"
weather = "晴"
temp = 15.4
print(year,"年，我要去10个城市旅游",sep='',end="\n\n")
print("今天是 %d 年 %02d 月 %02d 日,星期 %s ,今天的天气 %s ,气温 %.1f 度"%(year,month,day,week,weather,temp))

# 格式化字符
# print("格式化字符串"%(变量1,变量2...))
## %s 字符串
## %d 有符号十进制整数,%02d表示输出的整数;显示位数,不足的地方使用0补全
## %f 浮点数,%.2f表示小数点后只显示两位
## %% 输出%