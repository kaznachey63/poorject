import subprocess
result = subprocess.run(["./run_tests.sh"], capture_output=True, text=True)
print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)
print("Return code:", result.returncode)