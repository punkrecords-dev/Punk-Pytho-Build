import inspect
import dataclasses

# prints the source code of a class or function
print(inspect.getsource(dataclasses))

# find location of library file path
print(inspect.getfile(dataclasses))

