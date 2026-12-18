service_name = "backup"
timeout_seconds = 30
overwrite = False

print(f"Service {service_name}: timeout={timeout_seconds}s, overwrite={overwrite}")
print(f"Timeout in minutes: {timeout_seconds / 60 }")