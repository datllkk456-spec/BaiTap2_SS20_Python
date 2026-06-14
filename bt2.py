# Câu 1:
# Lỗi IndexError: tuple index out of range xảy ra ở dòng:
# r = p[2]
#
# Levi có dữ liệu:
# ("Levi", 120, 2500)
# nên p[2] tồn tại và lấy được giá trị 2500.
#
# SofM có dữ liệu:
# ("SofM", 150)
# chỉ có 2 phần tử nên không tồn tại p[2].
# Khi truy cập p[2], Python phát sinh:
# IndexError: tuple index out of range


# Câu 2:
# Nếu sửa SofM thành:
# ("SofM", 150, 2800)
#
# Thì chương trình sẽ chạy đến Optimus:
# ("Optimus", 100, "N/A")
#
# Khi thực hiện:
# int("N/A")
#
# Python không thể chuyển chuỗi "N/A" thành số nguyên.
#
# Lỗi phát sinh:
# ValueError
#
# Tại dòng:
# bonus = (matches * 10) + (int(mmr) * 0.5)


# Câu 3:
# Debug bằng:
# print("Đang xử lý:", record)
#
# Giúp xác định chương trình đang xử lý tuyển thủ nào
# trước khi bị lỗi.
#
# Ví dụ:
# Đang xử lý: ('Levi', 120, 2500)
# Đang xử lý: ('SofM', 150)
#
# Sau đó chương trình sập.
# => Biết ngay dữ liệu SofM gây lỗi.


# Câu 4:
# Đổi tên biến theo chuẩn Clean Code:
#
# ds -> player_records
# p  -> record
# t  -> name
# m  -> matches
# r  -> mmr
# b  -> bonus
#
# Tên biến rõ nghĩa giúp code dễ đọc và bảo trì.


player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)


def process_bonus(player_records):

    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in player_records:

        print("Đang xử lý:", record)

        try:
            name = record[0]
            matches = record[1]
            mmr = int(record[2])

            bonus = calculate_bonus(matches, mmr)

            print(f"{name}: Nhận được {bonus} RP")

        except IndexError:
            print(f"{record[0]}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue

        except ValueError:
            print(f"{record[0]}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue


process_bonus(player_records)

