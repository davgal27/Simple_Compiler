# Lexical Analysis
# This file is used to generate the tokens from the input string
# This file is also important for detecting whitespace, block comments, and skipping them 

# mental plan of work:

# at start position of expression, try match a token
	# If token number: Match digits, optional decimal / exponennt 
	# If token function: match letters eg add sub
	# If token bracket or comma, match them
	# If there is a whitespace or block comment, skip them
# If token => append to token list and move position to next token; repeat until end of input 

# Defining a token 
# Each token should have type and value 
def tokenize(input):
	pos = 0	# initialize position at start 
	tokens = [] # list for tokens 
	length = len(input_string)  

	while pos < length: # while the input is not fuly read
		char = input_string[pos] # character at current posiition

		# skip whitespace -----------------------
		if char.isspace():
			pos += 1 # move to next character
			continue 


		# skip block comments /*comment*/ ------------------------------------
		if char == '/' and pos + 1 < length and input_string[pos + 1] == '*':
			pos += 2 # skip 2 characters (/*)

			while pos < length - 1 and not (input_string[pos] == '*' and input_string[pos + 1] == '/'):
				# continue until finding the closing */ 
				pos += 1

			if pos >= length -1: # if end reached without finding */
				raise SyntaxError("Unterminated comment")

			pos += 2 # else, skip the 2 characters */
			continue


		# Numbers (sign, decimals, exponents)
		if char in '+-' or c.isdigit() or c == '.':
			start = pos # beginning of number token 

			# optional sign
			if input_string[pos] in '+-':
				pos += 1