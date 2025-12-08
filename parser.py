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
	arguments = [] # list of argument nodes: collects expression inside brackets 

	arguments.append(parse_expression(tokens, pos)) # parse the first expression 
	# if there are more arguments, they are separated by commas
	while current(tokens, pos)[0] == "COMMA":
		match_terminal(tokens, pos, "COMMA")
		arguments.append(parse_expression(tokens, pos)) # parse the expression after the comma 

	return arguments # if no comma found, argument list complete 

# Parsing main function: parse tokens and build AST 
def parse(tokens):
	pos = [0]
	ast = parse_expression(tokens, pos)
	match_terminal(tokens, pos, "EOE") # ensure last token is End of expression 
	return ast # return abstract syntax tree 

# Convert AST into expression -----------------------------------------------
def ast_to_expression(ast, parent_prec = 0, parent_assoc = 'left'):
	
	# base case: if node is a number, it is a correct expression
	if ast["type"] == "number":
		return ast["value"]  

	# If node is a function:
	name = ast["name"] # operator name like add or sub 
	arguments = ast["arguments"] # argument AST nodes 


	if name not in OPERATORS:
		raise ValueError(f"Unknown operator {name}")
	operator_symbol, current_prec, current_assoc = OPERATORS[name] # lookup operator symbol, presedence, and association

	# ternary operator : condition ? yes : no
	if name == "tern":
		if len(arguments) != 3:
			raise SyntaxError("ternary function expects exactly 3 arguments!")
		# convert each argument to a string 
		condition = ast_to_expression(arguments[0], current_prec, current_assoc)
		yes = ast_to_expression(arguments[1], current_prec, current_assoc)
		no = ast_to_expression(arguments[2], current_prec, current_assoc)

		result = f"{condition}?{yes}:{no}"

	# other operators are binary / take two arguments 
	else:
		if len(arguments) != 2:
			raise SyntaxError(f"{name} function expects exactly 2 arguments!")
		left = ast_to_expression(arguments[0], current_prec, current_assoc)
		right = ast_to_expression(arguments[1], current_prec, current_assoc)

		result = f"{left}{operator_symbol}{right}"

	# Bracket handling: if operator has lower precedence than its parent,
	# or associativity differs, it must be put in brackets 
	
	# example of this: 
	# parent = *
	# child = + 
	# given 2 * 3 + 4; + has lower precedence, so 2 * (3 + 4)
	# if equal precedence, brackets are placed depending on direction of associativity
	if (current_prec < parent_prec) or \
		(current_prec == parent_prec and current_assoc!= parent_assoc):
		return f"({result})"

	return result

# processing function and combining both previous methods 
def process(tokens):
	ast = parse(tokens) # build AST 
	return ast_to_expression(ast) # AST to expression


