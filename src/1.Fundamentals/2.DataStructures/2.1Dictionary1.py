class Dictionary1:
    def create_dict(self):
        empty_dict = {}
        sample_dict = {"name":"Bob", "city":"Pune","age":45}
        print(sample_dict)

    ## Using dict() Constructor

    def use_dict_to_create_dictionary(self):
        # using keyword arguments
        d3=dict(name="bob",age=50)
        # using list of tuples
        d4=dict([("name","bob"),("age",50)])
        print(d3)
        print(d4)
    ## Using Dictionary Comprehension
    def create_by_Comprehension(self):
        d5={x:x*x for x in range(1,6)}
        print(d5)
    # Using zip() Function
    def use_zip_function(self):
        keys=["name","age","profession"]
        value=["bob",50,"writer"]
        d6=dict(zip(keys,value))
        print(d6)
    # Using fromkeys()
    def create_by_from_key(self ):
        d7=dict.fromkeys(["name","age","profession"],)
        print(d7)

    # Using dict() with a Generator Expression
    def create_by_eenerator_expression(self):
        d8=dict((x,x*x) for x in range(1,6))
        print(d8)

dictionary1 = Dictionary1()
dictionary1.create_dict()
dictionary1.use_dict_to_create_dictionary()
dictionary1.create_by_Comprehension()
dictionary1.use_zip_function()
dictionary1.create_by_from_key()
dictionary1.create_by_eenerator_expression()