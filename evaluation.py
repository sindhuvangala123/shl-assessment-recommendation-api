from main import chat, ChatRequest, Message

test_cases = [
    {
        "input": "Need personality test for manager role",
        "expected_keywords": ["OPQ32r", "personality"]
    },
    {
        "input": "Cognitive assessment for software engineer",
        "expected_keywords": ["Core Ability", "cognitive"]
    },
    {
        "input": "Hiring sales executive aptitude test",
        "expected_keywords": ["Core Ability", "sales"]
    },
    {
        "input": "Problem solving test for developer",
        "expected_keywords": ["Core Ability", "problem solving"]
    },
    {
        "input": "Leadership evaluation for senior manager",
        "expected_keywords": ["OPQ32r", "personality"]
    }
]

def run_evaluation():

    total = len(test_cases)
    passed = 0

    precision_total = 0
    recall_total = 0

    for case in test_cases:

        request = ChatRequest(
            messages=[Message(role="user", content=case["input"])]
        )

        response = chat(request)

        output_text = str(response["recommendations"]).lower()

        matched = sum(
            1 for k in case["expected_keywords"]
            if k.lower() in output_text
        )

        precision = matched / len(case["expected_keywords"])
        recall = matched / len(case["expected_keywords"])

        precision_total += precision
        recall_total += recall

        if matched > 0:
            passed += 1

        print("\nINPUT:", case["input"])
        print("EXPECTED:", case["expected_keywords"])
        print("OUTPUT:", response["recommendations"])
        print("MATCH:", matched > 0)

    print("\n======================")
    print("TOTAL:", total)
    print("PASSED:", passed)
    print("ACCURACY:", passed / total)
    print("PRECISION:", precision_total / total)
    print("RECALL:", recall_total / total)
    print("======================")

if __name__ == "__main__":
    run_evaluation()