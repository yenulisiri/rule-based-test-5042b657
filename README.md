# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers, return and store the sum (FR-001).",
      "The system shall perform subtraction of two floating-point numbers, return and store the difference (FR-002).",
      "The system shall perform multiplication of two floating-point numbers, return and store the product (FR-003).",
      "The system shall perform division of two floating-point numbers, return and store the quotient (FR-004).",
      "The system shall maintain the current calculation result by storing the result of the last performed operation and providing a method to retrieve it (FR-005).",
      "The system shall provide functionality to reset the calculator state by setting the stored result to 0.0 upon user selection of the clear option (FR-006).",
      "The system shall display a menu with available operations (Addition, Subtraction, Multiplication, Division, Clear, Exit) and the current result (FR-007).",
      "The system shall handle user menu selection (accept choices 1-6) and accept/validate floating-point number input, handling invalid entries (FR-008).",
      "The system shall execute selected operations by getting two numbers from the user, performing the operation, and displaying the result in 'num1 operator num2 = result' format (FR-009).",
      "The system shall manage application startup by displaying a welcome message and entering the main loop, continuously display the menu until exit is selected, and handle graceful termination with a goodbye message (FR-010)."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second (Performance).",
      "Application shall not exceed 50MB of RAM (Performance).",
      "Application shall start within 3 seconds (Performance).",
      "System shall handle all input errors gracefully without crashing (Reliability).",
      "Arithmetic operations shall maintain floating-point precision (Reliability).",
      "System shall continue operation after handling errors (Reliability).",
      "Menu options shall be clearly labeled and numbered (Usability).",
      "System shall provide immediate feedback for all user actions (Usability).",
      "Error messages shall be clear and informative (Usability).",
      "Users shall be able to return to the main menu after each operation (Usability).",
      "Application shall follow object-oriented design principles (Maintainability).",
      "Business logic shall be separated from the user interface (Maintainability).",
      "Code shall include appropriate comments and documentation (Maintainability)."
    ],
    "constraints": [
      "Application limited to basic arithmetic operations (addition, subtraction, multiplication, division).",
      "No support for complex mathematical functions.",
      "Single-user application (no concurrent usage).",
      "No data persistence between application sessions.",
      "Limited to floating-point number precision.",
      "Must operate on cross-platform (Windows, macOS, Linux).",
      "Requires Python 3.x runtime environment.",
      "Interface is limited to command-line terminal/console."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "association",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CLI_Application",
          "type": "boundary"
        },
        {
          "name": "CalculatorUI",
          "type": "control"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CLI_Application",
          "message": "start()"
        },
        {
          "order": 2,
          "from": "CLI_Application",
          "to": "Calculator",
          "message": "new()"
        },
        {
          "order": 3,
          "from": "CLI_Application",
          "to": "CalculatorUI",
          "message": "new(calculator)"
        },
        {
          "order": 4,
          "from": "CLI_Application",
          "to": "CalculatorUI",
          "message": "start()"
        },
        {
          "order": 5,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display menu & current result"
        },
        {
          "order": 6,
          "from": "User",
          "to": "CalculatorUI",
          "message": "select '1' (Addition)"
        },
        {
          "order": 7,
          "from": "CalculatorUI",
          "to": "User",
          "message": "prompt for first number"
        },
        {
          "order": 8,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter num1"
        },
        {
          "order": 9,
          "from": "CalculatorUI",
          "to": "User",
          "message": "prompt for second number"
        },
        {
          "order": 10,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter num2"
        },
        {
          "order": 11,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(num1, num2)"
        },
        {
          "order": 12,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return sum"
        },
        {
          "order": 13,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "getResult()"
        },
        {
          "order": 14,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return current_result"
        },
        {
          "order": 15,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display 'num1 + num2 = sum'"
        },
        {
          "order": 16,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display menu & updated result"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End User",
          "alias": "A_EndUser"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC_Addition"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC_Subtraction"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC_Multiplication"
          },
          {
            "name": "Perform Division",
            "alias": "UC_Division"
          },
          {
            "name": "Clear Calculator State",
            "alias": "UC_Clear"
          },
          {
            "name": "Exit Application",
            "alias": "UC_Exit"
          }
        ]
      },
      "associations": [
        {
          "from": "A_EndUser",
          "to": "UC_Addition"
        },
        {
          "from": "A_EndUser",
          "to": "UC_Subtraction"
        },
        {
          "from": "A_EndUser",
          "to": "UC_Multiplication"
        },
        {
          "from": "A_EndUser",
          "to": "UC_Division"
        },
        {
          "from": "A_EndUser",
          "to": "UC_Clear"
        },
        {
          "from": "A_EndUser",
          "to": "UC_Exit"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-5042b657/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-5042b657/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
