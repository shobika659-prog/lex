class Token:
    def __init__(self, type_, value):
        self.type = type_
        self.value = value

    def __repr__(self):
        return f"Token({self.type}, {self.value})"

class Lexer:
    def __init__(self, input_text):
        self.input = input_text
        self.position = 0
        self.current_char = self.input[0] if self.input else None

    def advance(self):
        self.position += 1
        if self.position >= len(self.input):
            self.current_char = None
        else:
            self.current_char = self.input[self.position]

    def skip_whitespace(self):
        while self.current_char and self.current_char.isspace():
            self.advance()

    def read_number(self):
        result = ''
        while self.current_char and self.current_char.isdigit():
            result += self.current_char
            self.advance()
        return int(result)

    def read_identifier(self):
        result = ''
        while self.current_char and (self.current_char.isalnum() or self.current_char == '_'):
            result += self.current_char
            self.advance()
        return result

    def tokenize(self):
        tokens = []
        while self.current_char:
            if self.current_char.isspace():
                self.skip_whitespace()
                continue
            elif self.current_char.isdigit():
                tokens.append(Token('NUMBER', self.read_number()))
                continue
            elif self.current_char.isalpha() or self.current_char == '_':
                ident = self.read_identifier()
                # Simple keywords
                if ident in ['if', 'else', 'while', 'for', 'int', 'float']:
                    tokens.append(Token('KEYWORD', ident))
                else:
                    tokens.append(Token('IDENTIFIER', ident))
                continue
            elif self.current_char == '+':
                tokens.append(Token('PLUS', '+'))
                self.advance()
            elif self.current_char == '-':
                tokens.append(Token('MINUS', '-'))
                self.advance()
            elif self.current_char == '*':
                tokens.append(Token('MULTIPLY', '*'))
                self.advance()
            elif self.current_char == '/':
                tokens.append(Token('DIVIDE', '/'))
                self.advance()
            elif self.current_char == '=':
                tokens.append(Token('ASSIGN', '='))
                self.advance()
            elif self.current_char == '(':
                tokens.append(Token('LPAREN', '('))
                self.advance()
            elif self.current_char == ')':
                tokens.append(Token('RPAREN', ')'))
                self.advance()
            elif self.current_char == '{':
                tokens.append(Token('LBRACE', '{'))
                self.advance()
            elif self.current_char == '}':
                tokens.append(Token('RBRACE', '}'))
                self.advance()
            elif self.current_char == ';':
                tokens.append(Token('SEMICOLON', ';'))
                self.advance()
            else:
                raise ValueError(f"Invalid character: {self.current_char}")
        tokens.append(Token('EOF', None))
        return tokens

# Example usage
if __name__ == "__main__":
    code = "int x = 5 + 3;"
    lexer = Lexer(code)
    tokens = lexer.tokenize()
    for token in tokens:
        print(token)