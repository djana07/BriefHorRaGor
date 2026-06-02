from tests.test_db import test_db
from tests.test_merge import test_merge
from tests.test_export import test_export
from tests.test_fuzzy import test_fuzzy
from tests.test_golden_dataset import test_golden_dataset


def run_test(name, func):
    try:
        func()
        print(f"✅ {name}")
        return True
    except Exception as e:
        print(f"❌ {name} FAILED: {e}")
        return False


def run_all():

    print("\n🔥 RUNNING HORROR PIPELINE TEST SUITE\n")

    tests = [
        ("DB", test_db),
        ("MERGE", test_merge),
        ("EXPORT", test_export),
        ("FUZZY", test_fuzzy),
        ("GOLD DATASET", test_golden_dataset),
    ]

    results = []

    for name, test in tests:
        results.append(run_test(name, test))

    success_rate = sum(results) / len(results)

    print("\n📊 RESULTS")
    print(f"Success rate: {success_rate*100:.0f}%")

    if success_rate == 1:
        print("🚀 ALL TESTS PASSED")
    else:
        print("⚠️ SOME TESTS FAILED")


if __name__ == "__main__":
    run_all()