from tokens import TokenType, Token
# say "abinav is 20"
def lex(line):

    tokens = []
    position = 0
    symbols = {
        "+": TokenType.PLUS,
        "-": TokenType.MINUS,
        "*": TokenType.STAR,
        "/": TokenType.SLASH,
        "(": TokenType.LEFT_PARENTHESIS,
        ")": TokenType.RIGHT_PARENTHESIS,
    }

    while position < len(line):
        char = line[position]

        if char.isspace(): # we can just skip it if it's a white space
            position += 1

        elif char == '"': # now the actual text starts
            end = line.find('"', position + 1)

            if end == -1:
                raise ValueError("close the quotes nga")

            tokens.append(Token(TokenType.TEXT, line[position + 1:end]))
            position = end + 1



        elif char.isalpha():
            end = position
            while end < len(line) and line[end].isalpha(): # iterate up til 'y' in say
                end +=1
            tokens.append(Token(TokenType.WORD, line[position:end]))
            position = end

        elif char.isdecimal():
            end = position
            while end < len(line) and line[end].isdecimal():
                end +=1
            tokens.append(Token(TokenType.NUMBER, int(line[position:end])))
            position = end

        elif char in symbols: 
            # symbols dict makes it easier rather than typing diff statement for each symbol
            tokens.append(Token(symbols[char], char))
            position += 1

        else:
            raise ValueError(f"I don't know what you mean with {char}")

    return tokens
            
if __name__ == "__main__":
    for token in lex(input("enter: ")): # if we just want to run this file by itself
        print(token)


