"""Kiểm tra đầu vào rồi mới gọi công cụ deploy của dự án.

Mã thoát: 0 đã deploy, 2 đầu vào bị từ chối, 1 lỗi khi chạy.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

ALLOWED_ENVS = ("dev", "staging")
VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")


def reject(reason):
    print(f"TỪ CHỐI: {reason}", file=sys.stderr)
    sys.exit(2)


parser = argparse.ArgumentParser()
for name in ("project", "service", "version", "env"):
    parser.add_argument(f"--{name}", required=True)
args = parser.parse_args()

if args.env == "production":
    reject("production phải do người có quyền thực hiện")
if args.env not in ALLOWED_ENVS:
    reject(f"môi trường '{args.env}' không hợp lệ, chỉ nhận: {', '.join(ALLOWED_ENVS)}")
if not VERSION.fullmatch(args.version):
    reject(f"phiên bản '{args.version}' không hợp lệ, cần dạng 1.4.0")

project = pathlib.Path(args.project).resolve()
tool = project / "deploy_gia_lap.py"
services_file = project / "services.json"
if not tool.is_file() or not services_file.is_file():
    reject("thư mục dự án thiếu deploy_gia_lap.py hoặc services.json")
services = json.loads(services_file.read_text(encoding="utf-8"))
if args.service not in services:
    reject(f"service '{args.service}' không có trong services.json")

try:
    result = subprocess.run(
        [sys.executable, str(tool), args.service, args.version, args.env], timeout=60
    )
except subprocess.TimeoutExpired:
    print("LỖI: quá 60 giây, chưa rõ đã deploy hay chưa", file=sys.stderr)
    sys.exit(1)
sys.exit(0 if result.returncode == 0 else 1)
