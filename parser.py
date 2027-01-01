from multiprocessing.sharedctypes import Value
from tokens import TokenType


def parse(tokens):

    first = tokens[0]

    if first.type != TokenType.WORD:
        raise ValueError("not valid instruction")

    if first.value == "say":
        return parse_say(tokens)

    raise ValueError(f"i don't know how to {first.value}")


def parse_say(tokens): 
    # say must be followed by text or number

    can_say = [TokenType.TEXT, TokenType.NUMBER]

    if tokens[1].type not in can_say or len(tokens) != 2:
        raise ValueError("say needs text in quotes")

    return ("SAY", tokens[1])


if __name__ == "__main__": # if we just want to run this file by itself
    from lexer import lex
    print(parse(lex(input("enter: "))))