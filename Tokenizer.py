from enum import Enum
class Tokenizer:
    class Type(Enum):
        MINUS = 1
        NUMBER = 2
        BINARYOPERATOR = 3
        UNARYOPERATOR = 4
        LEFT_PAREN = 5
        RIGHT_PAREN = 6
    def __init__(self,type:Type,value):
        self.type = type
        self.value = value
        self.position = 0
