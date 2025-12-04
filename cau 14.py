a = int(input('nhap a: '))
b = int(input('nhap b: '))
if a == 0 and b != 0 : 
    print('vo nghiem')
elif a == 0 and b == 0 :
    print('vo so nghiem ')
x = (0-b)/a 
nghiem = round(x,2)
print('nghiem la: ',nghiem)
