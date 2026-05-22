num_employees = int(input("Nhập số lượng nhân viên: "))

for i in range (num_employees):
     print("--- thong tin nhân viên ---")
     name = input('Nhap ten nhan vien: ')
     day = int(input('Nhap so ngay lam: '))

     if day < 0 or day > 22:
          print('du lieu khong hop le')
          continue
     if day == 0:
          print(f"{name}: nhân viên nghỉ toàn bộ tháng")
          continue
     
     print(f'{name}: ', end = '')
     for j in range (day):
          print('*', end = '')
     print()

     if day >= 18:
        print("Làm việc chăm chỉ")
     elif day < 10:
        print("Làm việc ít")
     else:
        print("Làm việc bình thường")

  
     



