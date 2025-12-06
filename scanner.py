# Lexical Analysis
# This file is used to generate the tokens from the input string
# This file is also important for detecting whitespace, block comments, and skipping them 

# mental plan of work:
# Define Types of tokens
# Define regular expressions for each token type
# at start position of expression, try match a token
	# If token number: Match digits, optional decimal / exponennt 
	# If token function: match letters eg add sub
	# If token bracket or comma, match them
	# If there is a whitespace or block comment, skip them
# If token => append to token list and move position to next token; repeat until end of input 

import re 

# DEFINING TYPES OF TOKENS

NUMBER = "NUMBER" 
FUNCTION = "FUNCTION" # add sub mul div mod pow tern
LBRACK = "LBRACK" # left bracket (
RBRACK = "RBRACK" # right bracket )
COMMA = "COMMA"
EOE = "EOE" # end of expression
COMMENT = "COMMENT"


# DEFINING REGULAR EXPRESSIONS

token_regex = {
	# optional sign, 
	'NUMBER': r"""
		[+-]?			         # sign
		(?:\d+(\.\d*)? | \.\d+)  # one ore more digits with optional (?) decimal or any numbers less than 1, so starting with a decimal point eg .99
		(?:[eE][+-]?\d+)?'		 # optional exponent (upper or lowercase) with a number preceded by a sign
	,

	'FUNCTION': r'\b(?: add|sub|mul|div|mod|pow|tern)\b', # \b ensures matching of whole words
	'LBRACK': r'\(',
	'RBRACK': r'\)',
	'COMMA': r',',
	'SKIP': r' +', # ignores one or more spaces in a row 
	'COMMENT': r'/\*.*\*/' # ignores comment of form /*block comment*/
]


