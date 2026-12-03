# QuanLyDiem_Python

Ứng dụng dòng lệnh viết bằng Python 3 giúp đọc danh sách điểm sinh viên từ tệp CSV, tính điểm trung bình, xếp loại học lực, tìm sinh viên có điểm cao nhất và xuất báo cáo thống kê.

## Yêu cầu môi trường
- Hệ điều hành: Linux / Ubuntu (máy thật, máy ảo hoặc WSL2)
- Ngôn ngữ: Python 3.x (sử dụng thư viện chuẩn `csv`, `os`, `unittest`)

## Cấu trúc thư mục dự án
```text
QuanLyDiem_Python/
├── data/
│   └── sinhvien.csv      # Dữ liệu danh sách sinh viên và điểm
├── src/
│   └── main.py           # Mã nguồn chương trình chính
├── tests/
│   └── test_main.py      # Kiểm thử đơn vị (unittest)
├── result/
│   └── baocao.txt        # Báo cáo thống kê kết quả
├── README.md             # Tài liệu mô tả và hướng dẫn sử dụng
├── LICENSE               # Giấy phép mã nguồn mở (MIT)
└── .gitignore            # Danh sách tệp bỏ qua khi commit Gitcd ~/QuanLyDiem_Python

cat << 'EOF' > data/sinhvien.csv
ma_sv,ho_ten,diem_python,diem_cSDL
SV01,Nguyen An,8.0,7.5
SV02,Tran Binh,9.0,8.5
SV03,Le Cuong,6.0,6.5
SV04,Pham Dung,4.5,4.0
SV05,Hoang Em,7.5,8.0

## Tác giả
- Họ tên: Bùi Hoàng Dương
- Mã sinh viên: 2400387
