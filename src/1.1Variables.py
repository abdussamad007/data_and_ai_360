class Variables:
    #example of global variable. It is defined at clas level
    name ="Bob Biswaas"
    this_is_global = 100

    #Example of local variables
    def this_local_var(self):
        i_am_local = 100
        print(i_am_local)
        another_local = "your name"
        print(another_local)
    # Nonlocal Variable
    def outer(self):
        a="outer variables"
        def inner():
            nonlocal a
            a="moding here inner variables"
        inner()
        print(a)
    outer()



var = Variables()
var.this_local_var()
print(var.name)
print(var.this_is_global)
var.outer()