


class enviorment:
  variables = ''
  constants = ''
  parent = ''

  def __init__(self, parentENV = None):
    self.parent = parentENV
    self.variables = {}
    self.constants = set()

  def declareVar(self, varname, value, constant):
    if varname in self.variables:
      print('Varname already asigined')
      quit(0)

    self.variables[varname] = value
    if constant:
      self.constants.add(varname)
    return value
  
  
  def resolve(self, varname):
    if varname in self.variables: 
      return self
    if self.parent == None: 
      print('cannot resolve ' + varname + ' as it does not exist')
      quit()

    return self.parent.resolve()
  
  def lookUpVar(self, varname):
    env = self.resolve(varname)
    return env.variables.get(varname)
  

  def assignVar(self, varname, newValue):
    env = self.resolve(varname)
    if varname in self.constants:
      print('cannot ReAssign ' + varname + ' as its a constant')
      quit()
    env.variables[varname] = newValue

    return newValue
  
  def assignObj(self, varname, newValue, property):
    env = self.resolve(varname)
    if varname in self.constants:
      print('cannot ReAssign ' + varname + ' as its a constant')
      quit()
    env.variables[varname]['properties'][property] = newValue
    return newValue
  
  def assignList(self, varname, newValue, index):
    env = self.resolve(varname)
    if varname in self.constants:
      print('cannot ReAssign ' + varname + ' as its a constant')
      quit()
    env.variables[varname]['value'][index] = newValue
    return newValue
    