



from pathlib import Path
import subprocess

folder = Path(__file__).resolve().parent
bat_path = folder / "script_no_arg.bat"
print("BAT exists:", bat_path.exists(), "| Path:", bat_path)

subprocess.run(
    ["cmd.exe", "/c", str(bat_path)],
    cwd=folder,
    check=True,
)

bash_script = folder / "script_bash.sh"
linux_path = "/mnt/" + bash_script.drive[0].lower() + bash_script.as_posix()[2:]

subprocess.run(
    ["wsl.exe", "bash", linux_path],
    cwd=folder,
    check=True,
)
