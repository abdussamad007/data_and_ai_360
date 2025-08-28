class RangeExample:
    def range_basics(self):
        print("Basic Range example")
        for i in range(5):
            print(i, end=" ")
        print("\n")
    def range_start_stop(self):
        print("Range Start Stop")
        for i in range(3,9):
            print(i, end=" ")
        print("\n")

    def range_start_stop_step(self):
        print("Range Start Stop Step")
        for i in range(1,10,2):
            print(i, end=" ")
        print("\n")
    def range_negative_step(self):
        print("Range Negative Step")
        for i in range(10,1,-2):
            print(i, end=" ")
    def range_as_list(self):
        print("\nRange as List")
        print(list(range(5)))
        print(list(range(3,9)))
        print(list(range(1,10,2)))
        print(list(range(10,1,-2)))
    def range_list_comprehention(self):
        print("\nRange List Comprehension (square):")
        square =[x*x for x in range(6)]
        print(square)



rangeExample = RangeExample()
rangeExample.range_basics()
rangeExample.range_start_stop()
rangeExample.range_start_stop_step()
rangeExample.range_negative_step()
rangeExample.range_as_list()
rangeExample.range_list_comprehention()