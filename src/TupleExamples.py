class TupleExample:
    # 1. Creating and Accessing Elements
    def create_and_asign_element(self):
        fruits =("apple","banana","orange","graps","mango","pear","pinapple")
        print("Tuple:",fruits)
        print("First element:",fruits[0])
        print("last element fruits[-1]:", fruits[-1])
        print("second element fruits[1] :", fruits[1])

    def slicing_example(self):
        nums=(1,2,3,4,5,6,7,8,9,10)
        print("\nSlice [2:5]:", nums[2:5])
        print("Every 2nd element starts with the 1st element:", nums[::2])

tupleExample = TupleExample()
tupleExample.create_and_asign_element()
tupleExample.slicing_example()