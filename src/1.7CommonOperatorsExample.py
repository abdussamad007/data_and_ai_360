class CommonOperators():
    #1. Arithmetic Operators
    def common_operators(self):
        a,b = 10,3
        print(a+b)
        print(a-b)
        print(a*b)
        print(a/b)# Division (float) → 3.333...
        print(a%b)# Modulus (remainder) → 1
        print(a**b)# Exponentiation → 1000
        print(a//b)# Floor Division → 3

    #2. Comparison (Relational) Operators
    def comparison_operator(self):
        a,b = 5,10
        print(a==b) # Equal → False
        print(a!=b) # Not Equal → True
        print(a>b)  # Greater → False
        print(a<b)  # Less → True
        print(a>=b) # Greater or Equal → False
        print(a<=b) # Less or Equal → True

    #3. Logical Operators
    def logical_operator(self):
        p,q=True,False
        print(p and q) # AND → False
        print(p or q)  # OR → True
        print(not p)   # NOT → False
        print(not q)   # NOT → True
    #4. Assignment Operators
    def assignment_operator(self):
        x = 10  # Simple assignment
        x += 5  # x = x + 5 → 15
        x -= 3  # x = x - 3 → 12
        x *= 2  # x = x * 2 → 24
        x /= 4  # x = x / 4 → 6.0
        x %= 5  # x = x % 5 → 1.0
        x **= 3  # x = x ** 3 → 1.0

    #5. Bitwise Operators
    def bitwise_operator(self):
        a, b = 6, 3  # (6 = 110, 3 = 011 in binary)
        print(a & b)  # AND → 2 (010)
        print(a | b)  # OR → 7 (111)
        print(a ^ b)  # XOR → 5 (101)
        print(~a)  # NOT → -7 (inverts bits)
        print(a << 1)  # Left shift → 12 (1100)
        print(a >> 1)  # Right shift → 3 (011)

compOperator = CommonOperators()
compOperator.common_operators()
compOperator.comparison_operator()


