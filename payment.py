# Global variable
message = "Hello from global scope!"


def greet():
  # Local variable
  local_note = "Hello from inside the function!"
  print(local_note)  # Can access its own local variable
  print(message+" Added extra message")  # Can access the global variable
  


greet()

print(message)  # Works: 'message' is global
#print(local_note)


def check_fun():
  #global variable
  print(message)

check_fun()
