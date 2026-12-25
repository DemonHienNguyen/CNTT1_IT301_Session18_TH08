"""Hàng chờ xử lý yêu cầu hoàn hàng của Lazada: hai giải pháp xếp ưu tiên nhiều tiêu chí, đổi giải pháp, đo so sánh."""
import random
import timeit


def make_queue():
    """Có sẵn. Dữ liệu mẫu: list (mã, khách VIP, số ngày chờ, giá trị đơn nghìn đồng) theo thứ tự gửi yêu cầu."""
    return [("RT1001", False, 5, 450), ("RT1002", True, 2, 1200), ("RT1003", False, 5, 980),
            ("RT1004", True, 2, 1200), ("RT1005", False, 7, 150), ("RT1006", True, 4, 300)]


def comes_first(x, y):
    """True nếu yêu cầu x đứng trước hoặc ngang y: VIP trước, chờ lâu trước, giá trị lớn trước, mã nhỏ trước.

    So từng tiêu chí bằng if, không dựng tuple khóa.
    """
    # raise NotImplementedError
    code_x, vip_x, days_x, value_x = x
    code_y, vip_y, days_y, value_y = y

    if vip_x != vip_y:
        return vip_x
    if days_x != days_y:
        return days_x > days_y
    if value_x != value_y:
        return value_x > value_y
    return code_x <= code_y
    
def merge(left: list, right: list)->list:
    left_index = right_index = 0
    result = []
    while left_index < len(left) and right_index < len(right):
        if comes_first(left[left_index], right[right_index]):
            result.append(left[left_index])
            left_index+=1
        else:
            result.append(right[right_index])
            right_index+=1 
    result.extend(left[left_index:])
    result.extend(right[right_index:])
    return result
def rank_v1(queue):
    """Giải pháp 1: Merge sort tự viết dùng comes_first; trả list MỚI theo thứ tự ưu tiên, không sửa queue."""
    # raise NotImplementedError
    if len(queue) <= 1:
        return queue[:]
    mid = len(queue) // 2
    return merge(rank_v1(queue[:mid]), rank_v1(queue[mid:]))


def rank_v2(queue):
    """Giải pháp 2: cùng kết quả với rank_v1 bằng một lần sorted với khóa tuple (không dùng reverse)."""
    # raise NotImplementedError
    return sorted(queue, key= lambda x: (not x[1], -x[2], -x[3], x[0]))


def choose(which):
    """Trả hàm xếp của giải pháp which ("1" hoặc "2")."""
    # raise NotImplementedError
    which = which.strip()
    if which not in ["1", "2"]:
        raise ValueError("Giải pháp phải là 1 hoặc 2")
    if which == "1":
        return rank_v1
    else:
        return rank_v2
    


def add_request(queue, code, vip_text, days_text, value_text):
    """Thêm yêu cầu vào cuối; trả mã. Kiểm tra theo thứ tự: mã (RT và 4 chữ số), trùng mã, VIP (c/k), số ngày (0-60), giá trị (1-100000)."""
    # raise NotImplementedError
    code_clean = code.strip().upper()
    vip_clean = vip_text.strip().lower()
    
    if len(code_clean) != 6 or code_clean[:2] != "RT" or not code_clean[2:].isdigit():
        raise ValueError("Mã yêu cầu phải có dạng RT và 4 chữ số")
    if code in [co[0] for co in queue]:
        raise ValueError(f"Mã yêu cầu đã có: {code_clean}")
    if vip_clean not in ["c", "k"]:
        raise ValueError("Khách VIP phải nhập c hoặc k")
    vip_input = True if vip_clean == "c" else False
    try:
        day_value = int(days_text)
    except ValueError:
        raise ValueError("Số ngày chờ phải từ 0 đến 60")
    if day_value < 0 or day_value > 60:
        raise ValueError("Số ngày chờ phải từ 0 đến 60")
    try:
        value_riel = int(value_text)
    except ValueError:
        raise ValueError("Giá trị đơn phải từ 1 đến 100000 (nghìn đồng)")
    if value_riel < 1 or value_riel > 100_000:
        raise ValueError("Giá trị đơn phải từ 1 đến 100000 (nghìn đồng)")

    queue.append((code_clean, vip_input, day_value, value_riel))
    return f"{code_clean}"
    

def process(queue, k_text, rank):
    """Xử lý k yêu cầu đầu theo thứ tự ưu tiên (rank là rank_v1 hoặc rank_v2): xóa khỏi queue, trả list đã xử lý.

    Các yêu cầu còn lại giữ thứ tự gửi.
    """
    # raise NotImplementedError
    if not queue:
        raise ValueError("Không còn yêu cầu nào")
    try:
        k = int(str(k_text).strip())
    except ValueError:
        raise ValueError(f"Số yêu cầu phải từ 1 đến {len(queue)}")
    if k < 1 or k > len(queue):
        raise ValueError(f"Số yêu cầu phải từ 1 đến {len(queue)}")
    
    ranked = rank(queue)
    processed = ranked[:k]

    process_code = {request[0] for request in processed}
    queue[:] = [request for request in queue if request[0] not in process_code]

    return processed
    


def make_fake_queue(rng, count):
    """Có sẵn. Hàng chờ giả count yêu cầu."""
    return [("RT%06d" % k, rng.random() < 0.2, rng.randint(0, 30), rng.randint(1, 50) * 50) for k in range(count)]


def benchmark(sizes=(5000, 10000, 20000)):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2): xếp hàng chờ giả n yêu cầu (hạt giống 8)."""
    # raise NotImplementedError
    rows = []
    for n in sizes:
        rng = random.Random(8)
        queues = make_fake_queue(rng,count=n)
        
        start = timeit.default_timer()
        rank_v1(queues)
        time_v1 = (timeit.default_timer() - start) * 1000
        
        start = timeit.default_timer()
        rank_v2(queues)
        time_v2 = (timeit.default_timer() - start) * 1000 
        
        rows.append((n, time_v1, time_v2))
        
    return rows 
