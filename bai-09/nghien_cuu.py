"""Nghiên cứu mở rộng: đệ quy đuôi tính chuỗi hiện tại và đối chiếu với report_fast."""
import sys
from chuoi_ngay import make_big_days, report_fast


def current_streak_tail(days, index=None, acc=0):
    """Tính chuỗi ngày mua liên tiếp kết thúc ở cuối danh sách bằng đệ quy đuôi."""
    if not days:
        return 0
    if index is None:
        return current_streak_tail(days, len(days) - 1, 1)
    if index == 0:
        return acc
    if days[index] == days[index - 1] + 1:
        return current_streak_tail(days, index - 1, acc + 1)
    return acc


def main():
    print("Phiên bản Python:", sys.version.split()[0])
    print("sys.getrecursionlimit():", sys.getrecursionlimit())

    big_days = make_big_days(5000)
    _, fast_current, _ = report_fast(big_days)
    print("Chuỗi hiện tại (report_fast trên 5.000 ngày):", fast_current)

    try:
        tail_current = current_streak_tail(big_days)
        print("Chuỗi hiện tại (đệ quy đuôi trên 5.000 ngày):", tail_current)
    except RecursionError as error:
        print("Đệ quy đuôi trên 5.000 ngày gặp RecursionError:", error)


if __name__ == "__main__":
    main()