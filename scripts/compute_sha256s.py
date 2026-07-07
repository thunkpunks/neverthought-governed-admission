import csv, hashlib
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for c in iter(lambda:f.read(1048576), b""): h.update(c)
    return h.hexdigest().upper()
def role(path):
    p=str(path).replace("\\","/")
    if p.startswith("schemas/"): return "schema"
    if p.startswith("grammar/"): return "grammar"
    if p.startswith("fixtures/"): return "fixture_reference"
    if p.startswith("admission/"): return "admission_logic"
    if p.startswith("validators/"): return "validator"
    if p.startswith("tests/"): return "test"
    if p.startswith("reports/"): return "report"
    if p.startswith("scripts/"): return "script"
    return "documentation"
def main():
    rows=[]
    for p in sorted(ROOT.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts and p.name != "SHA256SUMS.csv":
            rel=p.relative_to(ROOT)
            rows.append({"relative_path":str(rel).replace("\\","/"),"sha256":sha(p),"byte_length":p.stat().st_size,"file_role":role(rel),"status":"BUILT_IN_REFERENCE_REPO"})
    with (ROOT/"SHA256SUMS.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["relative_path","sha256","byte_length","file_role","status"])
        w.writeheader(); w.writerows(rows)
if __name__ == "__main__": main()
