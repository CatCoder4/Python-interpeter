from lexer import tokenize
from lexer import TokenType


class Parser():
  tokens = []

  def at(self):
    return self.tokens[0]

  def eat(self):
    return self.tokens.pop(0)
  
  def expect(self, tp, err):
    prev = self.tokens.pop(0)
    if not prev or prev.get('type') != tp:
      print(f'expected token not found. expected type: {tp} Error: {err}, {prev}')
      quit()
    
    return prev

  def notEof(self):
    return self.at().get('type') != TokenType.EOF.value

  def produceAST(self ,sourceCode):
    self.tokens = tokenize(sourceCode)
    
    program = {
      'kind': "Program",
      'body': []
    }

    # parse the file until the end of it
    while (self.notEof()):  
        program.get('body').append(self.parseStmt())

    return program


  def parseStmt(self):
    tk = self.at().get('type')

    match tk:
      # built in functions
      case TokenType.printBlt.value:
        return self.parsePrint()

      # statements
      case TokenType.let.value:
        return self.parseDeclareVar()
      case TokenType.const.value:
        return self.parseDeclareVar()
      case TokenType.ifToken.value:
        return self.parseIfStatement()
      case TokenType.whileLoop.value:
        return self.parseWhileLoop()
      case _:
        return self.parseExpr()
  
  def parsePrint(self):
    self.eat()    
    self.expect(TokenType.OpenParen.value, 'expected opening parenthasis after built in function :: print')
    printiable = self.parseExpr()
    self.expect(TokenType.CloseParen.value, 'expected closing parenthasis after print value :: print(value')
    return { "kind": "printFunction", "printVal": printiable }

  def parseIfStatement(self):
    '''
      if(3 > 4) {
        // do something 
      }
    '''
    self.eat()
    self.expect(TokenType.OpenParen.value, 'opening parenthasis expected after if statement')
    condition = self.parseConditionalExpr()
    self.expect(TokenType.CloseParen.value, 'closing parenthasis expected after if statement condition')
    self.expect(TokenType.openBracket.value, "expected opening bracket after condition")
    val = {'kind': 'Program', 'body': [self.parseStmt()]}
    while self.at()["type"] != TokenType.closeBracket.value and self.notEof():
      val['body'].append(self.parseStmt())
    self.expect(TokenType.closeBracket.value, "expected Closing bracket after if statment code block")
    return { 'kind': 'IfStatement', 'condition': condition, 'codeBlock': val }


  def parseWhileLoop(self):
    self.eat()
    self.expect(TokenType.OpenParen.value, 'expected open parenthisasis after while keyword')
    condition = self.parseConditionalExpr()
    self.expect(TokenType.CloseParen.value, 'expected closing parenthasis after while loop condition')
    self.expect(TokenType.openBracket.value, "expected bracket after condition")
    val = {'kind': 'Program', 'body': [self.parseStmt()]}
    while self.at()["type"] != TokenType.closeBracket.value and self.notEof():
      val['body'].append(self.parseStmt())
    self.expect(TokenType.closeBracket.value, 'expected closing bracket after while loop code block')
    return { 'kind': 'whileLoop', 'condition': condition, 'codeblock': val}
  
  def parseDeclareVar(self):
    isConstant = self.eat().get('type') == TokenType.const.value
    ident = self.expect(TokenType.Identifier.value, 'no identifier found')

    if self.at().get('type') == TokenType.SemiColon.value:
      self.eat()
      if isConstant:
        print('cannot add semicolon to constant var')
        quit()
      
      return { 'kind': 'VarDeclare', 'identifier': ident , 'constant': False,  'value': None}

    self.expect(TokenType.Equals.value, 'expected equals token after variable declaration')

    declaration = { 'kind': 'VarDeclare', 'identifier': ident.get('value') , 'constant': isConstant,  'value': self.parseExpr()}
    if self.at().get('type') == TokenType.SemiColon.value:
      self.eat()
    return declaration
  

  def parseExpr(self):
    return self.parseObjectExpr()
  
  def parseObjectExpr(self):
    if self.at()['value'] != '{': return self.parseListExpr()
    self.eat()

    declaration = { 'kind': 'ObjectExpr', 'properties': []}

    while self.at()["type"] != TokenType.closeBracket.value and self.notEof():
      property = { 'key': '', 'value': None}
      key = self.expect(TokenType.Identifier.value, 'expected identifier name for key')
      property['key'] = key['value']
      self.expect(TokenType.colon.value, 'expected colon after key')
      value = self.parseStmt()
      self.expect(TokenType.comma.value, 'expected comma after key and value pair')
      property['value'] = value
      declaration['properties'].append(property)
    self.eat()

    return declaration
  

  # ["dada", 123, True]
  def parseListExpr(self):
    if self.at()['value'] != '[': return self.parseAssignmentExpr()
    self.eat()

    declaration = { "kind": 'array', "elements": [] }
    declaration['elements'].append(self.parseStmt())
    while self.at()["type"] != TokenType.closeBracket.value and self.notEof() and self.at()['type'] == TokenType.comma.value:
      self.eat()
      value = self.parseStmt()
      declaration['elements'].append(value)
    self.expect(TokenType.closeBrace.value, "expected closing brace '[' for array")

    return declaration


  def parseAssignmentExpr(self):
    left = self.parseObjAssignmentExpr()

    # lele[1]
    if self.at()['type'] == TokenType.openBrace.value:
      self.eat()
      value = self.parsePrimaryExpr()
      if value['kind'] != "NumericLiterel":
        print("input a number for index")
        exit()
      self.eat()
      if self.at()['type'] == TokenType.Equals.value:
        self.eat()
        newVal = self.parseStmt()
        return { 'kind': 'ListAssignmentExpr', "assigne": left, "index": value, "newVal": newVal}
      return { 'kind': 'ListIndexExpr', "assigne": left, "index": value }

    if self.at().get('type') == TokenType.Equals.value:
      self.eat()
      value = self.parseObjectExpr()
      return { 'value': value, 'assigne': left, 'kind': 'assignmentExpr' }
    
    return left
  
  def parseObjAssignmentExpr(self):
    left = self.parseConditionalExpr()

    if self.at()['type'] == TokenType.Dot.value:
      self.eat()
      propertyName = self.parseObjAssignmentExpr()
      return { 'kind': 'ObjAssignmentExpr', 'assigne': left, 'propertyName': propertyName }

    return left

  def parseConditionalExpr(self):
    left = self.parseAdditiveExpr()


    while(len(self.tokens) > 0 and self.at().get('value') == ">" or self.at().get('value') == '<' or self.at().get('value') == '=='):
      operator = self.eat().get('value')
      right = self.parseAdditiveExpr()
      left = {
        'kind': 'ConditionalExpr',
        'left': left,
        'right': right,
        'operator': operator
      }

    return left

  def parseAdditiveExpr(self):
    left = self.parseMultiExpr()

    while(len(self.tokens) > 0 and self.at().get('value') == "+" or self.at().get('value') == '-'):
      operator = self.eat().get('value')
      right = self.parseMultiExpr()
      left = {
        'kind': 'BinaryExpr',
        'left': left,
        'right': right,
        'operator': operator
      }

    return left
  
  
  def parseMultiExpr(self):
    left = self.parsePrimaryExpr()

    while(len(self.tokens) > 0 and self.at().get('value') == "/" or self.at().get('value') == '*' or self.at().get('value' == '%')):
      operator = self.eat().get('value')
      right = self.parsePrimaryExpr()
      left = {
        'kind': 'BinaryExpr',
        'left': left,
        'right': right,
        'operator': operator
      }

    return left

  def parsePrimaryExpr(self):
    tk = self.at().get('type')
  
    match tk:
      case TokenType.Number.value:
        if self.tokens[1].get('type') == TokenType.Dot.value:
          FirstVal = self.eat()['value']
          self.eat()
          secondVal = self.expect(TokenType.Number.value, "Expected number after dot. Remove dot in case of a full number")['value']
          num = f'{FirstVal}.{secondVal}'
          return {  'kind': 'NumericLiterel', 'value': float(num) }
        else:
          return { 'kind': 'NumericLiterel', 'value': float(self.eat().get('value'))}
      case TokenType.Quotes.value:
        self.eat()
        string = self.eat()['value']
        while self.at()['type'] != TokenType.Quotes and self.notEof():
          string = f'{string} {self.eat()['value']}'
        self.eat()
        return { 'kind': 'stringLiterel', 'value': str(string) }
      case TokenType.Dot.value:
        self.eat()
        val = self.expect(TokenType.Number.value, 'Expected number after dot. Remove dot in case of a full number')['value']
        num = f'0.{val}'
        return {  'kind': 'NumericLiterel', 'value': float(num) }
      case TokenType.Identifier.value:
        return { 'kind': 'Identifier', 'symbol': self.eat().get('value')}
      case TokenType.OpenParen.value:
        self.eat()
        value = self.parseExpr()
        self.expect(TokenType.CloseParen.value, 'expected close parenthasis')
        return value
      case _:
        print('unexpeted token found during parsing <parser error> Token: ', self.at())
        exit()
      


# testing
#src = '1 + 2 * 3'
#parse = Parser()
#print(parse.produceAST(src))