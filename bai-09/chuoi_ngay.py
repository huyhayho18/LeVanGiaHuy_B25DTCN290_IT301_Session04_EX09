"""Nghiệp vụ thưởng chuỗi ngày mua hàng của khách thân thiết Bách Hóa Xanh.

Lịch sử là list các ngày mua (số nguyên: số thứ tự ngày, date.toordinal()), tăng dần, không trùng.
Một "chuỗi" là các ngày mua liên tiếp nhau (ngày sau = ngày trước + 1). Mỗi ngày mua được điểm bằng độ dài chuỗi
tính đến ngày đó, tối đa 7 điểm.
"""
import timeit
from datetime import date

SAMPLE_DAYS = [date(2026, 11, d).toordinal() for d in (1, 2, 3, 5, 6, 10, 11, 12, 13)]


def make_days():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_DAYS[:]


def make_big_days(n):
    """Có sẵn. Lịch sử giả lập n ngày mua."""
    start = date(2020, 1, 1).toordinal()
    return [start + k + k // 9 for k in range(n)]


def to_text(day):
    """Có sẵn. Số thứ tự ngày -> "2026-11-13"."""
    return date.fromordinal(day).isoformat()


def _streak_end(days):
    """Có sẵn. Độ dài chuỗi ngày liên tiếp kết thúc ở phần tử cuối cùng của days."""
    if not days:
        return 0
    streak = 1
    for i in range(len(days) - 1, 0, -1):
        if days[i] == days[i - 1] + 1:
            streak += 1
        else:
            break
    return streak


def report_slow(days):
    """Có sẵn. Bản cũ đang chạy, KHÔNG sửa. Trả về (chuỗi dài nhất, chuỗi hiện tại kết thúc ở ngày cuối, tổng điểm);
    lịch sử rỗng trả (0, 0, 0)."""
    if not days:
        return 0, 0, 0
    longest, _, points = report_slow(days[:-1])
    current = _streak_end(days)
    return max(longest, current), current, points + min(current, 7)


def report_fast(days):
    """Cùng kết quả với report_slow; một lượt duyệt; 100.000 ngày trong 1 giây, không RecursionError.
    Không gọi report_slow, không đổi giới hạn đệ quy, không làm đổi days."""
    if not days:
        return 0, 0, 0

    current_streak = 1
    longest_streak = 1
    total_points = min(current_streak, 7)

    for idx in range(1, len(days)):
        if days[idx] == days[idx - 1] + 1:
            current_streak += 1
        else:
            current_streak = 1

        if current_streak > longest_streak:
            longest_streak = current_streak

        total_points += min(current_streak, 7)

    return longest_streak, current_streak, total_points


def add_day(days, text):
    """Ghi ngày mua "YYYY-MM-DD" vào cuối lịch sử, trả về số thứ tự ngày. Lỗi (lịch sử giữ nguyên):
    "Ngày phải có dạng YYYY-MM-DD", "Ngày mua phải sau ngày mua gần nhất (<YYYY-MM-DD>)"."""
    cleaned = text.strip() if isinstance(text, str) else ""
    parts = cleaned.split("-")
    if len(parts) != 3 or any(not part.isdigit() for part in parts):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD")

    year_str, month_str, day_str = parts
    if len(year_str) != 4 or len(month_str) != 2 or len(day_str) != 2:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD")

    try:
        parsed_date = date(int(year_str), int(month_str), int(day_str))
    except ValueError as error:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD") from error

    ordinal_day = parsed_date.toordinal()
    if days and ordinal_day <= days[-1]:
        raise ValueError(f"Ngày mua phải sau ngày mua gần nhất ({to_text(days[-1])})")

    days.append(ordinal_day)
    return ordinal_day


def benchmark(sizes, number=3):
    """Với từng n trong sizes, trên make_big_days(n): đo bằng timeit một lần report_slow và report_fast (ms).
    Trả về list bộ (n, ms bản cũ, ms bản mới)."""
    results = []
    for n in sizes:
        sample_days = make_big_days(n)
        slow_seconds = timeit.timeit(lambda: report_slow(sample_days), number=number)
        fast_seconds = timeit.timeit(lambda: report_fast(sample_days), number=number)
        results.append((n, slow_seconds * 1000, fast_seconds * 1000))
    return results


def slow_fails(n):
    """True nếu report_slow trên make_big_days(n) gặp RecursionError."""
    sample_days = make_big_days(n)
    try:
        report_slow(sample_days)
        return False
    except RecursionError:
        return True