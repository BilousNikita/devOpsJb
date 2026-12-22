from pathlib import Path
import subprocess

bat_path = Path(__file__).resolve().parent / "rename.bat"
source_name = "demo.txt"
target_name = "1.txt"

subprocess.run(
    ["cmd.exe", "/c", str(bat_path), source_name, target_name],
    cwd=bat_path.parent,
    check=True,
)