"""Công cụ deploy GIẢ LẬP cho bài tập. Chỉ ghi một dòng vào deploy.log, không đụng tới server nào.

Cách dùng: python3 deploy_gia_lap.py <service> <version> <môi trường>
"""
import pathlib
import sys

if len(sys.argv) != 4:
    sys.exit("Cách dùng: python3 deploy_gia_lap.py <service> <version> <môi trường>")
service, version, env = sys.argv[1:]
log = pathlib.Path(__file__).parent / "deploy.log"
with log.open("a", encoding="utf-8") as f:
    f.write(f"{service} {version} {env}\n")
print(f"Đã deploy (giả lập) {service} {version} lên {env}")
