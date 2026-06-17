import re
from utils import (
    Token, TokenType, KEYWORDS, ARITHMETIC_OPERATORS, 
    RELATIONAL_OPERATORS, LOGICAL_OPERATORS, PUNCTUATION, SymbolTable
)

class LexicalAnalyzer:
    def __init__(self, source_code: str):
        self.source = source_code
        self.position = 0
        self.line = 1
        self.column = 1
        self.length = len(source_code)
        self.symbol_table = SymbolTable()

    def peek(self) -> str:
        if self.position >= self.length:
            return ""
        return self.source[self.position]

    def advance(self) -> str:
        if self.position >= self.length:
            return ""
        char = self.source[self.position]
        self.position += 1
        if char == '\n':
            self.line += 1
            self.column = 1
        else:
            self.column += 1
        return char

    def tokenize(self) -> list:
        tokens = []
        self.symbol_table.clear()

        while self.position < self.length:
            char = self.peek()

            # 1. Skip Whitespaces
            if char.isspace():
                self.advance()
                continue

            # 2. String Literals
            if char == '"':
                tokens.append(self.match_string_literal())
                continue

            # 3. Identifiers & Keywords
            if char.isalpha() or char == '_':
                token = self.match_identifier_or_keyword()
                tokens.append(token)
                if token.type == TokenType.IDENTIFIER:
                    # Inferred type look-behind parser helper logic
                    inferred = "Unknown"
                    if len(tokens) > 1 and tokens[-2].value in {"int", "float", "char", "double", "void"}:
                        inferred = tokens[-2].value
                    self.symbol_table.insert(token.value, token.line, inferred)
                continue

            # 4. Numeric Literals (Integers & Floats)
            if char.isdigit():
                tokens.append(self.match_numeric_literal())
                continue

            # 5. Complex Operators & Delimiters
            token = self.match_operators_and_punctuation()
            if token:
                tokens.append(token)
                continue

            # 6. Error Handling: Invalid Characters
            err_char = self.advance()
            tokens.append(Token(
                TokenType.ERROR, err_char, self.line, self.column - 1,
                f"Lexical Error: Unrecognized character '{err_char}'"
            ))

        return tokens

    def match_string_literal(self) -> Token:
        start_line = self.line
        start_col = self.column
        lexeme = self.advance() # consume opening quote
        
        while self.peek() != '"' and self.position < self.length:
            if self.peek() == '\n': # Unclosed string literal across lines
                break
            lexeme += self.advance()

        if self.peek() == '"':
            lexeme += self.advance() # consume closing quote
            return Token(TokenType.STRING_LITERAL, lexeme, start_line, start_col)
        else:
            return Token(TokenType.ERROR, lexeme, start_line, start_col, "Lexical Error: Unterminated string literal")

    def match_identifier_or_keyword(self) -> Token:
        start_line = self.line
        start_col = self.column
        lexeme = ""
        
        while self.peek().isalnum() or self.peek() == '_':
            lexeme += self.advance()

        if lexeme in KEYWORDS:
            return Token(TokenType.KEYWORD, lexeme, start_line, start_col)
        return Token(TokenType.IDENTIFIER, lexeme, start_line, start_col)

    def match_numeric_literal(self) -> Token:
        start_line = self.line
        start_col = self.column
        lexeme = ""
        
        while self.peek().isdigit():
            lexeme += self.advance()

        # Check for fractional float component
        if self.peek() == '.':
            lexeme += self.advance()
            if not self.peek().isdigit():
                # Handling malformed float values (e.g., "123.")
                return Token(TokenType.ERROR, lexeme, start_line, start_col, "Lexical Error: Malformed fractional float number")
            while self.peek().isdigit():
                lexeme += self.advance()
            
            # Catch trailing identifiers attached to numbers (e.g., 12.34x)
            if self.peek().isalpha() or self.peek() == '_':
                lexeme += self.advance()
                return Token(TokenType.ERROR, lexeme, start_line, start_col, "Lexical Error: Invalid identifier naming convention suffix")
            return Token(TokenType.FLOAT_LITERAL, lexeme, start_line, start_col)

        # Catch trailing identifiers attached to integers (e.g., 123x)
        if self.peek().isalpha() or self.peek() == '_':
            lexeme += self.advance()
            return Token(TokenType.ERROR, lexeme, start_line, start_col, "Lexical Error: Invalid identifier naming convention suffix")
            
        return Token(TokenType.INT_LITERAL, lexeme, start_line, start_col)

    def match_operators_and_punctuation(self) -> Token:
        start_line = self.line
        start_col = self.column
        char = self.peek()

        # Lookahead for 2-character double composite operators
        if self.position + 1 < self.length:
            two_chars = self.source[self.position:self.position+2]
            if two_chars in RELATIONAL_OPERATORS:
                self.advance(); self.advance()
                return Token(TokenType.REL_OP, two_chars, start_line, start_col)
            if two_chars in ARITHMETIC_OPERATORS:
                self.advance(); self.advance()
                return Token(TokenType.ARITH_OP, two_chars, start_line, start_col)
            if two_chars in LOGICAL_OPERATORS:
                self.advance(); self.advance()
                return Token(TokenType.LOG_OP, two_chars, start_line, start_col)

        # 1-character evaluation paths
        if char == '=':
            return Token(TokenType.ASSIGN_OP, self.advance(), start_line, start_col)
        if char in RELATIONAL_OPERATORS:
            return Token(TokenType.REL_OP, self.advance(), start_line, start_col)
        if char in ARITHMETIC_OPERATORS:
            return Token(TokenType.ARITH_OP, self.advance(), start_line, start_col)
        if char in LOGICAL_OPERATORS:
            return Token(TokenType.LOG_OP, self.advance(), start_line, start_col)
        if char in PUNCTUATION:
            return Token(TokenType.PUNCTUATION, self.advance(), start_line, start_col)

        return None