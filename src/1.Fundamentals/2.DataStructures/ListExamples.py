class ListExample:
# 1. Creating and Initializing Lists
# 2. Indexing and Slicing
# 3. Adding Elements
# 4. Removing Elements
# 5. List Iteration
# 6. List Comprehensions
# 7. Sorting and Reversing
# 8. Useful Built-in Functions
# 9. Copying and Aliasing
# 10. Nested Lists (2D Lists)

    def create_list(self):
        my_list = [1, 2, 3, 4, 5]
        print(my_list)
        empty_list = []
        print(empty_list)
        mixed_list = [1, "hello", 3.14, True]
        print(mixed_list)
        nested_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        print(nested_list)

    def indexing_slicing(self):
        my_list = [1, 2, 3, 4, 5]
        print("my_list: ",my_list)
        print("my_list[0] - First element: ",my_list[0])
        print("my_list[2] - Third element: ", my_list[2])
        print("my_list[-1] - Last element: ", my_list[-1])
        print("my_list[1:4] - Slicing from index 1 to 4: ",my_list[1:4])
        print("my_list[:3] - First 3 elements",my_list[:3])
        print("my_list[2:] - Elements from index 2 to the end",my_list[2:])
        print("my_list[::2] - Every second element: ",my_list[::2])
        print("my_list[::-1] - Reverse the list: ",my_list[::-1] )
        print("my_list[1:4:2] - Every second element from index 1 to 4: ",my_list[1:4:2])

listObj = ListExample()
listObj.create_list()
listObj.indexing_slicing()
