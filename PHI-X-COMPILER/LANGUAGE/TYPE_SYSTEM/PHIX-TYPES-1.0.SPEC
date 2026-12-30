PHI-X TYPE SYSTEM SPECIFICATION
VERSION: 1.0
OWNER: PHIDEL TECHNOLOGY

1. PRIMITIVE TYPES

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

2. TYPE DECLARATIONS

LET
CONST

3. COMPOSITE TYPES

ARRAY
RECORD
ENUM

4. REFERENCE TYPES

REF

5. TYPE RULES

- Every variable must have a known type.
- Function parameters must have declared types.
- Function return values must match declared return types.
- Invalid type conversions must produce semantic errors.
- Integer and floating-point types are distinct.
- BOOL cannot be used as an integer.

6. ARRAY RULES

- Arrays contain elements of one declared type.
- Array indexes are unsigned integers.
- Array bounds must be checked.

7. RECORD RULES

- Records contain named fields.
- Every field has a declared type.
- Field access uses the dot operator.

8. ENUM RULES

- Enum members are uniquely identified.
- Invalid enum values produce semantic errors.

9. REFERENCE RULES

- REF represents a reference to an existing value.
- References must not point to invalid memory.

END SPECIFICATION
