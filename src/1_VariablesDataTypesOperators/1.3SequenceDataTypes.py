class SequenceDataTypes:
    def string_example(self):
        s = "Python"
        print("String is:", s)
        print("First Char: ", s[0])
        print("Last Char: ", s[-1])
        print("slice [1:4]:", s[1:4])
        print("Length:", len(s))

    def list_example(self):
        fruits=["apple","banana","cherry"]
        print("List :",fruits)
        print("2nd element:",fruits[1])
        print("last element: ", fruits[-1])
        fruits.append("mango")
        print("after appends: ", fruits)
        print("Length: ", len(fruits))


sequence_example = SequenceDataTypes()
sequence_example.string_example()
print("--------------------")
sequence_example.list_example()