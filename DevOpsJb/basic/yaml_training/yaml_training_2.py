from pathlib import Path
import statistics

import yaml

yaml_file = Path(__file__).parent / "example.yaml"

with yaml_file.open("r", encoding="utf-8") as stream:
    content = yaml.safe_load(stream)

print(content["Student"])
average_grade = statistics.mean(content["Grades"])
is_female = content["isFemale"]

print(f"Average grade: {average_grade:.2f}")
print(f"Is female: {is_female}")
print("code end")