from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
files = sorted(root.glob("assignments/*/test_solution.py"))
if not files:
    raise SystemExit("No assignment tests found")
failed = False
for file in files:
    print(f"Testing {file.parent.name}", flush=True)
    result = subprocess.run([sys.executable, str(file)], cwd=file.parent)
    failed |= result.returncode != 0
raise SystemExit(int(failed))
