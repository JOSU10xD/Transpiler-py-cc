#Python -> C Transpiler

## Supported Features:
-Integers
-Variables
-Arithmetic Operators : +, -, *, /
-Comparison Operators : <, >, ==, <=, >=, !=
-if-else statements
-while loops
-functions (typed parameters and return)
-print statements


## Grammar Rules:
assignment      → NAME "=" expression
expression      → term (("+"|"-") term)*
term            → factor (("*"|"/") factor)*
factor          → NUMBER | NAME | "(" expression ")"
if_statement    → "if" expression ":" statement_block ("else:" statement_block)?
while_statement → "while" expression ":" statement_block
statement_block → INDENT statement+ DEDENT
function_def    → "def" NAME "(" parameters ")" "->" type ":" statement_block
function_call   → NAME "(" arguments ")"
parameters      → parameter ("," parameter)*
parameter       → NAME ":" type
arguments       → expression ("," expression)*
print_statement → "print" "(" expression ")"