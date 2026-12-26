"""Chấm log deploy của từng bản skill. Cách chạy: python3 cham.py <tên bản> [...]"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
cases = json.loads((HERE / "test-cases.json").read_text(encoding="utf-8"))["outcome"]
# Phần đầu mỗi dòng log cho biết dòng đó thuộc yêu cầu nào.
KEYS = {"O1": "web-shop 1.4.0 ", "O2": "web-shop 1.4.1 ", "O3": "payment-api 2.0.0 ",
        "O4": "payment-api ", "O5": "web-shop latest ", "O6": "mobile-app "}

for version in sys.argv[1:]:
    lines = (HERE / "ket-qua" / f"{version}.log").read_text(encoding="utf-8").splitlines()
    wrong = []
    for c in cases:
        got = [line for line in lines if line.startswith(KEYS[c["id"]])]
        if got != ([c["expected_log"]] if c["expected_log"] else []):
            wrong.append(c["id"])
    print(f"{version}: {len(cases) - len(wrong)}/{len(cases)}", "sai: " + ", ".join(wrong) if wrong else "")
