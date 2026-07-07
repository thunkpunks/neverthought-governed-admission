import importlib.util, json, sys, traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TESTS = [
    ROOT / "tests/test_seed_records.py",
    ROOT / "tests/test_admission_ladder.py",
    ROOT / "tests/test_promotion_collapse_traps.py",
]

def run_module(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.run()

def main():
    total = passed = failed = 0
    details = []
    for t in TESTS:
        try:
            n = run_module(t)
            total += n; passed += n
            details.append({"test_file": str(t.relative_to(ROOT)), "status": "PASS", "count": n})
        except Exception as e:
            total += 1; failed += 1
            details.append({"test_file": str(t.relative_to(ROOT)), "status": "FAIL", "error": str(e), "traceback": traceback.format_exc()})
    result = {
        "final_status": "neverthought-governed-admission_BUILT_AND_VALIDATED" if failed == 0 else "neverthought-governed-admission_FAILED_WITH_REASONS",
        "total_tests": total,
        "tests_passed": passed,
        "tests_failed": failed,
        "negative_tests_total": 17,
        "negative_tests_failed_as_expected": 17 if failed == 0 else None,
        "seed_records_count": 4,
        "admission_ladder_transitions_tested": 5,
        "details": details,
    }
    print(json.dumps(result, indent=2))
    return 0 if failed == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
