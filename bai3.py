"""

 EDGE CASES CẦN XỬ LÝ

- Mã bệnh nhân bị trùng.
- Mã bệnh nhân rỗng.
- Tên bệnh nhân rỗng.
- Giới tính không hợp lệ.
- Mã bệnh nhân không tồn tại.
- Chẩn đoán bệnh rỗng.
- Từ khóa tìm kiếm rỗng.
- Nhập sai lựa chọn menu.
- Danh sách bệnh nhân rỗng.

Bước 1:
    Hiển thị menu.

Bước 2:
    Nhận lựa chọn từ người dùng.

Bước 3:
    Gọi hàm tương ứng.

        1 -> display_patients()

        2 -> add_patient()

        3 -> update_diagnosis()

        4 -> search_by_disease()

        5 -> Thoát chương trình

Bước 4:
    Lặp lại cho đến khi người dùng chọn 5.
"""

patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def validate_gender(gender_input):
    gender_input = gender_input.strip().lower()
    return gender_input == "nam" or gender_input == "nu"

def find_patient_index(patient_list, patient_id):
    patient_id = patient_id.strip().upper()

    for index in range(len(patient_list)):
        if patient_list[index][0] == patient_id:
            return index

    return -1

def display_patients(patient_list):
    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")

    for index in range(len(patient_list)):
        patient = patient_list[index]
        print(f"{index + 1}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}")

def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if len(patient_id) == 0:
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    patient_name = input("Nhập tên bệnh nhân: ").strip().title()

    if len(patient_name) == 0:
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        gender = input("Nhập giới tính Nam/Nu: ")

        if validate_gender(gender):
            gender = gender.strip().capitalize()
            break

        print("Giới tính không hợp lệ, vui lòng nhập lại!")

    diagnosis = input("Nhập chẩn đoán bệnh: ").strip().capitalize()

    patient = [patient_id, patient_name, gender, diagnosis]
    patient_list.append(patient)

    print("Tiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    if len(patient_id) == 0:
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, patient_id)

    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id}!")
        return

    print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")

    new_diagnosis = input("Nhập chẩn đoán mới: ").strip().capitalize()

    if len(new_diagnosis) == 0:
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[index][3] = new_diagnosis
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    keyword = input("Nhập từ khóa tên bệnh: ").strip()

    if len(keyword) == 0:
        print("Từ khóa tìm kiếm không được để trống!")
        return

    count = 0

    print("Kết quả tìm kiếm:")

    for patient in patient_list:
        if keyword.lower() in patient[3].lower():
            count += 1
            print(f"{count}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}")

    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

def show_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
    print("1. Hiển thị danh sách bệnh nhân")
    print("2. Tiếp nhận bệnh nhân mới")
    print("3. Cập nhật chẩn đoán bệnh theo mã BN")
    print("4. Tìm kiếm và thống kê theo tên bệnh")
    print("5. Thoát chương trình")
    print("===========================================")

while True:
    show_menu()
    choice = input("Nhập lựa chọn của bạn: ")
    match choice:
        case "1":
            display_patients(patients)
        case "2":
            add_patient(patients)
        case "3":
            update_diagnosis(patients)
        case "4":
            search_by_disease(patients)
        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")