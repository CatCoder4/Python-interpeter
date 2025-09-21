from parser import Parser
from env import enviorment
from interpeter import evaluate
from values import makeBool, makeNull


#----------------------------------------------------
#----------------------------------------------------
# TODO: Nothing 
#----------------------------------------------------
#----------------------------------------------------


def repl():
  env = enviorment()
  env.declareVar('True', makeBool(True), True)
  env.declareVar('False', makeBool(False), True)
  env.declareVar('null', makeNull(), True)
  print('repl 0.1')
  print("type 'quit' to exit")


  newParser = Parser()
  while True:
    inp = input('>>> ')

    if not inp or inp == 'quit': 
     exit()

    if inp == 'read':
      with open('text.txt', 'r') as F:
        out = newParser.produceAST(F.read())
        #print(out)
        EvalutedOutput = evaluate(out, env)
        print(EvalutedOutput)
        exit()
    
    output = newParser.produceAST(inp)
    #print(output)

    interpertedOutput = evaluate(output, env)
    print(interpertedOutput)


repl()

