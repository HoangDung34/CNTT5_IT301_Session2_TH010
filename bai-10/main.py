"""Chương trình menu dòng lệnh bảng xếp hạng Liên Quân. Chạy: python main.py"""
from xep_hang import make_players, top_fast, rank_fast, find_player, apply_match, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def top_menu(players):
    """Chức năng 1: hỏi k (số nguyên dương), in top k "<hạng>. <tên> - <điểm> điểm"."""
    raw_k = input("Số người: ").strip()
    try:
        k = int(raw_k)
    except ValueError:
        print("Lỗi: Số người phải là số nguyên dương")
        return

    if k <= 0:
        print("Lỗi: Số người phải là số nguyên dương")
        return

    top_list = top_fast(players, k)
    for idx, player in enumerate(top_list, start=1):
        print(f"{idx}. {player[0]} - {player[1]} điểm")


def match_menu(players):
    """Chức năng 2: hỏi tên và điểm trận; in điểm mới và hạng mới, hoặc "Lỗi: <thông báo>"."""
    name = input("Tên người chơi: ").strip()
    delta_text = input("Điểm trận (+/-): ").strip()
    try:
        player = apply_match(players, name, delta_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    rank = rank_fast(players, player[0])
    print(f"{player[0]} có {player[1]} điểm, hạng {rank}/{len(players)}.")


def rank_menu(players):
    """Chức năng 3: tra cứu hạng của người chơi."""
    name = input("Tên người chơi: ").strip()
    player = find_player(players, name)
    if player is None:
        print(f"Không có người chơi {name}")
        return

    rank = rank_fast(players, player[0])
    print(f"Hạng của {player[0]}: {rank}/{len(players)} ({player[1]} điểm).")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian tra hạng của bản cũ và bản mới với n = 500, 1.000, 2.000."""
    rows = benchmark(SIZES, number=1)
    print("n | bản cũ (ms) | bản mới (ms)")
    for idx, (n, slow_ms, fast_ms) in enumerate(rows):
        if idx == 0:
            print(f"{n} | {slow_ms:.2f} | {fast_ms:.4f}")
        else:
            prev_n, prev_slow, prev_fast = rows[idx - 1]
            slow_ratio = slow_ms / prev_slow if prev_slow > 0 else 0.0
            fast_ratio = fast_ms / prev_fast if prev_fast > 0 else 0.0
            print(f"{n} | {slow_ms:.2f} (x{slow_ratio:.1f}) | {fast_ms:.4f} (x{fast_ratio:.1f})")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    players = make_players()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            top_menu(players)
        elif choice == "2":
            match_menu(players)
        elif choice == "3":
            rank_menu(players)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa bảng xếp hạng. GG!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()