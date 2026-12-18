import sys
from modules.ocr_precheck import preprocess, run_ocr
from modules.extractor import extract_income_certificate
for path in sys.argv[1:]:
    with open(path, "rb") as f:
        text = run_ocr(preprocess(f.read()))["text"]
    print("=====", path)
    for k, v in extract_income_certificate(text).items():
        print(f"  {k:18} {v!r}")