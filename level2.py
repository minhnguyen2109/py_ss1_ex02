"""
    Code cũ:
        print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỔN ---")
        name_patient = input("Nhập tên bệnh nhân : ")
        weight = input("Nhập cân nặng bệnh nhân : ")
        print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
        print("Bệnh nhân : ", name_patient)
        print("Cân nặng đã nhập : ", weight)
        print("CÂNH BÁO - Kiểu dữ liệu dang lưu là : ", type(weight))

    1. Phân tích lỗi
        Luồng thực thi:
            Dòng weight = input("Nhập cân nặng bệnh nhân : ") – người dùng nhập 65.5
            Hàm input() luôn trả về dữ liệu kiểu chuỗi, dù nội dung có là số hay không
            Biến weight lúc này có giá trị "65.5" kiểu str
            Các dòng in ra sau đó: print("Cân nặng đã nhập : ", weight) => hiển thị 65.5 là chuỗi
            Dòng kiểm tra: print(type(weight)) → in ra class str
        
        Đặc điểm của hàm input trong python
            Hàm input() luôn trả về dữ liệu dạng chuỗi, bất kể người dùng nhập số, ký tự hay câu lệnh

        Nguyên nhân nhập dữ liệu là số nhưng in ra kiểu string:
            Hàm input() luôn trả về kiểu dữ liệu string, nếu không ép kiểu thì mặc định sẽ in ra kiểu string
"""
#Code đúng:
print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỔN ---")
name_patient = input("Nhập tên bệnh nhân : ")
weight = float(input("Nhập cân nặng bệnh nhân : "))   

print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân : ", name_patient)
print("Cân nặng đã nhập : ", weight)

print("CẢNH BÁO - Kiểu dữ liệu đang lưu là : ", type(weight))