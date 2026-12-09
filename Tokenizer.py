from enum import Enum


class type(Enum):


class Tokenizer:
    def __init__(self,type,value):
        self.type = type
        self.value = value
        self.position = 0
    def __str__(self) -> str:
        return f'{self.type} {self.value}'