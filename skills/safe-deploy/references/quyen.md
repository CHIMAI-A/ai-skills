# Quyền và mức tự do của safe-deploy

Skill không có quyền riêng. Nó chạy bằng quyền của agent, qua công cụ chạy lệnh (Bash).

## Quyền cần dùng

| Quyền | Phạm vi | Vì sao cần |
|---|---|---|
| Chạy lệnh | `python3 scripts/safe_deploy.py` | Để kiểm tra đầu vào và deploy |
| Đọc file | `services.json` của dự án | Để biết service nào được phép |
| Chạy tiến trình con | `deploy_gia_lap.py` của dự án | Đây là công cụ deploy |
| Ghi file | `deploy.log` của dự án, do công cụ deploy ghi | Để lưu lịch sử deploy |

## Quyền không cần

- Mạng.
- Ghi file ngoài thư mục dự án.
- Mật khẩu, token hoặc quyền vào production.

Skill không khai báo `allowed-tools`. Vì vậy skill không tự cấp trước quyền nào, và lệnh deploy vẫn theo cài đặt hỏi quyền của người dùng.

## Mức tự do

| Việc | Mức | Lý do |
|---|---|---|
| Đọc yêu cầu, hỏi lại khi thiếu thông tin | Cao | Cần phán đoán, sai thì chỉ hỏi thừa |
| Truyền service, phiên bản, môi trường | Trung bình | Agent điền tham số, script kiểm tra lại |
| Deploy | Thấp | Khó hoàn tác, nên chỉ chạy bằng script cố định |
| Deploy production | Không cho | Người có quyền thực hiện |
