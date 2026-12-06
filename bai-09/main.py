"""Chương trình menu dòng lệnh thưởng chuỗi ngày mua Bách Hóa Xanh. Chạy: python main.py"""
from chuoi_ngay import make_days, make_big_days, to_text, report_fast, add_day, benchmark, slow_fails

SIZES = (200, 400, 800)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BÁCH HÓA XANH - THƯỞNG CHUỖI NGÀY MUA =====")
    print("1. Xem các ngày mua gần nhất")
    print("2. Ghi ngày mua")
    print("3. Báo cáo chuỗi và điểm thưởng")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def _view_recent_days(days):
    """Chức năng 1: In k ngày mua gần nhất (mới nhất trước)."""
    raw_k = input("Số ngày cần xem: ").strip()
    try:
        k = int(raw_k)
    except ValueError:
        print("Lỗi: Số ngày phải là số nguyên dương")
        return

    if k <= 0:
        print("Lỗi: Số ngày phải là số nguyên dương")
        return

    if not days:
        print("Chưa có ngày mua nào.")
        return

    selected = days[-k:][::-1]
    print(", ".join(to_text(day) for day in selected))


def _record_new_day(days):
    """Chức năng 2: Ghi thêm ngày mua mới và in chuỗi hiện tại."""
    raw_date = input("Ngày mua (YYYY-MM-DD): ")
    try:
        recorded_ordinal = add_day(days, raw_date)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    _, current_streak, _ = report_fast(days)
    print(f"Đã ghi {to_text(recorded_ordinal)}. Chuỗi hiện tại: {current_streak} ngày.")


def _show_report(days):
    """Chức năng 3: In báo cáo chuỗi dài nhất, chuỗi hiện tại và điểm thưởng."""
    longest, current, points = report_fast(days)
    print(f"Chuỗi dài nhất: {longest} ngày | Chuỗi hiện tại: {current} ngày | Điểm thưởng: {points}")


def _run_benchmark():
    """Chức năng 4: Đo thời gian chạy bản cũ và bản mới, kiểm tra 3.000 ngày với bản cũ."""
    print("n | bản cũ (ms) | bản mới (ms)")
    for n, slow_ms, fast_ms in benchmark(SIZES, number=1):
        print(f"{n} | {slow_ms:.3f} | {fast_ms:.3f}")

    if slow_fails(3000):
        print("Bản cũ với 3000 ngày: gặp RecursionError")
    else:
        print("Bản cũ với 3000 ngày: không gặp RecursionError")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    days = make_days()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            _view_recent_days(days)
        elif choice == "2":
            _record_new_day(days)
        elif choice == "3":
            _show_report(days)
        elif choice == "4":
            _run_benchmark()
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()