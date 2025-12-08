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

def ast_to_expression(ast):
    # ----- Numbers -----
    if ast["type"] == "number":
        return str(ast["value"]).replace("+-", "-")

    # ----- Ternary -----
    if ast["name"] == "tern":
        cond = ast_to_expression(ast["arguments"][0])
        yes  = ast_to_expression(ast["arguments"][1])
        no   = ast_to_expression(ast["arguments"][2])

        # Parenthesize if ternary contains any operator
        def wrap_if_needed(expr, arg):
            return f"({expr})" if arg["type"] == "function" else expr

        yes = wrap_if_needed(yes, ast["arguments"][1])
        no  = wrap_if_needed(no,  ast["arguments"][2])

        return f"{cond}?{yes}:{no}"

    # ----- Binary operators -----
    name  = ast["name"]
    args  = ast["arguments"]
    left  = ast_to_expression(args[0])
    right = ast_to_expression(args[1])
    symbol, curr_prec, assoc = OPERATORS[name]

    # Child precedence
    left_prec  = OPERATORS[args[0]["name"]][1] if args[0]["type"] == "function" else 5
    right_prec = OPERATORS[args[1]["name"]][1] if args[1]["type"] == "function" else 5

    # Parentheses rules
    def wrap_left():
        if args[0]["type"] != "function":
            return False
        if symbol in ("+", "-") and args[0]["name"] in ("add", "sub"):
            return True  # Wrap left if it's additive/subtractive
        return left_prec < curr_prec or (symbol in ("-", "/") and left_prec == curr_prec) or args[0]["name"] == "tern"

    def wrap_right():
        if args[1]["type"] != "function":
            return False
        if symbol in ("+", "-") and args[1]["name"] in ("add", "sub"):
            return True  # Wrap right if it's additive/subtractive
        if symbol in ("*", "/") and args[1]["name"] in ("add", "sub", "div"):
        	return True
        return right_prec < curr_prec or (symbol in ("-", "/") and right_prec == curr_prec) or args[1]["name"] == "tern"

    # Apply parentheses
    if wrap_left():
        left = f"({left})"
    if wrap_right():
        right = f"({right})"

    # Special rules for exponent associativity
    if symbol == '^':
        if args[0]["type"] == "function" and args[0]["name"] == "pow":
            left = f"({left})"
        if args[1]["type"] == "function" and args[1]["name"] == "pow":
            right = f"({right})"

    return f"{left}{symbol}{right}"

# processing function and combining both previous methods 
def process(tokens):
	ast = parse(tokens) # build AST 
	return ast_to_expression(ast) # AST to expression


