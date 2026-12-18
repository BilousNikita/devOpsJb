

import shutil


class diskUtils():
    def __init__(self):
        pass


    def get_disk_usage(self):
    disk_usage =shutil.disk_usage(".")
    gb = 1024**3 #GiB

    print(f"Total: {usage.total / gb:.2f} GiB")
    print(f"Used: {usage.used / gb:.2f} GiB")
    print(f"Free: {usage.free / gb:.2f} GiB")

    return usage.total,usage_used,usage.free 

    def create_folder_and_files(self,logs_amount,data_amount,folder_path)
        os.makedirs(f"{path}\demo")