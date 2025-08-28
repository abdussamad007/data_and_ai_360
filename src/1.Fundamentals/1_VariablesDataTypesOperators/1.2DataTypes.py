class DataTypes:
    def int_data_types(self):
        a = 10
        b=100
        c=200
        print(a,b,c)
        print(type(a))

    def float_data_type(self):
        x=10.1
        y=23.5
        z=23.8
        print(x,y,z)
        print(type(x))

    def string_data_type(self):
        x="Bob"
        y="Alice"
        z="Chirle"
        print(x,y,z)
        print(type(x))

    def complex_data_type(self):
        m=1+4j
        n=2-5j
        print(type(m))
        print(m.real)
        print(m.imag)






dataType = DataTypes()
dataType.int_data_types()
dataType.float_data_type()
dataType.string_data_type()
dataType.complex_data_type()