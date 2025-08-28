class Address:
    def __init__(self, street, city, state, pincode):
        self.street = street
        self.city = city
        self.state = state
        self.pincode = pincode

    def __str__(self):
        return f"{self.street}, {self.city}, {self.state} - {self.pincode}"

    def __repr__(self):
        return f"Address('{self.street}', '{self.city}', '{self.state}', {self.pincode})"

class Person:
    # By default we don't implement __new__ , in python it's builtin
    def __new__(cls, *args, **kwargs):
        print(f"__new__ called: Creating instance of {cls.__name__}")
        instance = super().__new__(cls)  # create instance using parent
        return instance
    def __init__(self,name, age, profession, res_address, office_address, salary):
        print("__init__ called: Initializing instance")
        self.name = name
        self.age = age
        self.profession = profession
        self.res_address = res_address
        self.office_address = office_address
        self.salary = salary

    # ---- Getters & Setters ----
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self,value):
        if not value:
            raise ValueError("Name cannot be empty")
        self._name = value

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value

    @property
    def profession(self):
        return self._profession

    @profession.setter
    def profession(self, value):
        self._profession = value

    @property
    def res_address(self):
        return self._res_address

    @res_address.setter
    def res_address(self, value):
        if not isinstance(value, Address):
            raise TypeError("res_address must be an Address object")
        self._res_address = value

    @property
    def office_address(self):
        return self._office_address

    @office_address.setter
    def office_address(self, value):
        if not isinstance(value, Address):
            raise TypeError("office_address must be an Address object")
        self._office_address = value

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative")
        self._salary = value



    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Profession: {self.profession},res_address: {self.res_address},office_address: {self.office_address}, salary: {self.salary}"

    def __repr__(self):
        return (f"Person('{self._name}', {self._age}, '{self._profession}', "
                f"{repr(self._res_address)}, {repr(self._office_address)}, {self._salary})")

    def __eq__(self, other):
        if isinstance(other, Person):
            return self._name == other._name and self._age == other._age
        return False

    def __lt__(self, other):
        if isinstance(other, Person):
            return self._salary < other._salary
        return NotImplemented

    def __del__(self):
        print(f"Person object for {self._name} is being deleted...")

if __name__ == "__main__":
    res_addr = Address("12A Lake Road", "Kolkata", "West Bengal", 700029)
    off_addr = Address("IT Park, Whitefield", "Bangalore", "Karnataka", 560066)
    #p1 = Person(self,name, age, profession, res_address, office_address, salary)
    p1 = Person("Arjun", 30, "Software Engineer", res_addr, off_addr, 80000)
    print(p1)  # Uses __str__
    print(repr(p1))  # Uses __repr__

    res_addr2 = Address("MG Road", "Delhi", "Delhi", 110001)
    off_addr2 = Address("AIIMS Campus", "Delhi", "Delhi", 110029)

    # p1= Person("Arjun", 30, "Software Engineer", res_addr, off_addr, 80000)
    p2 = Person("Meera", 28, "Doctor", res_addr2, off_addr2, 95000)
    print(p2)  # Uses __str__
    print(repr(p2))  # Uses __repr__
