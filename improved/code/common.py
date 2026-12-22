"""Shared helpers. Run every script with python3 -I; paths are arguments."""
import csv, sys, warnings
import openpyxl
warnings.filterwarnings("ignore", module="openpyxl")

checks = []

def check(name, got, want, stop=True):
    ok = got == want
    checks.append((name, got, want, "passed" if ok else "FAILED"))
    print(f"{'passed' if ok else 'FAILED'}  {name}: got {got}, expected {want}", flush=True)
    if not ok and stop:
        save_checks()
        sys.exit("Stop: a count or an input is not the one expected.")
    return ok

_path = [None]
def save_checks(path=None):
    if path:
        _path[0] = path
        return
    if _path[0]:
        write(_path[0], ["check", "got", "expected", "result"], checks)

def write(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

def sheet(path, name=None, index=None):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb[name] if name else wb.worksheets[index]
    rows = [r for r in ws.iter_rows(values_only=True) if any(v is not None for v in r)]
    wb.close()
    return rows

def clean(name):
    """Do-file lines 39 to 43: lower case, spaces and hyphens removed."""
    return name.lower().replace(" ", "").replace("-", "")
