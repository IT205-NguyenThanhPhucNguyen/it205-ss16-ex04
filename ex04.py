patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]
patient = [pt.split("-") for pt in patient_records]

def check_space(prompt):
    while True:
        value = input (prompt)
        if len(value) == 0:
            print ("Không được để trống!")
        else:
            return value.strip()
        
def change_into_int(prompt):
    while True:
        value = check_space(prompt)
        if value.isdigit() == True:
            value = int(value)
            if value > 0 and (value > 1900 and value <= 2026):
                return value
            else:
                print ("Năm sinh không hợp lệ!")
        else:
            print ("Dữ liệu đầu vào không hợp lệ!")


def check_duplicate_id(prompt):
    list_id = [p [0] for p in patient]
    while True:
        value = check_space(prompt).strip().upper()
        if value.startswith("BN") == False:
            print ("Mã bệnh nhân phải bắt đầu bằng BN")
        elif value in list_id:
            print ("Mã bệnh nhân đã tồn tại!")
        else:
            return value.strip()
        

def display_records():
    if len(patient_records) == 0:
        print ("Hệ thống hiện chưa có hồ sơ nào.")
    else:
        print ("--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
        patient = [pt.split("-") for pt in patient_records]
        for i, p in enumerate (patient, start=1):
            print (f"{i}. {p[0]} {p[1]:<15} | Năm sinh: {p[2]} | Chẩn đoán: {p[3]}")
        print ("--------------------------------------------------------------------------")


def add_patient():
    print ("--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    id_patient = check_duplicate_id("Nhập mã bệnh nhân: ")
    patient_name = check_space("Nhập tên bệnh nhân: ")
    birth_day = change_into_int("Nhập năm sinh: ")
    diagnosis_input = check_space("Nhập chẩn đoán: ")
    new_patient = f"{id_patient.upper()}-{patient_name.title()}-{birth_day}-{diagnosis_input.title()}"
    patient_records.append(new_patient)
    print ("Thêm hồ sơ bệnh nhân thành công!")
    print ("Dữ liệu mới được lưu:")
    print (new_patient)


def update_diagnosis():
    if len(patient_records) == 0:
        print ("Hệ thống hiện chưa có hồ sơ nào.")
    else:
        flag = False
        print ("--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
        id_find = check_space("Nhập mã bệnh nhân cần cập nhật: ").upper()
        print()
        for p in patient:
            if id_find == p[0]:
                flag = True
                print (f"Tìm thấy bệnh nhân: {p[1]}")
                print (f"Chẩn đoán hiện tại: {p[3]}")
                change_diagnosis = check_space("Nhập chẩn đoán mới: ")
                p[3] = change_diagnosis
                print ()
                print ("Cập nhật chẩn đoán thành công")
                print ("Dữ liệu mới được lưu:")
                print (f"{p[0]}-{p[1]}-{p[2]}-{p[3]}")
                break
        if flag == False:
            print (f"Không tìm thấy bệnh nhân mang mã {id_find}!")

def generate_age_report():
    if len(patient_records) == 0:
        print ("Hệ thống hiện chưa có hồ sơ nào.")
    else:
        count_young = 0
        count_middle = 0
        count_old = 0
        age_container = [2026 - int(p[2]) for p in patient]
        for age in age_container:
            if age < 16:
                count_young += 1
            elif age >= 16 and age <= 60:
                count_middle += 1
            else:
                count_old += 1
        print ("--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
        print (f"Trẻ em: {count_young} bệnh nhân")
        print (f"Trưởng thành: {count_middle} bệnh nhân")
        print (f"Người cao tuổi: {count_old} bệnh nhân")


def main():
    while True:
        print (""" 
            ===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====
        1. Xem danh sách hồ sơ bệnh án
        2. Thêm hồ sơ bệnh nhân mới
        3. Cập nhật chẩn đoán theo Mã BN
        4. Báo cáo phân loại theo độ tuổi
        5. Thoát chương trình
        ==================================================""")

        choice = input("Chọn chức năng (1-5): ")
        match choice:
            case "1":
                display_records()
            case "2":
                add_patient()
            case "3":
                update_diagnosis()
            case "4":
                generate_age_report()
            case "5":
                print ("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case _:
                print ("Lựa chọn không hợp lệ!")
main()