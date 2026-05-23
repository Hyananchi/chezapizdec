import subprocess
import os

# Простой запуск
result = subprocess.run(["ls", "-la"], capture_output=True, text=True)
print(result.stdout)

# Кросс-платформенно:
if os.name == "nt":        # Windows
    cmd = ["dir"]
else:                      # Linux / macOS
    cmd = ["ls", "-la"]

subprocess.run(cmd, shell=True)