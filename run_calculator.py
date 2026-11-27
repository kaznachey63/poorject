import subprocess
result = subprocess.run(["python", "calculator.py"], capture_output=True, text=True, cwd="calculator")
print("STDOUT:")
print(result.stdout)
print("STDERR:")
print(result.stderr)
print("Return code:", result.returncode)