from enum import Enum
from dataclasses import dataclass

class TokenType(Enum):
    WORD = "word" # say
    TEXT = "text"
    NUMBER = "number"

@dataclass
class Token:
    type: TokenType
    value: str | int