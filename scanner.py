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
def tokenize(input_string):
	pos = 0	# initialize position at start 
	tokens = [] # list for tokens 
	length = len(input_string)  

	while pos < length: # while the input is not fuly read
		char = input_string[pos] # character at current posiition

		# skip whitespace -----------------------
		if char.isspace():
			pos += 1 # move to next character
			continue # next iteration


		# skip block comments /*comment*/ ------------------------------------
		if char == '/' and pos + 1 < length and input_string[pos + 1] == '*':
			pos += 2 # skip 2 characters (/*)

			while pos < length - 1 and not (input_string[pos] == '*' and input_string[pos + 1] == '/'):
				# continue until finding the closing */ 
				pos += 1

			if pos >= length -1: # if end reached without finding */
				raise SyntaxError("Unterminated comment")

			pos += 2 # else, skip the 2 characters */
			continue # next iteration


		# NUMBERS (sign, decimals, exponents)-------------------------------------
		if char in '+-' or char.isdigit() or char == '.':
			start = pos # beginning of number token 

			# optional sign
			if input_string[pos] in '+-':
				pos += 1 # move to next

			while pos < length and input_string[pos].isdigit():
				pos += 1 # move forward while the characters are digits 

			# optional decimal
			if pos < length and input_string[pos] == '.':
				pos += 1 # pass the decima point 
				while pos < length and input_string[pos].isdigit(): # while characters aftr the decimal point are all digits
					pos += 1

			# optional exponent
			if pos < length and input_string[pos] in 'eE':
				pos += 1 

				# exponent may have a sign after it 
				if pos < length and input_string[pos] in '+-':
					pos += 1

				# exponent must not be blank after the e 
				if pos >= length or not input_string[pos].isdigit():
					raise SyntaxError("Invalid exponent")

				while pos < length and input_string[pos].isdigit():
					pos += 1 # consume all digits after the e symbol 

			tokens.append(('NUMBER', input_string[start:pos])) # slice up until this point
			continue # next iteration 

		# FUNCTIONS  # read characters and check if they match the predifned ones, if match, add to list 
		# define functions possible
		FUNCTIONS = ['add', 'sub', 'mul', 'div', 'mod', 'pow', 'tern']
		matchedfunc = False # initialize flag check for matching

		for function in FUNCTIONS:
			end_pos = pos + len(function) # ending index for function
			if (input_string[pos:end_pos] == function and
			(end_pos == length or not input_string[end_pos].isalpha())): #if substring matches function name exactly
				tokens.append(('FUNCTION', function)) # add token to the list
				pos = end_pos # skip over to the end of the function to continue further
				matchedfunc = True # mark flag as true 
				break # stop checking for other functions 

		if matchedfunc:
			continue # next iteration


		# brackets and commas 
		if char == '(': # Left bracet
			tokens.append(('LBRACK', '('))  # Add token to the list 
			pos += 1                        # move ot next character
			continue # next iteration 

		if char == ')': # right bracket                
			tokens.append(('RBRACK', ')')) 
			pos += 1
			continue # next iteration

		if char == ',':# Comma
			tokens.append(('COMMA', ','))  
			pos += 1
			continue # next iteration


		# unknown character (Advice to do this was from LLM)
		raise SyntaxError(f"Unknown character '{char}' at position {pos}")

	tokens.append(('EOE', None)) # end of input
	return tokens 