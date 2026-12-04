"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    if not bills:
        print("Chưa có hóa đơn nào.")
        return

    for index, amount in enumerate(bills, start=1):
        print(f"{index}. {money(amount)}")

    points = total_points(bills)
    member_tier = tier(points)
    print(f"Điểm: {points} - Hạng: {member_tier}")


def count_menu(bills):
    threshold_text = input("Ngưỡng (đồng): ").strip()
    try:
        threshold = int(threshold_text)
        if threshold <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return

    matched_count = count_big(bills, threshold)
    print(f"Có {matched_count} hóa đơn từ {money(threshold)} trở lên.")


def main():
    bills = make_bills()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_history(bills)
        elif choice == "2":
            amount_text = input("Số tiền hóa đơn (đồng): ")
            try:
                added_amount = add_bill(bills, amount_text)
                new_points = total_points(bills)
                print(f"Đã thêm hóa đơn {money(added_amount)}. Điểm mới: {new_points}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            count_menu(bills)
        elif choice == "4":
            max_bill = largest(bills)
            if max_bill is None:
                print("Chưa có hóa đơn nào.")
            else:
                print(f"Hóa đơn lớn nhất: {money(max_bill)}")
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
