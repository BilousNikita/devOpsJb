

# from pathlib import Path
# import shutil
# from globals import IP_TO_FIND, KERNEL_TEXT, USSAGE
# from utils_18122026.file_utils import fileUtils
# from utils_18122026.disk_utils import diskUtils

# current_file = Path(__file__)
# path_dest = current_file.parent/"files_to_analyze"
# disk_oper = diskUtils()
# file_utils = fileUtils(path_dest)
# user_home = Path.home() 


# # need to verify source files exist at home/temp  
# src_file_logs = user_home / "temp" / "brureforce.log"
# src_file_data = user_home / "temp" / "employees_data_v3.txt"


# disk_oper.get_disk_ussage()
# path_dest = disk_oper.create_folder_and_files(3,4,path_dest)
# shutil.copy2 (src_file_logs, path_dest/"bruteForce_crash_Logs.log")
# shutil.copy2 (src_file_data, path_dest/"data.text")

# file_utils.get_text_from_logs(KERNEL_TEXT,path_dest/"bruteForce_crash_Logs.log")
# file_utils.get_text_from_logs(IP_TO_FIND,path_dest/"data.text")



# total,used,free = disk_oper.get_disk_ussage()
# if (used/total>USSAGE):
#     print ("Disk ussage is above the break point")

# else:
#      print ("Disk ussage is normal")


# print ("Code End")


from pathlib import Path
import shutil
from globals import KERNEL_TEXT, USSAGE
from utils_18122026.file_utils import fileUtils
from utils_18122026.disk_utils import diskUtils

current_file = Path(__file__)
path_dest = current_file.parent / "files_to_analyze"

disk_oper = diskUtils()
file_utils = fileUtils(path_dest)

user_home = Path.home()

src_file_logs = user_home / "temp" / "brureforce.log"
src_file_data = user_home / "temp" / "employees_data_v3.txt"

path_dest = disk_oper.create_folder_and_files(3, 4, path_dest)

log_file = path_dest / "bruteForce_crash_Logs.log"
data_file = path_dest / "data.text"

shutil.copy2(src_file_logs, log_file)
shutil.copy2(src_file_data, data_file)

file_utils.get_text_from_logs(KERNEL_TEXT, log_file)

victim_ip = file_utils.get_ip_from_logs(log_file)

if victim_ip is not None:
    print(f"Victim IP: {victim_ip}")

    employee_name = file_utils.get_employee_by_ip(victim_ip, data_file)

    if employee_name is not None:
        print(f"Employee Name: {employee_name}")
    else:
        print("Employee not found")
else:
    print("IP address not found")

total, used, free = disk_oper.get_disk_ussage()

if used / total > USSAGE:
    print("Disk usage is above the break point")
else:
    print("Disk usage is normal")

print("Code End")