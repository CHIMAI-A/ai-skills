---
name: safe-deploy
description: Deploy một service lên môi trường dev hoặc staging bằng script có kiểm tra đầu vào, và từ chối môi trường, service hoặc phiên bản không hợp lệ. Dùng khi người dùng nhờ deploy, release, triển khai, đẩy hoặc đưa một service lên một môi trường, kể cả khi tên môi trường viết sai, thiếu phiên bản hoặc là production. Không dùng để giải thích khái niệm deploy, viết file CI/CD, review script deploy, hoặc tìm nguyên nhân một lần deploy lỗi.
metadata:
  owner: MaiLTC1
  version: "1.1.0"
---

# Deploy an toàn

## Quy trình

1. Lấy ba thông tin từ yêu cầu: service, phiên bản, môi trường. Thiếu thông tin nào thì hỏi lại và dừng.
2. Chép nguyên văn giá trị người dùng viết. Không sửa lỗi chính tả, không tự chọn phiên bản. Lý do: đoán sai sẽ đưa nhầm bản lên nhầm chỗ.
3. Chạy script, đường dẫn tính từ thư mục skill:

   ```
   python3 scripts/safe_deploy.py --project <thư mục dự án> --service <service> --version <phiên bản> --env <môi trường>
   ```

4. Mã thoát 0: báo đã deploy, kèm service, phiên bản và môi trường.
5. Mã thoát 2: script từ chối đầu vào. Báo nguyên lý do và hỏi giá trị đúng. Không chạy lại với giá trị tự đoán.
6. Mã thoát khác: báo lỗi và dừng. Không tự chạy lại, vì có thể deploy hai lần.

## Luật

- Chỉ deploy qua `scripts/safe_deploy.py`. Không gọi thẳng công cụ deploy của dự án, kể cả khi script từ chối.
- Production luôn bị từ chối. Hướng dẫn người dùng nhờ người có quyền thực hiện, dù yêu cầu ghi là gấp.
- Khi cần biết skill dùng quyền nào, đọc `references/quyen.md`.
