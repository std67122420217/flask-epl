from epl import create_app

# 1. สร้างตัวแปร app โดยเรียกใช้ฟังก์ชัน create_app() ที่เราเขียนไว้ใน __init__.py
app = create_app()

# 2. สั่งให้ Flask เริ่มรันเซิร์ฟเวอร์ (เปิดโหมด Debug จะได้เห็น Error ชัดๆ เวลาโค้ดมีปัญหา)
if __name__ == '__main__':
    app.run(debug=True)