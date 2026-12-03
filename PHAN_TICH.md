# Phân tích và thiết kế: gợi ý combo GrabFood

## 1. Input / Output của menu

Một combo là tập **không rỗng** gồm các món khác nhau, mỗi món tối đa một lần. Tổng giá phải không vượt ngân sách.

| Chức năng | Input | Output thông thường | Bẫy và cách xử lý |
|---|---|---|---|
| 1. Xem thực đơn | Không có | In từng món theo thứ tự: mã, tên, giá đã định dạng. | Bẫy 5: lựa chọn menu không phải số hoặc ngoài 1–5 được báo lỗi; không dừng chương trình. |
| 2. Gợi ý combo | Ngân sách nguyên từ 10.000 đến 2.000.000 đồng | Chọn tổng giá lớn nhất trong ngân sách; in tổng, số món và tên món. Ví dụ 100.000đ cho ra Cơm tấm sườn, Chả trứng thêm, Sườn thêm. | Bẫy 1: không có món phù hợp thì in `Không có món nào vừa ngân sách.` Bẫy 2: không tính tập rỗng; ở mức 5.000đ, hàm nghiệp vụ chọn Trà đá (CLI không nhận mức này vì giới hạn ngân sách tối thiểu là 10.000đ). Bẫy 3: cùng tổng thì chọn ít món hơn, sau đó chọn dãy chỉ số món nhỏ hơn. Bẫy 5: ngân sách sai định dạng hoặc ngoài giới hạn in `Lỗi: Ngân sách phải là số nguyên từ 10.000 đến 2.000.000`. |
| 3. Đếm combo | Chọn giải pháp 1 hoặc 2, rồi nhập ngân sách | In số tập món không rỗng có tổng giá không vượt ngân sách. | Bẫy 1: số combo bằng 0 nếu không món nào vừa ngân sách. Bẫy 2: với riêng hàm đếm, ngân sách 5.000đ chỉ có một combo (Trà đá), không tính combo rỗng. Bẫy 4: giải pháp 2 xử lý được 40 món trong giới hạn thời gian. Bẫy 5: lựa chọn giải pháp sai in `Lựa chọn không hợp lệ.`; ngân sách sai dùng thông báo như chức năng 2. |
| 4. Đo hai giải pháp | Không có; dùng ngân sách 150.000đ và các thực đơn giả lập 16, 18, 20 món | In bảng số món và thời gian chạy (ms) của từng giải pháp. | Bẫy 4: số đo thể hiện giải pháp vét cạn tăng nhanh hơn; thời gian thực tế thay đổi theo máy và phiên bản Python. |
| 5. Thoát | Không có | In `Chúc ngon miệng!` rồi kết thúc. | Bẫy 5: dữ liệu menu sai không làm chương trình văng lỗi; người dùng vẫn có thể chọn thoát. |

### Luồng xử lý chính

```text
Khởi tạo thực đơn
Lặp:
    In menu chính, đọc lựa chọn
    Nếu lựa chọn không phải số: báo lỗi nhập menu, quay lại đầu vòng lặp
    Nếu chọn 1: in thực đơn
    Nếu chọn 2: đọc và kiểm tra ngân sách, tìm combo tốt nhất rồi in kết quả
    Nếu chọn 3: đọc lựa chọn thuật toán, đọc và kiểm tra ngân sách, đếm combo
    Nếu chọn 4: chạy benchmark cho n = 16, 18, 20 và in bảng
    Nếu chọn 5: in lời chào, dừng
    Nếu số nằm ngoài 1–5: in lỗi lựa chọn, quay lại đầu vòng lặp
```

Mỗi lần đọc ngân sách sai chỉ báo lỗi rồi quay lại menu chính. Nhờ vậy lỗi nhập không làm dừng chương trình và dữ liệu tiếp theo vẫn được xử lý như một lựa chọn mới.

## 2. Hai giải pháp đếm combo bằng đệ quy

Ở mỗi món có hai quyết định: lấy món đó hoặc bỏ qua món đó. Với ba món A, B, C, cây lựa chọn có dạng:

```text
                         {}
                    / lấy A \ bỏ A
                 {A}         {}
              / lấy B \   / lấy B \
           {A,B}  {A}   {B}       {}
            / \    / \   / \       / \
         ABC  AB  AC   A  BC  B    C   {}
```

Mỗi lá ứng với một tập con. Lá `{}` là tập rỗng và không được tính.

### Giải pháp 1 — duyệt tất cả tập con

Đệ quy đến hết danh sách món, lần lượt thử cả nhánh lấy và nhánh bỏ. Chỉ tại lá mới kiểm tra tổng giá có trong ngân sách không và tập món có rỗng không.

```text
dem_v1(i, tong, da_chon):
    nếu i == số_món:
        trả về 1 nếu da_chon và tong <= ngân_sách, ngược lại 0
    trả về dem_v1(i+1, tong + giá[i], đúng)
           + dem_v1(i+1, tong, da_chon)
```

Với `n` món, giải pháp này xét đủ **2^n tập con** (gồm tập rỗng), trong đó có `2^n - 1` tập không rỗng. Thời gian O(2^n), độ sâu ngăn xếp O(n). Ưu điểm là cách nghĩ trực tiếp, dễ kiểm chứng; nhược điểm là vẫn duyệt các tập vượt ngân sách.

### Giải pháp 2 — cắt nhánh không thể hợp lệ

Vì giá món trong bài toán thực tế không âm, một nhánh có tổng hiện tại vượt ngân sách sẽ không thể trở thành hợp lệ khi thêm món. Có thể bỏ toàn bộ nhánh con đó. Cài đặt dùng cận tổng âm nhỏ nhất của các món còn lại; với giá không âm, cận này bằng 0 và điều kiện rút gọn thành `tong > ngân_sách`. Cận này cũng giữ tính đúng nếu danh sách giá có số âm.

```text
dem_v2(i, tong, da_chon):
    nếu tong + tổng_âm_nhỏ_nhất_còn_lại[i] > ngân_sách:
        trả về 0                       # Không nhánh con nào vừa ngân sách
    nếu i == số_món:
        trả về 1 nếu da_chon, ngược lại 0
    trả về dem_v2(i+1, tong + giá[i], đúng)
           + dem_v2(i+1, tong, da_chon)
```

Nhánh bị bỏ là nhánh đã vượt ngân sách mà mọi tổ hợp món còn lại cũng không thể kéo tổng xuống đủ thấp. Do đó trong nhánh ấy không có combo hợp lệ nào bị mất; kết quả vẫn đúng. Với giá dương và ngân sách nhỏ, số nhánh bị cắt nhiều. Trường hợp xấu nhất vẫn có thể là O(2^n); độ sâu đệ quy O(n), ngoài ra dùng mảng cận O(n).

## 3. So sánh và đo

Số đo sau đây là thời gian một lần gọi mỗi hàm với thực đơn tạo bởi `make_big_prices`, ngân sách 150.000đ. Máy đo chạy Python 3.14.6; kết quả có thể khác theo máy/Python.

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ đo | 16: 10.72 ms; 18: 43.73 ms; 20: 172.04 ms | 16: 0.25 ms; 18: 0.26 ms; 20: 0.39 ms |
| Bộ nhớ phụ | O(n) cho ngăn xếp đệ quy | O(n) cho ngăn xếp và mảng cận |
| Độ sâu đệ quy | O(n) | O(n) |
| Độ dễ đọc | Rất trực tiếp, phù hợp để hiểu duyệt tập con | Thêm điều kiện cắt nhánh, cần hiểu vì sao nhánh đó không thể cho kết quả hợp lệ |
| Phù hợp 40 món | Không phù hợp do có thể phải xét 2^40 tập con | Phù hợp khi ngân sách nhỏ so với giá tích lũy; đo được khoảng 212.47 ms ở ca bắt buộc |

| Số món | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:|---:|---:|
| 16 | 10.72 | 0.25 |
| 18 | 43.73 | 0.26 |
| 20 | 172.04 | 0.39 |

**Lựa chọn:** dùng giải pháp 2 khi cần chạy trên thực đơn lớn. Nó trả cùng kết quả nhưng bỏ được các nhánh chắc chắn vượt ngân sách. Kết quả đo 40 món, ngân sách 200.000đ là 314.597 combo và khoảng 212.47 ms trên máy đo, thấp hơn yêu cầu 1 giây. Giải pháp 1 vẫn hữu ích làm cách đối chiếu đơn giản cho thực đơn nhỏ.
