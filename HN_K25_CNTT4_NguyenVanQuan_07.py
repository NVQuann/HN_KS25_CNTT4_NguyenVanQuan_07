transactions = [
    {
        "id": "TX001",
        "content": "Thu tien ban hang thang 5",
        "type": "Thu",
        "amount": 25000000,
        "tax": 10,
        "real_amount": 27500000,
        "category": "Lon"
    },
    {
        "id": "TX002",
        "content": "Chi tien mat bang",
        "type": "Chi",
        "amount": 12000000,
        "tax": 8,
        "real_amount": 12960000,
        "category": "Lon"
    }
]


def calculate_real_amount(amount, tax):
    return amount * (1 + tax / 100)


def classify(real_amount):
    if real_amount < 2000000:
        return "Nho"
    elif real_amount < 10000000:
        return "Vua"
    elif real_amount < 50000000:
        return "Lon"
    return "Rat lon"


def display_header():
    print(
        f"{'Ma TX':<10}"
        f"{'Noi dung':<35}"
        f"{'Loai':<10}"
        f"{'Tien goc':<15}"
        f"{'Thue %':<10}"
        f"{'Tien thuc te':<18}"
        f"{'Quy mo':<15}"
    )


def display_transactions(data):
    if not data:
        print("Danh sach giao dich rong!")
        return
    display_header()
    for tx in data:
        print(
            f"{tx['id']:<10}"
            f"{tx['content']:<35}"
            f"{tx['type']:<10}"
            f"{tx['amount']:<15,.0f}"
            f"{tx['tax']:<10}"
            f"{tx['real_amount']:<18,.0f}"
            f"{tx['category']:<15}"
        )


def add_transaction():
    print("\nTHEM GIAO DICH")
    tx_id = input("Nhap ma giao dich: ").strip()
    if not tx_id:
        print("Ma giao dich khong duoc rong!")
        return
    if any(tx["id"] == tx_id for tx in transactions):
        print("Ma giao dich da ton tai!")
        return
    content = input("Nhap noi dung: ").strip()
    if not content:
        print("Noi dung khong duoc rong!")
        return
    tx_type = input("Nhap loai (Thu/Chi): ").title()
    if tx_type not in ["Thu", "Chi"]:
        print("Loai giao dich khong hop le!")
        return
    try:
        amount = float(input("Nhap so tien: "))
        if amount <= 0:
            print("So tien phai > 0")
            return
        tax = float(input("Nhap thue suat (%): "))
        if tax < 0:
            print("Thue suat phai >= 0")
            return
    except ValueError:
        print("Du lieu khong hop le!")
        return
    real_amount = calculate_real_amount(amount, tax)
    category = classify(real_amount)
    transactions.append({
        "id": tx_id,
        "content": content,
        "type": tx_type,
        "amount": amount,
        "tax": tax,
        "real_amount": real_amount,
        "category": category
    })
    print("Them giao dich thanh cong!")


def update_transaction():
    tx_id = input("Nhap ma giao dich can cap nhat: ").strip()
    tx = next((item for item in transactions if item["id"] == tx_id),None)
    if not tx:
        print("Khong tim thay giao dich!")
        return

    content = input("Nhap noi dung moi: ").strip()

    if not content:
        print("Noi dung khong duoc rong!")
        return

    tx_type = input("Nhap loai moi (Thu/Chi): ").title()

    if tx_type not in ["Thu", "Chi"]:
        print("Loai giao dich khong hop le!")
        return

    try:
        amount = float(input("Nhap so tien moi: "))
        if amount <= 0:
            print("So tien phai > 0")
            return

        tax = float(input("Nhap thue suat moi: "))
        if tax < 0:
            print("Thue suat phai >= 0")
            return

    except ValueError:
        print("Du lieu khong hop le!")
        return

    tx["content"] = content
    tx["type"] = tx_type
    tx["amount"] = amount
    tx["tax"] = tax
    tx["real_amount"] = calculate_real_amount(amount, tax)
    tx["category"] = classify(tx["real_amount"])
    print("Cap nhat thanh cong!")


def delete_transaction():
    tx_id = input("Nhap ma giao dich can xoa: ").strip()
    tx = next((item for item in transactions if item["id"] == tx_id),None)
    if not tx:
        print("Khong tim thay giao dich!")
        return
    confirm = input("Ban co chac muon xoa giao dich tai chinh nay khong? (Y/N): ").upper()
    if confirm == "Y":
        transactions.remove(tx)
        print("Xoa thanh cong!")
    else:
        print("Da huy thao tac xoa!")


def search_by_id():
    tx_id = input("Nhap ma giao dich: ").strip()

    result = [
        tx for tx in transactions
        if tx["id"] == tx_id
    ]

    if result:
        display_transactions(result)
    else:
        print("Khong tim thay giao dich!")


def search_by_content():
    keyword = input("Nhap tu khoa: ").strip().lower()

    result = [
        tx for tx in transactions
        if keyword in tx["content"].lower()
    ]

    if result:
        display_transactions(result)
    else:
        print("Khong tim thay giao dich!")


def search_transaction():
    print("""
        1. Tim theo ma giao dich
        2. Tim theo noi dung
        """)

    choice = input("Lua chon: ")

    if choice == "1":
        search_by_id()

    elif choice == "2":
        search_by_content()

    else:
        print("Lua chon khong hop le!")


def statistics():
    small = 0
    medium = 0
    large = 0
    very_large = 0

    for tx in transactions:

        if tx["category"] == "Nho":
            small += 1

        elif tx["category"] == "Vua":
            medium += 1

        elif tx["category"] == "Lon":
            large += 1

        elif tx["category"] == "Rat lon":
            very_large += 1

    print("THONG KE GIAO DICH THEO QUY MO")

    print(f"Nho: {small}")
    print(f"Vua: {medium}")
    print(f"Lon: {large}")
    print(f"Rat lon: {very_large}")

def main():
    while True:

        print(f"""
        QUAN LY TAI CHINH DONG TIEN
        
        1. Hien thi danh sach giao dich
        2. Them giao dich moi
        3. Cap nhat giao dich
        4. Xoa giao dich
        5. Tim kiem giao dich
        6. Thong ke quy mo giao dich
        7. Thoat

        """)

        choice = input("Nhap lua chon: ")

        match choice:

            case "1":
                display_transactions(transactions)

            case "2":
                add_transaction()

            case "3":
                update_transaction()

            case "4":
                delete_transaction()

            case "5":
                search_transaction()

            case "6":
                statistics()

            case "7":
                print("Cam on ban da su dung chuong trinh!")
                break

            case _:
                print("Lua chon khong hop le!")

main()