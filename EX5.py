print("---- KIOSK PHÂN LUỒNG TỰ PHỤC VỤ ----")

# (1) PHÂN TÍCH & THIẾT KẾ GIẢI PHÁP
# Input (5 thông tin bắt buộc):
#   - patient_name (str): Họ và tên bệnh nhân
#   - patient_age (int): Tuổi
#   - spo2_level (int): Nồng độ oxy trong máu (%)
#   - heart_rate (int): Nhịp tim (nhịp/phút)
#   - has_insurance (str): Có thẻ BHYT không? (yes/no)
#
# Output:
#   - Phiếu phân luồng gồm: Tên, Tuổi, Kết quả phân luồng y khoa, Tạm ứng viện phí
#
# Quy tắc phân luồng y khoa (Triage):
#   - RED (Cấp cứu khẩn): spo2_level < 90 OR heart_rate > 120
#   - YELLOW (Theo dõi sát): spo2_level từ 90–95 OR heart_rate từ 100–120
#   - GREEN (Khám thường): các trường hợp còn lại
#
# Quy tắc tính viện phí:
#   - Base fee = 500,000 VNĐ
#   - Free (0 VNĐ): age < 6 OR age >= 80
#   - Discount 50% (250,000 VNĐ): has_insurance == "yes"
#   - Full fee (500,000 VNĐ): các trường hợp khác
#
# Edge cases:
#   - patient_name rỗng hoặc toàn khoảng trắng → báo lỗi
#   - age, spo2_level, heart_rate âm hoặc phi logic → báo lỗi
#   - has_insurance nhập khác "yes"/"no" → báo lỗi
#
# Giải pháp: Nested If để dễ mở rộng thông báo chi tiết, đảm bảo giá trị y khoa.

# (2) TRIỂN KHAI CODE

# Nhập dữ liệu với prompt chi tiết
patient_name = input("Nhập họ và tên bệnh nhân (VD: Nguyễn Văn A): ").strip()
if not patient_name:
    print("LỖI: Tên không hợp lệ!")
    exit()

try:
    patient_age = int(input("Nhập tuổi bệnh nhân (VD: 35): "))
    spo2_level = int(input("Nhập nồng độ oxy trong máu SpO2 (%) (VD: 97): "))
    heart_rate = int(input("Nhập nhịp tim (nhịp/phút) (VD: 85): "))
except ValueError:
    print("LỖI: Tuổi, SpO2 và Nhịp tim phải là số nguyên!")
    exit()

has_insurance = input("Bạn có thẻ BHYT không? (Vui lòng chỉ gõ 'yes' hoặc 'no'): ").strip().lower()
if has_insurance not in ["yes", "no"]:
    print("LỖI: Câu trả lời BHYT phải là 'yes' hoặc 'no'!")
    exit()

# Kiểm tra dữ liệu âm
if patient_age < 0 or spo2_level < 0 or heart_rate < 0:
    print("LỖI: Dữ liệu nhập vào không hợp lệ (không được âm)!")
    exit()

# Phân luồng y khoa
if spo2_level < 90 or heart_rate > 120:
    triage_result = "BÁO ĐỘNG ĐỎ: Cấp cứu khẩn!"
elif 90 <= spo2_level <= 95 or 100 <= heart_rate <= 120:
    triage_result = "BÁO ĐỘNG VÀNG: Theo dõi sát."
else:
    triage_result = "XANH: Khám thường."

# Tính viện phí
base_fee = 500000
if patient_age < 6 or patient_age >= 80:
    fee = 0
elif has_insurance == "yes":
    fee = base_fee * 0.5
else:
    fee = base_fee

# In phiếu phân luồng
print("\n--- PHIẾU KHÁM BỆNH ---")
print(f"Họ và tên: {patient_name}")
print(f"Tuổi: {patient_age}")
print(f"SpO2: {spo2_level}%")
print(f"Nhịp tim: {heart_rate} nhịp/phút")
print(f"Kết quả phân luồng: {triage_result}")
print(f"Tạm ứng viện phí: {fee:,.0f} VNĐ")
