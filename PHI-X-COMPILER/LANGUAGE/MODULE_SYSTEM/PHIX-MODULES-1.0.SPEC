PHI-X MODULE SYSTEM SPECIFICATION
VERSION: 1.0
OWNER: PHIDEL TECHNOLOGY

1. MODULE IDENTITY

- Every source file belongs to one module.
- Module names must be unique.
- Module names are case-sensitive.

2. MODULE DECLARATION

PHIX 1.0

MODULE MODULE_NAME

END MODULE

3. IMPORT RULES

- IMPORT declares a dependency on another module.
- Imported modules must exist.
- Circular imports must be detected.
- Missing modules produce compiler errors.

4. EXPORT RULES

- Only explicitly exported declarations are public.
- Private declarations are accessible only inside their module.
- Public declarations can be imported by other modules.

5. SYMBOL VISIBILITY

- Functions have visibility.
- Types have visibility.
- Records and enums have visibility.
- Duplicate public symbols produce compiler errors.

6. MODULE RESOLUTION

- Module paths must be deterministic.
- Module resolution must not depend on the current working directory.
- Missing or ambiguous module paths produce errors.

7. COMPILATION

- Dependencies must be resolved before compilation.
- Each module must be semantically validated.
- Module interfaces must be available to dependent modules.

END SPECIFICATION
