from pathlib import Path
import json
def readjson(file_name):
    file_path = Path(__file__).parent.parent / "testdata" / file_name
    with open(file_path,encoding="utf-8") as f:
        json_data = json.load(f)
        return json_data