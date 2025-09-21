from lexer import tokenize


#----------------------------------------------------
#----------------------------------------------------
# TODO: ADD STRINGS "string"
#----------------------------------------------------
#----------------------------------------------------

def repl():
  print('repl 0.1')
  print("write 'quit' to exit")


  while True:
    inp = input('>>> ')

    if not inp or inp == 'quit': 
     exit()

    
    output = tokenize(inp)
    print(output)


repl()
