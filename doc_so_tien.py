"""Đọc số tiền người dùng nhập ở ô "Số tiền chuyển" trên ví MoMo."""


DIGITS = "0123456789"


def digits_value(digits):
    """Giá trị số nguyên của chuỗi chỉ gồm chữ số, ví dụ "2024" thành 2024; chuỗi rỗng hoặc có ký tự khác chữ số trả về None."""
    if len(digits) == 0:
        return None

    last_digit = DIGITS.find(digits[-1])

    # Trường hợp cơ sở: chuỗi đúng 1 ký tự -> giá trị chính là vị trí trong DIGITS.
    if len(digits) == 1:
        if last_digit == -1:
            return None
        return last_digit

    # Bước đệ quy: bỏ chữ số cuối -> chuỗi ngắn hơn đúng 1 ký tự.
    prefix_value = digits_value(digits[:-1])

    # Phần ghép: None ở bất kỳ tầng nào phải được truyền lên, không được đem đi nhân.
    if prefix_value is None or last_digit == -1:
        return None
    return prefix_value * 10 + last_digit


def parse_amount(text):
    """Đọc một ô nhập thành số nguyên; sai định dạng -> None."""
    # Bước 1: bỏ khoảng trắng hai đầu (để chữ đ thật sự nằm ở cuối chuỗi).
    text = text.strip()

    # Bước 2: bỏ chữ đ và khoảng trắng đứng trước nó.
    if text.endswith("đ"):
        text = text[:-1].rstrip()

    # Bước 3: sau khi bỏ đ mà rỗng ("", "đ", "  đ") -> không có số.
    if text == "":
        return None

    # Bước 4: kiểm tra nhóm hàng nghìn khi có dấu chấm (PHẢI làm trước khi bỏ dấu chấm).
    if "." in text:
        groups = text.split(".")
        if not (1 <= len(groups[0]) <= 3):  # nhóm đầu 1-3 chữ số
            return None
        for group in groups[1:]:  # mỗi nhóm sau đúng 3 chữ số
            if len(group) != 3:
                return None
        text = "".join(groups)

    # Bước 5: đọc chữ số; ký tự lạ (a, -, dấu phẩy...) sẽ cho None ở đây.
    return digits_value(text)


def total_amounts(texts):
    """Trả về (tổng các số tiền hợp lệ, số dòng không hợp lệ)."""
    # Trường hợp cơ sở: danh sách rỗng -> tổng 0, không có dòng sai.
    if len(texts) == 0:
        return (0, 0)

    # Bước đệ quy: xử lý phần còn lại (bỏ dòng đầu).
    rest_total, rest_invalid = total_amounts(texts[1:])

    # Phần ghép: cộng dòng đầu nếu hợp lệ, nếu sai thì chỉ đếm thêm 1.
    first_value = parse_amount(texts[0])
    if first_value is None:
        return (rest_total, rest_invalid + 1)
    return (rest_total + first_value, rest_invalid)



if __name__ == "__main__":
    for text in ("50000", "1.234.567đ", " 20.000 đ ", "0", "1.23.456", "12a", "", ".500", "1.000."):
        print(repr(text), "->", parse_amount(text))
    print("Tổng hóa đơn chia nhóm:", total_amounts(
        ["120.000đ", "85.500", "abc", "1.000.000đ"]))
