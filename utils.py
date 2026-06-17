import enum

class TokenType(enum.Enum):
    # Keywords
    KEYWORD = "KEYWORD"
    
    # Literals
    IDENTIFIER = "IDENTIFIER"
    INT_LITERAL = "INT_LITERAL"
    FLOAT_LITERAL = "FLOAT_LITERAL"
    STRING_LITERAL = "STRING_LITERAL"
    
    # Operators
    ASSIGN_OP = "ASSIGN_OPERATOR"
    ARITH_OP = "ARITHMETIC_OPERATOR"
    REL_OP = "RELATIONAL_OPERATOR"
    LOG_OP = "LOGICAL_OPERATOR"
    
    # Delimiters
    PUNCTUATION = "PUNCTUATION"
    
    # Special
    ERROR = "ERROR"

# Language definition configuration
KEYWORDS = {"if", "else", "while", "for", "return", "int", "float", "char", "void", "double", "break", "continue"}
ARITHMETIC_OPERATORS = {"+", "-", "*", "/", "%", "++", "--"}
RELATIONAL_OPERATORS = {"==", "!=", "<", ">", "<=", ">="}
LOGICAL_OPERATORS = {"&&", "||", "!"}
PUNCTUATION = {";", ",", "(", ")", "{", "}", "[", "]"}

class Token:
    def __init__(self, type_: TokenType, value: str, line: int, column: int, error_msg: str = ""):
        self.type = type_
        self.value = value
        self.line = line
        self.column = column
        self.error_msg = error_msg

    def __repr__(self):
        return f"Token({self.type.value}, '{self.value}', Line:{self.line}, Col:{self.column})"

class SymbolTable:
    def __init__(self):
        # Format: { lexeme: { "type": data_type, "line_declared": line } }
        self.table = {}

    def insert(self, lexeme: str, line: int, inferred_type: str = "Unknown"):
        if lexeme not in self.table:
            self.table[lexeme] = {
                "type": inferred_type,
                "line_declared": line,
                "scope": "Global"
            }
            return True
        return False

    def clear(self):
        self.table.clear()

    def get_all(self):
        return self.table