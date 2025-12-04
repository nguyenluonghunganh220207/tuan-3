a = int(input('nhap diem a : '))
b = int(input('nhap diem b : '))
c = int(input('nhap ban kinh : '))
d = int(input('nhap diem d : '))
e = int(input('nhap diem e: '))
IA = ((d-a)^2 + (e-b)^2) ** 0.5
if IA <= c : 
    print('diem A nam trong duong tron')
else : 
    print('diem A nam ngoai duong tron')