"""Chương trình menu dòng lệnh hàng chờ hoàn hàng Lazada. Chạy: python main.py"""
from hoan_hang import make_queue, choose, add_request, process, benchmark, rank_v1


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - YÊU CẦU HOÀN HÀNG =====")
    print("1. Xem hàng chờ theo ưu tiên")
    print("2. Thêm yêu cầu")
    print("3. Xử lý k yêu cầu")
    print("4. Chọn giải pháp")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")

def show_menu2():
    print("1. Merge sort tự viết")
    print("2. sorted với khóa tuple")

def choosing():
    show_menu2()
    solution = input("Chọn giải pháp (1-2): ").strip()
    try:
        return choose(solution), solution
    except ValueError as error:
        print(f"Lỗi: {error}")
        return None, None

def show_rows(rows):
    """Có sẵn. In từng dòng "1. RT1006 | VIP | chờ 4 ngày | 300k"."""
    for k, (code, vip, days, value) in enumerate(rows, 1):
        print("%d. %s | %s | chờ %d ngày | %dk" % (k, code, "VIP" if vip else "thường", days, value))

def add_something_in(queue):
    code_in = input("Mã yêu cầu: ")
    vip_riel = input("Khách VIP (c/k): ")
    waiting_day = input("Số ngày chờ: ")
    price_text = input("Giá trị đơn (nghìn đồng): ")
    try:
        result = add_request(queue, code_in, vip_riel, waiting_day, price_text)
    except ValueError as error:
        return f"Lỗi: {error}"
    return f"Đã thêm {result}"

def take_k_solution(queue):
    k_text = input("Số yêu cầu: ")
    try:
        processed = process(queue, k_text, current_rank)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print("Đã xử lý:")
    show_rows(processed)
    print("Còn %d yêu cầu" % len(queue))

def benchmarks():
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    rows = benchmark()
    for r in rows:
        print("%.0f | %.1f | %.1f" % r)

def main():
    """Vòng lặp menu; bắt đầu với giải pháp 1; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    global current_rank
    queue = make_queue()
    current_rank = rank_v1
    while True:
        show_menu()
        try:
            action = int(input("Chọn chức năng (1-6): "))
            match action:
                case 1:
                    show_rows(current_rank(queue))
                case 2:
                    print(add_something_in(queue))
                case 3:
                    take_k_solution(queue)
                case 4:
                    show_menu2()
                    solution = input("Chọn giải pháp (1-2): ").strip()
                    try:
                        current_rank = choose(solution)
                        print("Đang dùng giải pháp %s" % solution)
                    except ValueError as error:
                        print("Lỗi: %s" % error)
                case 5:
                    benchmarks()
                case 6:
                    print("Tạm biệt!")
                    break 
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")

if __name__ == "__main__":
    main()
