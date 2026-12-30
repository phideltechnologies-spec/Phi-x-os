PHI-X LANGUAGE SPECIFICATION
VERSION: 1.0
OWNER: PHIDEL TECHNOLOGY

1. LANGUAGE IDENTITY
PHI-X is a native programming language.
File extension: .PHIX
Case sensitivity: YES
Character encoding: UTF-8

2. MODULE STRUCTURE

PHIX 1.0

MODULE MODULE_NAME

FUNCTION MAIN() -> STATUS {
    RETURN SUCCESS
}

END MODULE

3. KEYWORDS

PHIX
MODULE
END
IMPORT
FUNCTION
RETURN
LET
CONST
IF
ELSE
WHILE
FOR
BREAK
CONTINUE
TRUE
FALSE
AND
OR
NOT

4. DATA TYPES

BOOL
I8
I16
I32
I64
U8
U16
U32
U64
F32
F64
CHAR
STRING
STATUS

5. OPERATORS

+  -  *  /
=  ==  !=
<  >  <=  >=
AND OR NOT

6. DELIMITERS

( ) { } [ ]
, : ; ->
.

7. LITERALS

INTEGER: 123
FLOAT: 12.5
STRING: "PHIDEL"
BOOLEAN: TRUE or FALSE

8. COMMENTS

// Single-line comment

/*
   Multi-line comment
*/

9. COMPILER TARGETS

ARM64
X86_64
RISCV64

10. COMPILER PIPELINE

SOURCE
LEXER
PARSER
AST
SEMANTIC ANALYZER
INTERMEDIATE REPRESENTATION
OPTIMIZER
NATIVE CODE GENERATOR


11. LEXICAL RULES

11.1 IDENTIFIERS
- First character: A-Z, a-z, or _
- Following characters: A-Z, a-z, 0-9, or _
- Identifiers are case-sensitive.
- Keywords cannot be used as identifiers.

11.2 NUMBERS
- INTEGER: one or more decimal digits.
- FLOAT: digits followed by a decimal point and digits.
- Examples: 0, 123, 12.5, 100.25
- Negative numbers use the unary minus operator.

11.3 STRINGS
- Strings use double quotes.
- Example: "PHIDEL"
- Escape sequences: \n, \t, \r, \\, \"

11.4 CHARACTERS
- Characters use single quotes.
- Example: 'A'
- Escape sequences: \n, \t, \r, \\, \'

11.5 COMMENTS
- // starts a single-line comment.
- /* starts a multi-line comment.
- */ ends a multi-line comment.
- Comments are ignored by the Lexer.

11.6 OPERATORS
- Two-character operators must be recognized before
  one-character operators.
- Operators: + - * / = == != < > <= >= ->
- Logical operators: AND OR NOT

11.7 DELIMITERS
( ) { } [ ] , : ; .

11.8 END OF FILE
- Lexer must produce exactly one END_OF_FILE token
  after all source characters have been processed.

11.9 INVALID INPUT
- Unsupported characters produce an INVALID token
  or a lexical error with source position.

END LEXICAL RULES

END SPECIFICATION
