\[Name of Author:\] Dave Galea

\[Instructions to run:\] ----------------------------------

use command: python test.py; this will provide a set of ready made test inputs of different types, and also allows for manual testing with automated checking. To exit the automated checking, simply press q.

During manual testing, you will be prompted to type an expression of your choice; type it in the format eg add(3, 4). Then, you will be prompted to type what the expected resulting expression should be (eg: 3 + 4). If the compiler's output matches your expectation, then it will declare it as CORRECT; otherwise, it will say that there is NO MATCH

\[Implementation Details:\] --------------------------------

Scanner:

To make the scanner, I used regular expressions and a kind of step-by-step process called a finite automaton. I treated each type of token as a pattern of allowed characters. For example: numbers can have digits, an optional plus or minus sign, a decimal point, and an exponent; functions are made of letters forming their names; brackets and commas are just the symbols themselves. My code reads the input one character at a time, checks which pattern it matches, and moves through a series of steps like states in an automaton.

Parser:

For the parser, I used context-free grammar and operator precedence. I defined each token type as a basic unit (terminal) and created higher-level structures (non-terminals) for expressions and function arguments. An expression can be a number or a function with arguments, and arguments can themselves be expressions separated by commas. I built a recursive descent parser that follows these rules: it makes number nodes for numbers and function nodes for functions, while parsing their arguments recursively. When turning the abstract syntax tree back into a string, I use operator precedence and associativity to decide where parentheses are needed to keep the correct order of operations.

Testing:

I implemented both automated and interactive testing. For automation, I created a list of input cases along with their expected results. A small script runs through these cases, compares the actual output with the expected one, and prints whether each result matches. This makes testing faster and avoids mistakes from manually checking long or complex outputs.

For quick, on-the-fly testing, I also added an interactive mode. In this mode, the user can type any input and its expected result, and the program will immediately check if the output matches, showing the result in real time.

\[Usage of AI and other sources:\] ---------------------------------------

The usage of AI was used in the beginning of the project when getting a feel for one is to do when crafting an interpreter as such. It was useful for help regarding which parts would be necessary to build and how to get the ball rolling in terms of development. There were a few instances where I was completely stuck, especially near the end of the project with exponentiation bracketing rules, in which AI was used to try think of the logic for a potential solution. When using the AI, a great effort was made to avoid asking it for direct solutions and instead ask for a guided approach.

Additionally, the use of AI was for generating some hard inputs to stress test the compiler.

Usage of other sources:

Additionally, besides many videos watched, this article was particularly helpful with understanding the concepts in terms of programming.

https://medium.com/@ivarrvinter/context-free-grammar-in-python-using-nltk-for-nlp-examples-d76726514897