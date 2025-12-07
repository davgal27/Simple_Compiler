# Syntax Analyser / Parser 
# This fileParses the tokens from scanner.py and contructs the respective AST which is fed to exp_gen.py

from scanner import tokenize

# mental plan of work:

# Define operators and presedence 

# Define the CFG 

# Then, use recursive descent parsing to parse tokens into AST (divide work for arguments and expresion non terminals)
	# if token is number, create number node and advance 
	# if token is function, parse its arguments 

# Convert the AST into expression 
	# traverse AST to generate output string
	# if number node return number as string 
	# if function node map function to operator


# DEFINING OPERATORS AND PRESEDENCE----------------------------------------------
OPERATORS = { # format: symbol, precedence (0-3), associative 
    'add': ('+', 1, 'left'),
    'sub': ('-', 1, 'left'),
    'mul': ('*', 2, 'left'),
    'div': ('/', 2, 'left'),
    'mod': ('%', 2, 'left'),
    'pow': ('^', 3, 'right'),
    'tern': ('?:', 0, 'right') 
}


# DEFINING CONTEXT FREE GRAMMAR -------------------------------------------------
# G = {N, T, P, S}

# Non terminals
N = {'expression', 'arguments'}

# Terminals 
T = {'NUMBER', 'FUNCTION', 'LBRACK', 'RBRACK', 'COMMA', 'EOE'}

# Rules 
P = {
	# expression is a number or a function with arguments (func(arg))
	'expression': [['NUMBER'],['FUNCTION', 'LBRACK', 'arguments', 'RBRACK']], 
	# arguments are either a simple expression or an expression with more arguments
	'arguments': [['expression', 'COMMA', 'arguments'], ['expression']]
}

# Start Symbol
S = 'expression'


# Helper functions for making the AST nodes---------------------------- 
# if number
def make_number_node(value):
	return {"type": "number", "value": value}

# if function
def make_function_node(name, arguments):
	return{"type": "function", "name": name, "arguments": arguments}


# Helper functions for parser------------------------------------------ 

# Get current token based on position
def current(tokens, pos):
	return tokens[pos[0]]

# Move to next token
def move_to_next(pos):
	pos[0] += 1 

# Match expected terminal, if it matches, consume and return its value 
def match_terminal(tokens, pos, terminal):
	token_type, token_value = current(tokens, pos)
	if token_type == terminal:
		move_to_next(pos)
		return token_value 
	else:
		raise SyntaxError(f"Expected {terminal}, got {current(tokens, pos)}")

# Parsing -------------------------------------------------------------
# Parsing expression 
def parse_expression(tokens, pos):
	token_type, token_value = current(tokens, pos) # see current token

	# IF NUMBER: create number node and advance 
	if token_type == 'NUMBER':
		value = match_terminal(tokens, pos, "NUMBER") # consume that number, and advance 
		return make_number_node(value)

	# IF FUNCTION, Parse the arguments 
	if token_type == 'FUNCTION':
		function_name = match_terminal(tokens, pos, "FUNCTION")	 # consume function name 
		match_terminal(tokens, pos, "LBRACK")					 # expect ( after a funciton like add( xyz 
		arguments = parse_arguments(tokens, pos) 					# parse arguments using function defined below 
		match_terminal(tokens, pos, "RBRACK") 					# expect ) after the arguments 
		return make_function_node(function_name, arguments)		

	raise SyntaxError(f"Unexpected token {current(tokens, pos)} in expression") # no valid rule matched 

# Parsing aguments 

def parse_arguments (tokens, pos):
	arguments = [] # list of argument nodes 

	arguments.append(parse_expression(tokens, pos)) # parse the first expression 

	while current(tokens, pos)[0] == "COMMA":
		match_terminal(tokens, pos, "COMMA")
		arguments.append(parse_expression(tokens, pos)) # parse the expression after the comma 

	return arguments