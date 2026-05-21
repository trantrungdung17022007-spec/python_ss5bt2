branches = 3
classes = 3

for i in range(branches):   
    print(f"\n--- Chi nhánh {i+1} ---")
    
    total_students = 0   # ✅ 
    
    for j in range(classes):  
        students = int(input(f"Nhập số học viên lớp {j+1}: "))
        total_students += students
    
    print(f"Tổng học viên chi nhánh {i+1}: {total_students}")