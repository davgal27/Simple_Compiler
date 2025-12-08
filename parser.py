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
    # Number node 
    # If this AST node is a number return as  string.
    if ast["type"] == "number":
        return str(ast["value"]).replace("+-", "-") # this replaces cases of +- with - as in proper mathematical notation

    # Function: Ternanry operator
    if ast["name"] == "tern":
        # Map the 3 expressions of the ternary
        condition   = ast_to_expression(ast["arguments"][0]) #condition
        true_expr   = ast_to_expression(ast["arguments"][1]) # value if true
        false_expr  = ast_to_expression(ast["arguments"][2]) #value if false

        # Wrap in parentheses if the sub-expression is a function
        def wrap_if_needed(expression, sub_ast):
            return f"({expression})" if sub_ast["type"] == "function" else expression

        true_expr  = wrap_if_needed(true_expr,  ast["arguments"][1])
        false_expr = wrap_if_needed(false_expr, ast["arguments"][2])

        # Combine into ternary output
        return f"{condition}?{true_expr}:{false_expr}" 

    # Function: Binary operator eg add, sub, mul, div, pow
    function_name  = ast["name"]           # operator function name
    expressions    = ast["arguments"]      # list of left/right expressions
    left_expr      = ast_to_expression(expressions[0])  #  process left
    right_expr     = ast_to_expression(expressions[1])  #  process right
    symbol, curr_prec, assoc = OPERATORS[function_name] # operator symbol and precedence

    # Determine precedence of children to decide if parentheses are needed
    left_prec  = OPERATORS[expressions[0]["name"]][1] if expressions[0]["type"] == "function" else 5
    right_prec = OPERATORS[expressions[1]["name"]][1] if expressions[1]["type"] == "function" else 5

    #Rules for wrapping left expression in parentheses
    def wrap_left():
        # Only wrap if left child is a function
        if expressions[0]["type"] != "function":
            return False
        # Wrap additive/subtractive children under + or - to preserve intended grouping
        if symbol in ("+", "-") and expressions[0]["name"] in ("add", "sub"):
            return True
        # Wrap if child precedence is lower than current operator
        return left_prec < curr_prec or (symbol in ("-", "/") and left_prec == curr_prec) or expressions[0]["name"] == "tern"

    # Rules for wrapping right expression in parentheses 
    def wrap_right():
        # Only wrap if right child is a function
        if expressions[1]["type"] != "function":
            return False
        # Wrap additive/subtractive children under + or - to preserve grouping ( same as for left)
        if symbol in ("+", "-") and expressions[1]["name"] in ("add", "sub"):
            return True
        # Wrap additive/subtractive or division children under * or / for correct evaluation
        if symbol in ("*", "/") and expressions[1]["name"] in ("add", "sub", "div"):
            return True
        # Wrap if child precedence is lower than current operator (same asfor left)
        return right_prec < curr_prec or (symbol in ("-", "/") and right_prec == curr_prec) or expressions[1]["name"] == "tern"

    # Apply parentheses to left and right
    if wrap_left():
        left_expr = f"({left_expr})"
    if wrap_right():
        right_expr = f"({right_expr})"

    # Exponent (used chatgpt for getting the logic for this part, as I wasn't managing to properly output exponents)
    # Right-associative ^ operator needs explicit parentheses for nested powers
    if symbol == '^':
        if expressions[0]["type"] == "function" and expressions[0]["name"] == "pow":
            left_expr = f"({left_expr})"
        if expressions[1]["type"] == "function" and expressions[1]["name"] == "pow":
            right_expr = f"({right_expr})"

    # Return the final combined expression as a string
    return f"{left_expr}{symbol}{right_expr}"


# processing function and combining both previous methods 
def process(tokens):
	ast = parse(tokens) # build AST 
	return ast_to_expression(ast) # AST to expression


