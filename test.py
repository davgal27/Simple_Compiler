from scanner import tokenize
from parser import process

sections = {
    # EXPRESSION FORMS
    "Expression Forms": [
        ("5", "5"),
        ("-3", "-3"),
        ("add(-2, 4)", "-2+4"),
        ("mul(3, -4)", "3*-4"),
        ("add(5, sub(3,2))", "5+(3-2)"),
        ("tern(5e2, 1, 0)", "5e2?1:0")
    ],

    #  BINARY OPERATORS 
    "Binary Operators": [
        # Addition / subtraction
        ("add(add(1,2), 3)", "(1+2)+3"),
        ("sub(add(1, 2), add(3, 4))", "(1+2)-(3+4)"),

        # Multiplication / division
        ("add(sub(2, 3), mul(4, 5))", "(2-3)+4*5"),
        ("div(10, sub(5,2))", "10/(5-2)"),

        # Exponentiation (right associative)
        ("pow(pow(2,3),1)", "(2^3)^1"),
        ("pow(2, pow(3, 2))", "2^(3^2)"),

    ],

    # TERNARY OPERATOR TESTS
    "Ternary Operator": [
        ("tern(5e2, 2.7,1)", "5e2?2.7:1"),
        ("tern(1,tern(2,3,4),5)", "1?(2?3:4):5"),
        ("tern(1, add(2, 3), mul(4, 5))", "1?(2+3):(4*5)"),
        ("tern(-1, pow(-2,3), add(-4, mul(-5,6)))", "-1?(-2^3):(-4+-5*6)")
    ],


    # EDGE & CORNER CASES
    "Edge Cases": [
        ("tern(1, 2, tern(3,4,5))", "1?2:(3?4:5)"),
        ("mul(-3, -4)", "-3*-4"),
        ("add(0, pow(0,0))", "0+0^0"),
        ("sub(5, mul(2,3))", "5-2*3"),
        ("pow(tern(1,2,3), /*comment*/tern(0,4,5))", "(1?2:3)^(0?4:5)"), # testing comments
        ("sub(5          , mul( 2,  3)  )", "5-2*3") # testing whitespace
    ],
    # STRESS / HARD CASES
    "Stress": [
        ("add(sub(add(1,2),3), sub(4,5))", "((1+2)-3)+(4-5)"),
        ("pow(2, pow(3, pow(4, 5)))", "2^(3^(4^5))"),
        ("mul(add(-2,3), sub(-4,5))", "(-2+3)*(-4-5)"),
        ("tern(1, add(2, mul(3,4)), sub(5,6))", "1?(2+3*4):(5-6)"),
        ("tern(tern(0,1,2), tern(3,4,5), tern(6,7,8))", "0?1:2?(3?4:5):(6?7:8)"),
        ("tern(-1, pow(-2,3), mul(-4,5))", "-1?(-2^3):(-4*5)"),
        ("sub(add(sub(1,2),3), add(4, sub(5,6)))", "((1-2)+3)-(4+(5-6))"),
        ("mul(pow(2,3), div(4, pow(5,2)))", "2^3*(4/5^2)"),
        ("pow(tern(1,2,3), tern(0,4,5))", "(1?2:3)^(0?4:5)"),
        ("add(pow(2, sub(3,4)), tern(1, mul(5,6), div(7,8)))", "2^(3-4)+(1?(5*6):(7/8))")
    ]

}
# running automated tests 
for section_name, test_list in sections.items():
    print("="*10 + f" {section_name} Tests " + "="*10)
    for i, (expr, expected) in enumerate(test_list, 1):
        try:
            tokens = tokenize(expr)
            result = process(tokens)
            correct = "CORRECT" if result == expected else "NO MATCH" # automated testing; no need to stay manually checking
            print(f"Input   : {expr}")
            print(f"Output  : {result}    Expected: {expected} {correct}")
            print("-"*40)
        except Exception as e:
            print(f"Test {i} FAILED: {expr}")
            print(e)
            print("-"*40)
    print("\n")

# For the tests, LLMs were used to generate the difficult ones which would stress test the compiler
# I verified the correctness of the expected outcome to the best of my abilities, however it is still a possibility
# that a case is wrongly marked as correct, even if according to the grammar rules the expected result should have been different.

# interactive testing
print("\nInteractive testing. Type 'q' to quit.")

while True:
    expr = input("Enter expression: ")
    if expr.lower() == "q":
        break
    expected = input("Enter expected result: ")

    try:
        result = process(tokenize(expr))  # process the expression
        correct = "CORRECT" if result == expected else "NO MATCH"
        print(f"Output: {result} {correct}\n")
    except Exception as e:
        print(f"Error processing expression: {e}")
