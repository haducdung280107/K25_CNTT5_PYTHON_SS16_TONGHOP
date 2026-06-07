blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]

def display():
    print("""
=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình
========================================
""")

def validate_input_number(text):
    while True:
        try:
            value = int(input(text))
            return value
        except ValueError:
            print("Lỗi: Vui lòng chỉ nhập số nguyên!")

def validate_input_string(text):
    while True:
        value = input(text).strip()
        if value == "":
            print("Không được để trống!")
            continue
        return value

def display_inventory(inventory):
    if len(inventory) == 0:
        print("Kho máu rỗng!")
        return

    total_volume = 0

    print("\n--- DANH SÁCH KHO MÁU ---")
    print(f"{'Mã Túi':<8} | {'Người Hiến':<20} | {'Nhóm Máu':<10} | {'Thể Tích':<10} | {'Ngày Hết Hạn'}")
    print("-" * 80)

    for blood in inventory:
        data = blood.split("-")

        bag_id = data[0]
        donor = data[1]
        volume = data[-2]
        expiry = data[-1]
        blood_type = "-".join(data[2:-2])

        total_volume += int(volume)

        print(
            f"{bag_id:<8} | "
            f"{donor:<20} | "
            f"{blood_type:<10} | "
            f"{volume + ' ml':<10} | "
            f"{expiry}"
        )

    print("-" * 80)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml")

def add_blood_bag(inventory):

    while True:
        id_blood = validate_input_string(
            "Nhập mã túi máu mới: "
        ).upper()

        exist = False

        for blood in inventory:
            if blood.split("-")[0] == id_blood:
                exist = True
                print("Mã túi máu đã tồn tại!")
                break

        if not exist:
            break

    name = validate_input_string(
        "Nhập tên người hiến máu: "
    ).title()

    blood_group = validate_input_string(
        "Nhập nhóm máu: "
    ).upper()

    blood_volume = validate_input_number(
        "Nhập thể tích máu: "
    )

    expiry = validate_input_string(
        "Nhập ngày hết hạn: "
    )

    new_blood = "-".join([
        id_blood,
        name,
        blood_group,
        str(blood_volume),
        expiry
    ])

    inventory.append(new_blood)

    print("Thêm thành công!")

def update_expiry(inventory):

    id_blood = validate_input_string(
        "Nhập mã túi máu cần sửa: "
    ).upper()

    for i in range(len(inventory)):

        data = inventory[i].split("-")

        if data[0] == id_blood:

            new_expiry = validate_input_string(
                "Nhập ngày hết hạn mới: "
            )

            data[-1] = new_expiry

            inventory[i] = "-".join(data)

            print("Cập nhật thành công!")
            return

    print("Không tìm thấy túi máu!")

def delete_blood_bag(inventory):

    id_blood = validate_input_string(
        "Nhập mã túi máu cần xuất/hủy: "
    ).upper()

    for blood in inventory:

        data = blood.split("-")

        if data[0] == id_blood:

            inventory.remove(blood)

            print("Đã xóa túi máu khỏi kho!")
            return

    print("Không tìm thấy túi máu!")

while True:

    display()

    choice = validate_input_number(
        "Nhập lựa chọn: "
    )

    match choice:

        case 1:
            display_inventory(
                blood_inventory
            )

        case 2:
            add_blood_bag(
                blood_inventory
            )

        case 3:
            update_expiry(
                blood_inventory
            )

        case 4:
            delete_blood_bag(
                blood_inventory
            )

        case 5:
            print(
                "Thoát chương trình thành công!"
            )
            break

        case _:
            print(
                "Lựa chọn không hợp lệ!"
            )