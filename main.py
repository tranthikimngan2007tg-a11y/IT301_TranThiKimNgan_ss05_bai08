"""Chương trình menu dòng lệnh gợi ý combo GrabFood. Chạy: python main.py"""
from combo import make_menu, money, parse_budget, count_combos_v1, count_combos_v2, best_combo, benchmark

SIZES = (16, 18, 20)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GRABFOOD - CƠM TẤM PHÚC LỘC THỌ =====")
    print("1. Xem thực đơn")
    print("2. Gợi ý combo sát ngân sách")
    print("3. Đếm số combo trong ngân sách")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    menu = make_menu()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        try:
            choice = int(choice)
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue
        if choice == 1:
            for item_code, name, price in menu:
                print(f"{item_code} | {name} | {money(price)}")
        elif choice in (2, 3):
            if choice == 3:
                print("1. Giải pháp 1  2. Giải pháp 2")
                try:
                    method = input("Chọn giải pháp: ").strip()
                except EOFError:
                    break
                if method not in ("1", "2"):
                    print("Lựa chọn không hợp lệ.")
                    continue

            try:
                budget = parse_budget(input("Ngân sách (đồng): "))
            except EOFError:
                break
            except ValueError:
                print("Lỗi: Ngân sách phải là số nguyên từ 10.000 đến 2.000.000")
                continue

            if choice == 2:
                combo = best_combo(menu, budget)
                if combo:
                    total = sum(item[2] for item in combo)
                    names = ", ".join(item[1] for item in combo)
                    print(f"Combo {money(total)} ({len(combo)} món): {names}")
                else:
                    print("Không có món nào vừa ngân sách.")
            else:
                counter = count_combos_v1 if method == "1" else count_combos_v2
                print(f"Có {counter([item[2] for item in menu], budget)} combo trong {money(budget)}.")
        elif choice == 4:
            print("số món | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for size, v1_ms, v2_ms in benchmark(SIZES):
                print(f"{size} | {v1_ms:.2f} | {v2_ms:.2f}")
        elif choice == 5:
            print("Chúc ngon miệng!")
            break
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
