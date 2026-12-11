from enum import Enum
class Tokenizer:
    class Type(Enum):
        STRING = 1
        NUMBER = 2
        BINARYOPERATOR = 3
        UNARYOPERATOR = 4
        MINUS = 5
        LEFT_PAREN = 6
        RIGHT_PAREN = 7
    def __init__(self,type:Type,value):
        self.type = type
        self.value = value
        self.position = 0
