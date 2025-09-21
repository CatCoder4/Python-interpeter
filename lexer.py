# equalsToken
# BinaryOperator
# number
# identifier
# openParen
# closeParem

from enum import Enum


# types of tokens
class TokenType(Enum):
  Equals = 1 # =
  BinaryOperator = 2 # 1 + 2
  Number = 3 # 2
  Identifier = 4 # asasasa
  OpenParen = 5 # (
  CloseParen = 6 # )
  SemiColon = 7 # ;
  let = 8 # let
  const = 9 # const
  Dot = 10 # .
  ifToken = 11 # if
  EOF = 12 # end of file
  openBracket = 13 # {
  closeBracket = 14 # }
  compareEquals = 15 # ==
  comma = 16 # ,
  colon = 17 # :
  whileLoop = 18 # while
  Quotes = 19 # "" 
  printBlt = 20 # print() // built in function
  openBrace = 21 # [
  closeBrace = 22 # ]
  commentPrefix = 23 # //


# keywprds
KEYWORDS = {
  'let': TokenType.let.value,
  'const': TokenType.const.value,
  'if': TokenType.ifToken.value,
  'while': TokenType.whileLoop.value,
  'print': TokenType.printBlt.value
}


def isInt(val: str):
  return val.isdigit()

def isalpha(val: str):
  if val == '!' or val == '@' or val == '#' or val == '$':
    return True
  else:
    return val.upper() != val.lower()

def MakeToken(val: str, tp: TokenType):
  return { 'value': val, 'type': tp }

def isSkipable(val: str):
  return val == ' ' or val == '\n' or val == '\t'

def tokenize(sourceCode: str):
  src = list(sourceCode)
  tokens = []

  while len(src) > 0:

    if len(src) > 1:
      if src[0] + src[1] == '==':
        tokens.append(MakeToken(src.pop(0) + src.pop(0), TokenType.compareEquals.value))
      elif src[0] + src[1] == "//":
        while len(src) > 0 and src[0] != "\n":
            try:
                src.pop(0)
            except IndexError:
                break
    if len(src) <= 0:
      break
    if src[0] == '=':
      tokens.append(MakeToken(src.pop(0), TokenType.Equals.value))
    elif src[0] == ';':
      tokens.append(MakeToken(src.pop(0), TokenType.SemiColon.value))
    elif src[0] == '(':
      tokens.append(MakeToken(src.pop(0), TokenType.OpenParen.value))
    elif src[0] == ')':
      tokens.append(MakeToken(src.pop(0), TokenType.CloseParen.value))
    elif src[0] == '{':
      tokens.append(MakeToken(src.pop(0), TokenType.openBracket.value))
    elif src[0] == '}':
      tokens.append(MakeToken(src.pop(0), TokenType.closeBracket.value))
    elif src[0] == '+' or src[0] == '-' or src[0] == '*' or src[0] == '/' or src[0] == '%' or src[0] == '>' or src[0] == '<':
      tokens.append(MakeToken(src.pop(0), TokenType.BinaryOperator.value))
    elif src[0] == '.':
      tokens.append(MakeToken(src.pop(0), TokenType.Dot.value))
    elif src[0] == ',':
      tokens.append(MakeToken(src.pop(0), TokenType.comma.value))
    elif src[0] == ':':
      tokens.append(MakeToken(src.pop(0), TokenType.colon.value))
    elif src[0] == "'" or src[0] == '"':
      tokens.append(MakeToken(src.pop(0), TokenType.Quotes.value))
    elif src[0] == "[":
      tokens.append(MakeToken(src.pop(0), TokenType.openBrace.value))
    elif src[0] == "]":
      tokens.append(MakeToken(src.pop(0), TokenType.closeBrace.value))
    else:
      # handle multi charecter tokens

      if isalpha(src[0]):
        S = ''
        while len(src) > 0 and isalpha(src[0]):
          S = S + src.pop(0)
        reserved = KEYWORDS.get(S)
        if type(reserved) == int:
          tokens.append(MakeToken(S, reserved))
        else:
          tokens.append(MakeToken(S, TokenType.Identifier.value))
      elif isInt(src[0]):
        num = ''
        while len(src) > 0 and isInt(src[0]):
          num = num + src.pop(0)
        tokens.append(MakeToken(num, TokenType.Number.value))
      elif isSkipable(src[0]):
        src.pop(0)
      else:
        print('token not found <lexer error> Token:', src[0])
        exit()

  tokens.append(MakeToken('EOF', TokenType.EOF.value))
  return tokens


'''with open('text.txt', 'r') as F:
  output = tokenize(F.read())
  print(output)'''