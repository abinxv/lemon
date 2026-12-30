from enum import Enum
from dataclasses import dataclass

class TokenType(Enum):
    WORD = "word" # a command, ex: say
    TEXT = "text"
    NUMBER = "number"
    PLUS = "plus"
    MINUS = "minus"
    STAR = "star"
    SLASH = "slash"
    LEFT_PARENTHESIS = "lparen"
    RIGHT_PARENTHESIS = "rparen"

@dataclass
class Token:
    type: TokenType
    value: str | int