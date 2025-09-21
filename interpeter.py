from env import enviorment
from values import makeNull, makeBool


printables = []
def EvalProgram(program, env):
  
  lastEvaluated = { 'type': 'null', 'value': None }


  for stmt in program.get('body'):
    lastEvaluated = evaluate(stmt, env)

  return printables

def EvalDeclareVar(declaration, env):
  if declaration.get("value"):
    value = evaluate(declaration.get('value'), env)
  else:
    makeNull() 
  return env.declareVar(declaration.get('identifier'), value, declaration.get("constant"))

def evalAssignment(node, env):
  if node.get('assigne').get('kind') != 'Identifier' and node.get('assigne').get('kind') != 'ObjAssignmentExpr':
    print('cannot assign non identifier tokens')
    quit()
  if node.get('assigne').get('kind') == 'ObjAssignmentExpr':
    Expr = node.get('assigne')
    #var = env.lookUpVar(Expr['ObjName'].get('symbol'))
    varname = Expr['assigne']['symbol']
    return env.assignObj(varname, evaluate(node['value'], env), Expr['propertyName']['symbol'])
  else:
    varname = node.get('assigne').get('symbol')
    return env.assignVar(varname, evaluate(node.get('value'), env))

def evalNumericBinaryExpr(left, right, operator):
  result = 0
  if operator == '+':
    result = left + right
  elif operator == '-':
    result = left - right
  elif operator == '*':
    result = left * right
  elif operator == '/':
    result = left / right
  elif operator == '%':
    result = left % right
  
  return { 'type': 'Number', 'value': result }

def EvalBinaryExpr(binop, env):
  left = evaluate(binop.get('left'), env)
  right = evaluate(binop.get('right'), env)

  if left.get('type') != 'Number' or right.get('type') != 'Number':
    return { 'type': 'null', 'value': None }
  elif left.get('type') != 'Number' and right.get('type') != 'Number':
    return { 'type': 'null', 'value': None }
  

  return evalNumericBinaryExpr(left.get('value'), right.get('value'), binop.get('operator'))

def EvalIdentifier(ident, env):
  val = env.lookUpVar(ident.get('symbol'))
  return val

def EvalConditionalExpr(EXPR, env):
  left = evaluate(EXPR['left'], env)
  right = evaluate(EXPR['right'], env)
  operator = EXPR['operator']

  if left.get('type') != 'Number' or right.get('type') != 'Number':
    return makeBool(False)
  elif left.get('type') != 'Number' and right.get('type') != 'Number':
    return makeBool(False)
  
  if operator == '>':
    val = left['value'] > right['value']
  elif operator == '<':
    val = left['value'] < right['value']
  elif operator == '==':
    val = left['value'] == right['value']

  return makeBool(val)

def EvalIfStatement(stmt, env):
  bool = EvalConditionalExpr(stmt['condition'], env)['value']
  if bool:
    return evaluate(stmt['codeBlock'], env)
  else:
    print('condition false')
    return makeBool(False)

def EvalObjectExpr(Object, env):
  
  props = {}
  for property in Object['properties']:
    props[property['key']] = evaluate(property['value'], env)

  return {'type': 'Object', 'value': props, 'kind': 'userObj'}

def EvalWhileLoop(loop, env):
  while evaluate(loop['condition'], env)['value']:
    evaluate(loop['codeblock'], env)

  
  print('while loop ended')
  return

# let x = 3
# { 'kind': 'Identifier', 'value': 3 }
def evalObjAssignmentExpr(EXPR, env):
  print(EXPR)
  Name = evaluate(EXPR['assigne'], env)
  print(Name)
  if Name['type'] != 'Object':
    print('cannot acces the properties of a non-Object variable')
    quit()
  propName = EXPR['propertyName']['symbol']
  return Name['value'][propName]

# [{'kind': 'array', 'elements': [{'kind': 'stringLiterel', 'value': 'amazing'}]}]

def evalListExpr(list ,env):
  
  elements = []
  for element in list['elements']:
    elements.append(evaluate(element, env))
  
  return { "type": "Array", "value": elements}

# [{'kind': 'ListAssignmentExpr', 'assigne': {'kind': 'Identifier', 'symbol': 'am'}, 'index': {'kind': 'NumericLiterel', 'value': 1.0}}]
def evalListIndexExpr(node, env):
  name = evaluate(node['assigne'], env)
  if name['type'] != 'Array':
    print('cannot return of a index of a non list expression')
    quit()

  ind = node['index']
  return name['value'][int(ind['value'])]

def evalListAssignmentExpr(node, env):
  name = evaluate(node['assigne'], env)
  if name['type'] != 'Array':
    print('cannot return of a index of a non list expression')
    quit()

  ind = node['index']
  element = node['assigne']['symbol']
  env.assignList(element, node['newVal'], int(ind['value']))
  

def evaluate(AstNode, env):

  match AstNode.get('kind'):
    case 'Program':
      return EvalProgram(AstNode, env)
    case 'NumericLiterel':
      return { 'type': 'Number', 'value': AstNode.get('value') }
    case 'stringLiterel':
      return { 'type': 'string', "value": AstNode.get('value') }
    case 'BinaryExpr':
      return EvalBinaryExpr(AstNode, env)
    case 'VarDeclare':
      return EvalDeclareVar(AstNode, env)
    case 'assignmentExpr':
      return evalAssignment(AstNode, env)
    case 'Identifier':
      return EvalIdentifier(AstNode, env)
    case 'ConditionalExpr':
      return EvalConditionalExpr(AstNode, env)
    case 'ObjectExpr':
      return EvalObjectExpr(AstNode, env)
    case 'IfStatement':
      return EvalIfStatement(AstNode, env)
    case "whileLoop":
      return EvalWhileLoop(AstNode, env)
    case 'ObjAssignmentExpr':
      return evalObjAssignmentExpr(AstNode, env)
    case 'printFunction':
      #{ "type": 'printFunc', "value": evaluate(AstNode["printVal"], env) }
      printables.append(evaluate(AstNode['printVal'], env))
    case "array":
      return evalListExpr(AstNode, env)
    case 'ListIndexExpr':
      return evalListIndexExpr(AstNode, env)
    case "ListAssignmentExpr":
      return evalListAssignmentExpr(AstNode, env)
    case _:
      print('this AST node hasnt been devolped for interpetaion <Interpeter Error> ASTNode:', AstNode)
      quit()