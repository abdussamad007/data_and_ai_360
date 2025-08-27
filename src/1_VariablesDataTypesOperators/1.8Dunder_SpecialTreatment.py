from pyexpat.errors import messages


class DunderExample:
    ## Object lifecycle  __new__, __init__, __del__

    ## new to create object and return object. Simple form
    def __new__(cls, *args, **kwargs):
        print("Inside __new__ method: Creating instance")
        print("*args:",args)
        print("kwargs:",kwargs)
        return super().__new__(cls)

    def __init__(self,  value, k=0,l=1):
        print("Inside __init__ method: Initializing instance")
        self.value = value
        self.k = k
        self.l=l

    def __del__(self):
        print("Inside __del__ method: Deleting instance")

obj = DunderExample(10,20,20)
print("obj.values: ",obj.value, obj.k, obj.l)
del obj

class Logger:
    def __new__(cls, *args, **kwargs):
        print(f"Creating instance of {cls.__name__} with args={args}, kwargs={kwargs}")
        return super().__new__(cls)

    def __init__(self,name,level="INFO",message=None):
        self.name=name
        self.level=level
        self.message = message

obj1 = Logger("System","DEBUG",message="my message")
print("------------------------------------------")
print(obj1.name,obj1.level,obj1.message)