import sys
from modules.ocr_precheck import preprocess, run_ocr
for path in sys.argv[1:]:
    with open(path, "rb") as f:
        result = run_ocr(preprocess(f.read()))
    print("=====", path, "| avg confidence:", result["average_confidence"])
    print(result["text"])