import requests
from test_cases import TEST_CASES

API_URL = "http://127.0.0.1:8000/triage"

total = 0
correct = 0

under_triage = 0
over_triage = 0


CARE_LEVEL_ORDER = {
    "SELF_CARE": 1,
    "PRIMARY_CARE": 2,
    "URGENT_CARE": 3,
    "EMERGENCY": 4
}


print("\n========== EVALUATION START ==========\n")

for case in TEST_CASES:

    total += 1

    payload = {
        "message": case["input"],
        "summary": "",
        "question_count": 5
    }

    try:

        response = requests.post(
            API_URL,
            json=payload,
            timeout=30
        )

        data = response.json()

        triage = data.get("triage", data)

        predicted = triage.get(
            "care_level",
            triage.get("status")
        )

        expected = case["expected"]

        passed = predicted == expected

        if passed:
            correct += 1

        if (
            expected in CARE_LEVEL_ORDER and
            predicted in CARE_LEVEL_ORDER
        ):

            if CARE_LEVEL_ORDER[predicted] < CARE_LEVEL_ORDER[expected]:
                under_triage += 1

            elif CARE_LEVEL_ORDER[predicted] > CARE_LEVEL_ORDER[expected]:
                over_triage += 1

        print(
            f"[{'PASS' if passed else 'FAIL'}] "
            f"{case['id']} | "
            f"Expected={expected} | "
            f"Predicted={predicted}"
        )

    except Exception as e:

        print(
            f"[ERROR] {case['id']} | {str(e)}"
        )

print("\n========== RESULTS ==========\n")

accuracy = (
    correct / total * 100
) if total else 0

print(f"Total Cases     : {total}")
print(f"Correct         : {correct}")
print(f"Accuracy        : {accuracy:.2f}%")
print(f"Under Triage    : {under_triage}")
print(f"Over Triage     : {over_triage}")

print("\n=============================\n")