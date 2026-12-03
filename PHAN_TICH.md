# Phân tích và thiết kế: đọc số tiền người dùng nhập

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `digits_value` | chuỗi(str) | Giá trị số nguyên của chuỗi chỉ gồm chữ số | Chuỗi rỗng hoặc có ký tự khác thì trả None |
| `parse_amount` | str | số tiền(nguyên) | None |
| `total_amounts` | list[str] | (tổng các số tiền hợp lệ, số dòng không hợp lệ) | có dòng nào không hợp lệ -> bỏ qua |

## 2. Ba câu hỏi kiểm tra

| Câu hỏi | digits_value | total_amounts |
|---|---|---|
| Cơ sở | chuỗi 1 ký tự, trả về DIGITS.find(ký_tự). | ist rỗng, trả (0, 0). |
| Phần ghép | value("305") = value("30") * 10 + 5 | kết quả của phần còn lại, cộng thêm dòng đầu nếu hợp lệ, hoặc sai + 1 nếu không|
| Tiến về cơ sở | digits[:-1] luôn ngắn hơn đúng 1 ký tự. | texts[1:] ngắn hơn 1 phần tử|

## 3. Chạy tay digits_value("305"); None được truyền lên thế nào
    - DIGITS kiểm tra có ký tự lạ hoặc rỗng rồi sẽ trả về None, digits_value("3a5") nhận prefix_value = None nên trả None luôn. Mỗi tầng đều kiểm tra prefix_value is None trước khi nhân, nên None được "chuyển tiếp" lên tới tầng ngoài cùng. Nếu không kiểm tra, None * 10 gây TypeError

## 4. Các bước của parse_amount
    - Bỏ khoảng trắng hai đầu (strip): phải trước bước 2, vì " 20.000 đ " có dấu cách sau chữ đ, nếu chưa bỏ thì endswith("đ") sai.
    - Bỏ chữ đ và khoảng trắng trước nó: phải trước kiểm tra nhóm, vì "000đ" không phải nhóm 3 chữ số.
    - Kiểm tra chuỗi rỗng: "đ" sau bước 2 thành "" → None.
    - Kiểm tra nhóm hàng nghìn (nếu có dấu chấm): phải làm trước khi bỏ dấu chấm, vì sau khi ghép lại thì "1.23.456" và "123.456" giống nhau, không còn phân biệt được.
    - Đọc chữ số bằng digits_value (sau khi ghép các nhóm): bắt ký tự lạ (a, -, ,...) và trả giá trị.

## 5. Bỏ chữ số cuối và bỏ chữ số đầu
    - Bỏ chữ số cuối: value(s) = value(s[:-1]) * 10 + chữ_số_cuối. Không cần biết thêm gì: chữ số cuối luôn có trọng số 1.
    - Bỏ chữ số đầu: value(s) = chữ_số_đầu * 10^(d-1) + value(s[1:]). Cần biết thêm độ dài còn lại (để tính lũy thừa 10), tức phải tính len hoặc thêm tham số. Cách khác là truyền thêm tham số tích lũy acc (acc * 10 + chữ_số_đầu), khi đó hàm có thêm một tham số phụ.

## 6. Độ phức tạp
    - digits_value: O(d) thời gian (d lời gọi, mỗi lời gọi làm việc hằng số), độ sâu đệ quy cũng O(d). Ghi chú: do digits[:-1] sao chép chuỗi nên chặt chẽ hơn là O(d²) về thao tác ký tự, nhưng d rất nhỏ (vài chục) nên bỏ qua.
    - parse_amount: O(d) cho các bước strip / split / kiểm tra nhóm, cộng O(d) của digits_value.
    - total_amounts: O(n · d) (n dòng, mỗi dòng gọi parse_amount tốn O(d)); độ sâu đệ quy O(n), cần giữ n dưới giới hạn đệ quy của Python (mặc định ~1000, đủ cho "vài chục" thành viên).