import csv
import os

def tinh_diem_trung_binh(diem_python, diem_csdl):
    return round((diem_python + diem_csdl) / 2, 2)

def xep_loai(diem_tb):
    if diem_tb >= 8.0:
        return "Giỏi"
    elif diem_tb >= 6.5:
        return "Khá"
    elif diem_tb >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def doc_du_lieu(duong_dan):
    if not os.path.exists(duong_dan):
        raise FileNotFoundError(f"Lỗi: Không tìm thấy tệp dữ liệu tại '{duong_dan}'")

    danh_sach_sv = []
    with open(duong_dan, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for dong, row in enumerate(reader, start=2):
            try:
                diem_py = float(row["diem_python"])
                diem_csdl = float(row["diem_cSDL"])
                if not (0 <= diem_py <= 10 and 0 <= diem_csdl <= 10):
                    raise ValueError(f"Điểm ngoài khoảng [0, 10] tại dòng {dong}")

                diem_tb = tinh_diem_trung_binh(diem_py, diem_csdl)
                loai = xep_loai(diem_tb)

                danh_sach_sv.append({
                    "ma_sv": row["ma_sv"].strip(),
                    "ho_ten": row["ho_ten"].strip(),
                    "diem_python": diem_py,
                    "diem_csdl": diem_csdl,
                    "diem_tb": diem_tb,
                    "xep_loai": loai
                })
            except ValueError as e:
                print(f"Cảnh báo bỏ qua dòng {dong}: {e}")
            except KeyError as e:
                print(f"Lỗi định dạng cột CSV: thiếu cột {e}")
                return []

    return danh_sach_sv

def tim_sv_cao_nhat(danh_sach_sv):
    if not danh_sach_sv:
        return None
    return max(danh_sach_sv, key=lambda sv: sv["diem_tb"])

def ghi_bao_cao(duong_dan_out, danh_sach_sv, sv_cao_nhat):
    os.makedirs(os.path.dirname(duong_dan_out), exist_ok=True)
    with open(duong_dan_out, mode="w", encoding="utf-8") as f:
        f.write("=== BÁO CÁO THỐNG KÊ ĐIỂM HỌC TẬP ===\n")
        f.write(f"Tổng số sinh viên: {len(danh_sach_sv)}\n")
        if sv_cao_nhat:
            f.write(f"Điểm trung bình cao nhất: {sv_cao_nhat['diem_tb']}\n")
            f.write(f"Sinh viên đạt kết quả cao nhất: {sv_cao_nhat['ma_sv']} - {sv_cao_nhat['ho_ten']} ({sv_cao_nhat['xep_loai']})\n")

def main():
    duong_dan_csv = os.path.join("data", "sinhvien.csv")
    duong_dan_bao_cao = os.path.join("result", "baocao.txt")

    try:
        danh_sach_sv = doc_du_lieu(duong_dan_csv)
        if not danh_sach_sv:
            print("Không có dữ liệu sinh viên hợp lệ để xử lý.")
            return

        print(f"{'Mã SV':<8} | {'Họ Tên':<18} | {'Python':<6} | {'CSDL':<6} | {'ĐTB':<6} | {'Xếp loại'}")
        print("-" * 68)
        for sv in danh_sach_sv:
            print(f"{sv['ma_sv']:<8} | {sv['ho_ten']:<18} | {sv['diem_python']:<6.1f} | {sv['diem_csdl']:<6.1f} | {sv['diem_tb']:<6.2f} | {sv['xep_loai']}")

        sv_max = tim_sv_cao_nhat(danh_sach_sv)
        print("-" * 68)
        print(f"Sinh viên có ĐTB cao nhất: {sv_max['ho_ten']} ({sv_max['ma_sv']}) - Điểm TB: {sv_max['diem_tb']}")

        ghi_bao_cao(duong_dan_bao_cao, danh_sach_sv, sv_max)
        print(f"Đã xuất báo cáo thành công tại: {duong_dan_bao_cao}")

    except FileNotFoundError as e:
        print(e)

if __name__ == "__main__":
    main()
