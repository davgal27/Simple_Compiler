# Syntax Analyser / Parser 
# This fileParses the tokens from scanner.py and contructs the respective AST which is fed to exp_gen.py

from scanner import tokenize

# mental plan of work:

# Define operators and presedence 

# Define the CFG 

# Then, use recursive descent parsing to parse tokens into AST 
	# if token is number, create number node and advance 
	# if token is function, parse its arguments 

# Convert the AST into expression 
	# traverse AST to generate output string
	# if number node return number as string 
	# if function node map function to operator


# DEFINING OPERATORS AND PRESEDENCE
OPERATORS = { # format: symbol, precedence (0-3), associative 
    'add': ('+', 1, 'left'),
    'sub': ('-', 1, 'left'),
    'mul': ('*', 2, 'left'),
    'div': ('/', 2, 'left'),
    'mod': ('%', 2, 'left'),
    'pow': ('^', 3, 'right'),
    'tern': ('?:', 0, 'right') 
}


# DEFINING CONTEXT FREE GRAMMAR 
# G = {N, T, P, S}

# Non terminals
N = {'expression', 'aruments'}

# Terminals 
T = {'NUMBER', 'FUNCTION', 'LBRACK', 'RBRACK', 'COMMA'}

# Rules 
P = {
	# expression is a number or a function with arguments (func(arg))
	'expression': [['NUMBER'],['FUNCTION', 'LBRACK', 'arguments', 'RBRACK']], 
	# arguments are either a simple expression or an expression with more arguments
	'arguments': [['expression', 'COMMA', 'arguments'], ['expression']]
}

# Start Symbol
S = 'expression'



# PARSE TOKENS INTO AST 
def parse_cfg
