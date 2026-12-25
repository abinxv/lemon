from tokens import TokenType, Token
# say "abinav is gooning"
def lex(line):

    tokens = []
    position = 0

    while position < len(line):
        char = line[position]

        if char.isspace():
            position += 1

        elif char == '"':
            end = line.find('"', position + 1)

            if end == -1:
                raise ValueError("close the quotes nga")

            tokens.append(Token(TokenType.TEXT, line[position + 1:end]))
            position = end + 1



        elif char.isalpha():
            end = position
            while end < len(line) and line[end].isalpha():
                end +=1
            tokens.append(Token(TokenType.WORD, line[position:end]))
            position = end

        elif char.isdecimal():
            end = position
            while end < len(line) and line[end].isdecimal():
                end +=1
            tokens.append(Token(TokenType.NUMBER, int(line[position:end])))
            position = end

        else:
            raise ValueError(f"I don't know what you mean with {char}")

    return tokens
            
if __name__ == "__main__":
    print(lex("say 2"))


