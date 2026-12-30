from lexer import lex
from parser import parse
from tokens import TokenType, Token
import sys


filename = sys.argv[1]

with open(filename) as file:
    for number, line in enumerate(file, start=1):
        try:
            tokens = lex(line)

            if not tokens:
                continue

            instruction = parse(tokens)
        except ValueError as error:
            print(f"{filename}:{number}: {error}")
            continue

        match instruction:
            case ("SAY", value):
                print(value.type, value.value)
