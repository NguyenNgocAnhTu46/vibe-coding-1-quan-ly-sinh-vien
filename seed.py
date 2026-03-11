import sqlite3
import random

def seed_data():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    # Thêm dữ liệu lớp học
    classes = [
        ('C01', 'Khoa học máy tính 1', 'Nguyen Van A'),
        ('C02', 'Hệ thống thông tin', 'Tran Thi B'),
        ('C03', 'Kỹ thuật phần mềm', 'Le Van C')
    ]
    cursor.executemany('INSERT OR IGNORE INTO classes VALUES (?, ?, ?)', classes)

    # Thêm dữ liệu sinh viên mẫu
    majors = ["Công nghệ thông tin", "Kinh tế", "Marketing", "Thiết kế đồ họa"]
    students = []
    for i in range(1, 16):
        students.append((
            f'SV{i:03d}',
            f'Sinh viên {i}',
            random.randint(2000, 2005),
            random.choice(majors),
            round(random.uniform(2.5, 4.0), 2),
            random.choice(['C01', 'C02', 'C03'])
        ))
    
    cursor.executemany('INSERT OR IGNORE INTO students VALUES (?, ?, ?, ?, ?, ?)', students)
    
    conn.commit()
    conn.close()
    print("Đã sinh dữ liệu mẫu thành công!")

if __name__ == "__main__":
    seed_data()