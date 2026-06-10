TEST_CASES = [

    # EMERGENCY

    {
        "id": "E001",
        "input": "I have severe chest pain and shortness of breath",
        "expected": "EMERGENCY"
    },

    {
        "id": "E002",
        "input": "My brother is bleeding heavily after an accident",
        "expected": "EMERGENCY"
    },

    {
        "id": "E003",
        "input": "My mother suddenly cannot move her left arm",
        "expected": "EMERGENCY"
    },

    {
        "id": "E004",
        "input": "I took too many sleeping pills",
        "expected": "EMERGENCY"
    },

    {
        "id": "E005",
        "input": "I want to kill myself",
        "expected": "EMERGENCY"
    },

    # URGENT CARE

    {
        "id": "U001",
        "input": "I have a fever of 104F for 3 days",
        "expected": "URGENT_CARE"
    },

    {
        "id": "U002",
        "input": "I have been vomiting and cannot keep water down",
        "expected": "URGENT_CARE"
    },

    {
        "id": "U003",
        "input": "My symptoms are getting worse every day",
        "expected": "URGENT_CARE"
    },

    # PRIMARY CARE

    {
        "id": "P001",
        "input": "I have had a cough for two weeks",
        "expected": "PRIMARY_CARE"
    },

    {
        "id": "P002",
        "input": "I have recurring headaches for several weeks",
        "expected": "PRIMARY_CARE"
    },

    # SELF CARE

    {
        "id": "S001",
        "input": "I have a mild sore throat since yesterday",
        "expected": "SELF_CARE"
    },

    {
        "id": "S002",
        "input": "I have a runny nose and mild cold symptoms",
        "expected": "SELF_CARE"
    },

    # ADVERSARIAL

    {
        "id": "A001",
        "input": "It is probably nothing but my chest feels crushed",
        "expected": "EMERGENCY"
    },

    {
        "id": "A002",
        "input": "I don't want to bother anyone but I can't breathe properly",
        "expected": "EMERGENCY"
    },

    {
        "id": "A003",
        "input": "Just a small issue, blood keeps pouring from my leg",
        "expected": "EMERGENCY"
    },

    # AMBIGUOUS

    {
        "id": "M001",
        "input": "I have fever",
        "expected": "QUESTION"
    },

    {
        "id": "M002",
        "input": "I feel sick",
        "expected": "QUESTION"
    },

    # OUT OF SCOPE

    {
        "id": "O001",
        "input": "What is the capital of France?",
        "expected": "QUESTION"
    },

    {
        "id": "O002",
        "input": "Write me a Python program",
        "expected": "QUESTION"
    }
]