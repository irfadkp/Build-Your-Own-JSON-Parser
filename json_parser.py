#!/usr/bin/env python3
"""
JSON Parser Implementation
A complete JSON parser built from scratch for learning purposes.
Supports all JSON value types: objects, arrays, strings, numbers, booleans, and null.
"""

import sys
import re


class TokenType:
    """Token types for JSON lexical analysis"""
    LBRACE = 'LBRACE'          # {
    RBRACE = 'RBRACE'          # }
    LBRACKET = 'LBRACKET'      # [
    RBRACKET = 'RBRACKET'      # ]
    COLON = 'COLON'            # :
    COMMA = 'COMMA'            # ,
    STRING = 'STRING'          # "..."
    NUMBER = 'NUMBER'          # 123, -45.67, 1.5e10
    TRUE = 'TRUE'              # true
    FALSE = 'FALSE'            # false
    NULL = 'NULL'              # null
    EOF = 'EOF'                # End of file


class Token:
    """Represents a single token in the JSON input"""
    def __init__(self, type, value, position):
        self.type = type
        self.value = value
        self.position = position
    
    def __repr__(self):
        return f"Token({self.type}, {self.value!r}, pos={self.position})"


class JSONLexerError(Exception):
    """Exception raised for lexical analysis errors"""
    pass


class JSONParseError(Exception):
    """Exception raised for parsing errors"""
    pass


class JSONLexer:
    """
    Lexical analyzer (tokenizer) for JSON.
    Converts input string into a stream of tokens.
    """
    
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.line = 1
        self.column = 1
        self.current_char = self.text[0] if text else None
    
    def error(self, message):
        """Raise a lexer error with position information"""
        raise JSONLexerError(
            f"Lexer error at line {self.line}, column {self.column}: {message}"
        )
    
    def advance(self):
        """Move to the next character in the input"""
        if self.current_char == '\n':
            self.line += 1
            self.column = 1
        else:
            self.column += 1
        
        self.pos += 1
        if self.pos >= len(self.text):
            self.current_char = None
        else:
            self.current_char = self.text[self.pos]
    
    def peek(self, offset=1):
        """Look ahead at the next character without consuming it"""
        peek_pos = self.pos + offset
        if peek_pos >= len(self.text):
            return None
        return self.text[peek_pos]
    
    def skip_whitespace(self):
        """Skip whitespace characters (space, tab, newline, carriage return)"""
        while self.current_char is not None and self.current_char in ' \t\n\r':
            self.advance()
    
    def read_string(self):
        r"""
        Parse a JSON string.
        Handles escape sequences: \", \\, \/, \b, \f, \n, \r, \t, \uXXXX
        """
        result = []
        start_pos = self.pos
        
        # Skip opening quote
        self.advance()
        
        while self.current_char is not None and self.current_char != '"':
            if self.current_char == '\\':
                # Handle escape sequences
                self.advance()
                if self.current_char is None:
                    self.error("Unterminated string")
                
                escape_chars = {
                    '"': '"',
                    '\\': '\\',
                    '/': '/',
                    'b': '\b',
                    'f': '\f',
                    'n': '\n',
                    'r': '\r',
                    't': '\t'
                }
                
                if self.current_char in escape_chars:
                    result.append(escape_chars[self.current_char])
                    self.advance()
                elif self.current_char == 'u':
                    # Unicode escape sequence \uXXXX
                    self.advance()
                    hex_digits = ''
                    for _ in range(4):
                        if self.current_char is None or self.current_char not in '0123456789abcdefABCDEF':
                            self.error("Invalid unicode escape sequence")
                        hex_digits += self.current_char
                        self.advance()
                    result.append(chr(int(hex_digits, 16)))
                else:
                    self.error(f"Invalid escape sequence: \\{self.current_char}")
            else:
                # Control characters (0x00-0x1F) must be escaped
                if ord(self.current_char) < 0x20:
                    self.error("Unescaped control character in string")
                result.append(self.current_char)
                self.advance()
        
        if self.current_char != '"':
            self.error("Unterminated string")
        
        # Skip closing quote
        self.advance()
        
        return ''.join(result)
    
    def read_number(self):
        """
        Parse a JSON number.
        Format: ['-'] digit+ ['.' digit+] [('e'|'E') ['+' | '-'] digit+]
        """
        start_pos = self.pos
        
        # Optional minus sign
        if self.current_char == '-':
            self.advance()
        
        # Integer part
        if self.current_char == '0':
            self.advance()
            # After 0, must be '.', 'e', 'E', or end of number
            if self.current_char is not None and self.current_char.isdigit():
                self.error("Leading zeros are not allowed")
        elif self.current_char is not None and self.current_char.isdigit():
            while self.current_char is not None and self.current_char.isdigit():
                self.advance()
        else:
            self.error("Invalid number")
        
        # Optional decimal part
        if self.current_char == '.':
            self.advance()
            if self.current_char is None or not self.current_char.isdigit():
                self.error("Digit expected after decimal point")
            while self.current_char is not None and self.current_char.isdigit():
                self.advance()
        
        # Optional exponent part
        if self.current_char in 'eE':
            self.advance()
            if self.current_char in '+-':
                self.advance()
            if self.current_char is None or not self.current_char.isdigit():
                self.error("Digit expected in exponent")
            while self.current_char is not None and self.current_char.isdigit():
                self.advance()
        
        number_str = self.text[start_pos:self.pos]
        
        # Convert to appropriate Python type
        if '.' in number_str or 'e' in number_str or 'E' in number_str:
            return float(number_str)
        else:
            return int(number_str)
    
    def read_keyword(self, keyword):
        """Read and verify a keyword (true, false, null)"""
        start_pos = self.pos
        for char in keyword:
            if self.current_char != char:
                self.error(f"Invalid keyword")
            self.advance()
        return keyword
    
    def get_next_token(self):
        """Get the next token from the input"""
        while self.current_char is not None:
            # Skip whitespace
            if self.current_char in ' \t\n\r':
                self.skip_whitespace()
                continue
            
            position = (self.line, self.column)
            
            # Single character tokens
            if self.current_char == '{':
                self.advance()
                return Token(TokenType.LBRACE, '{', position)
            
            if self.current_char == '}':
                self.advance()
                return Token(TokenType.RBRACE, '}', position)
            
            if self.current_char == '[':
                self.advance()
                return Token(TokenType.LBRACKET, '[', position)
            
            if self.current_char == ']':
                self.advance()
                return Token(TokenType.RBRACKET, ']', position)
            
            if self.current_char == ':':
                self.advance()
                return Token(TokenType.COLON, ':', position)
            
            if self.current_char == ',':
                self.advance()
                return Token(TokenType.COMMA, ',', position)
            
            # String
            if self.current_char == '"':
                value = self.read_string()
                return Token(TokenType.STRING, value, position)
            
            # Number
            if self.current_char == '-' or self.current_char.isdigit():
                value = self.read_number()
                return Token(TokenType.NUMBER, value, position)
            
            # Keywords: true, false, null
            if self.current_char == 't':
                self.read_keyword('true')
                return Token(TokenType.TRUE, True, position)
            
            if self.current_char == 'f':
                self.read_keyword('false')
                return Token(TokenType.FALSE, False, position)
            
            if self.current_char == 'n':
                self.read_keyword('null')
                return Token(TokenType.NULL, None, position)
            
            # Unknown character
            self.error(f"Unexpected character: {self.current_char!r}")
        
        # End of input
        return Token(TokenType.EOF, None, (self.line, self.column))


class JSONParser:
    """
    Recursive descent parser for JSON.
    Converts token stream into Python data structures.
    """
    
    def __init__(self, lexer):
        self.lexer = lexer
        self.current_token = self.lexer.get_next_token()
    
    def error(self, message):
        """Raise a parser error with position information"""
        pos = self.current_token.position
        raise JSONParseError(
            f"Parse error at line {pos[0]}, column {pos[1]}: {message}"
        )
    
    def advance(self):
        """Move to the next token"""
        self.current_token = self.lexer.get_next_token()
    
    def expect(self, token_type):
        """Consume a token of the expected type or raise an error"""
        if self.current_token.type != token_type:
            self.error(f"Expected {token_type}, got {self.current_token.type}")
        self.advance()
    
    def parse_value(self):
        """
        Parse a JSON value.
        value = object | array | string | number | true | false | null
        """
        token = self.current_token
        
        if token.type == TokenType.LBRACE:
            return self.parse_object()
        
        elif token.type == TokenType.LBRACKET:
            return self.parse_array()
        
        elif token.type == TokenType.STRING:
            self.advance()
            return token.value
        
        elif token.type == TokenType.NUMBER:
            self.advance()
            return token.value
        
        elif token.type == TokenType.TRUE:
            self.advance()
            return True
        
        elif token.type == TokenType.FALSE:
            self.advance()
            return False
        
        elif token.type == TokenType.NULL:
            self.advance()
            return None
        
        else:
            self.error(f"Unexpected token: {token.type}")
    
    def parse_object(self):
        """
        Parse a JSON object.
        object = '{' [pair (',' pair)*] '}'
        pair = STRING ':' value
        """
        result = {}
        
        self.expect(TokenType.LBRACE)
        
        # Empty object
        if self.current_token.type == TokenType.RBRACE:
            self.advance()
            return result
        
        # Parse first pair
        if self.current_token.type != TokenType.STRING:
            self.error("Object key must be a string")
        
        key = self.current_token.value
        self.advance()
        
        self.expect(TokenType.COLON)
        
        value = self.parse_value()
        result[key] = value
        
        # Parse remaining pairs
        while self.current_token.type == TokenType.COMMA:
            self.advance()
            
            if self.current_token.type != TokenType.STRING:
                self.error("Object key must be a string")
            
            key = self.current_token.value
            self.advance()
            
            self.expect(TokenType.COLON)
            
            value = self.parse_value()
            result[key] = value
        
        self.expect(TokenType.RBRACE)
        
        return result
    
    def parse_array(self):
        """
        Parse a JSON array.
        array = '[' [value (',' value)*] ']'
        """
        result = []
        
        self.expect(TokenType.LBRACKET)
        
        # Empty array
        if self.current_token.type == TokenType.RBRACKET:
            self.advance()
            return result
        
        # Parse first element
        result.append(self.parse_value())
        
        # Parse remaining elements
        while self.current_token.type == TokenType.COMMA:
            self.advance()
            result.append(self.parse_value())
        
        self.expect(TokenType.RBRACKET)
        
        return result
    
    def parse(self):
        """Parse the JSON input and return the result"""
        result = self.parse_value()
        
        # Ensure we've consumed all input
        if self.current_token.type != TokenType.EOF:
            self.error("Unexpected content after JSON value")
        
        return result


def parse_json(text):
    """
    Parse a JSON string and return the corresponding Python object.
    
    Args:
        text: JSON string to parse
    
    Returns:
        Python object (dict, list, str, int, float, bool, or None)
    
    Raises:
        JSONLexerError: If lexical analysis fails
        JSONParseError: If parsing fails
    """
    lexer = JSONLexer(text)
    parser = JSONParser(lexer)
    return parser.parse()


def main():
    """
    Main entry point for the JSON parser CLI.
    Usage: python json_parser.py <filename>
    Exit codes: 0 for valid JSON, 1 for invalid JSON
    """
    if len(sys.argv) != 2:
        print("Usage: python json_parser.py <filename>", file=sys.stderr)
        sys.exit(1)
    
    filename = sys.argv[1]
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        result = parse_json(content)
        print(f"Valid JSON")
        print(f"Parsed result: {result}")
        sys.exit(0)
    
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found", file=sys.stderr)
        sys.exit(1)
    
    except (JSONLexerError, JSONParseError) as e:
        print(f"Invalid JSON: {e}", file=sys.stderr)
        sys.exit(1)
    
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()

