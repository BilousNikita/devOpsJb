

class fileUtils():

    def __init__(self, path):
        self.path = path

    def get_text_from_logs(self,text_to_find,path):
        print (f"Analyze the file into {self.path}  for {text_to_find}")
        print (f"Trying to use {self.path}")
        with open(path, "r", encoding="utf-8") as f:
            lines = f.read().splitlines() 

        for line in lines:
            if text_to_find in line:
                print (f"#### text found {text_to_find} ####")
                break


    def get_ip_from_logs(self, path):
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                if "Failed password" in line and " from " in line:
                    ip = line.split(" from ")[1].split()[0]
                    return ip

        return None

    def get_employee_by_ip(self, ip, path):
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                data = line.strip().split(",")

                if data[-1] == ip:
                    return data[0]

        return None