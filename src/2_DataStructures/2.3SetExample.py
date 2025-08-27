class SetExample:

    # 1. Creating a Set
    def create_set(self):
        empty_set = set()
        print(empty_set)
        my_set = {1, 2, 3, 4, 5}
        print(my_set)
        fruits = {"apple", "banana", "apple", "mango", "mango"}
        print("Created Set:", fruits)

    # 2. Adding Elements
    def add_element(self):
        fruits = {"apple", "banana", "apple", "mango"}
        fruits.add("Pear")
        print(fruits)

    # 3. Removing Elements
    def remove_element(self):
        fruits = {"apple", "banana", "apple", "mango"}
        fruits.remove("apple")
        fruits.discard("orange")
        fruits.discard("banana")  # Safe remove (does nothing if not found)
        print("Updated Set after removing elements:",fruits)

    # 4. Pop an Element
    def pop_element(self):
        fruits = {"apple", "banana", "mango"}
        print("-------------------------")
        print(f"Fruits {fruits}")
        removed_fruit = fruits.pop()
        print("Removed fruit:", removed_fruit)
        print("Updated Set after popping an element:", fruits)
    # 5. Clearing a Set
    def clear_set(self):
        print("-----------clear_set--------------")
        fruits = {"apple", "banana", "mango"}
        print(f"Fruits {fruits}")
        fruits.clear()
        print("Set after clearing:", fruits)

    # 6. Union
    def union_set(self):
        print("-----------union_set--------------")
        fruits1 = {"apple", "banana", "mango"}
        fruits2 = {"Pear","orange","banana"}
        print(f"fruits1 - {fruits1}, fruits2 -  {fruits2}")
        print("Union of two sets:", fruits1.union(fruits2))

    # 7. Intersection
    def intersection_set(self):
        print("-----------intersection_set--------------")
        fruits1 = {"apple", "banana", "mango"}
        fruits2 = {"Pear", "orange", "banana"}
        print(f"fruits1 - {fruits1}, fruits2 -  {fruits2}")
        print("Intersection of two sets:", fruits1.intersection(fruits2))
    # 8. Difference
    def difference_set(self):
        print("-----------difference_set--------------")
        fruits1 = {"apple", "banana", "mango"}
        fruits2 = {"Pear", "orange", "banana"}
        print(f"fruits1 - {fruits1}, fruits2 -  {fruits2}")
        print("Diffence of two sets:", fruits1.difference(fruits2))

    # 9. Symmetric Difference
    def example_symmetric_difference_Set(self):
        print("-----------example_symmetric_difference_Set--------------")
        fruits1 = {"apple", "banana", "mango"}
        fruits2 = {"Pear", "orange", "banana"}
        print(f"fruits1 - {fruits1}, fruits2 -  {fruits2}")
        print("example_symmetric_difference ^  of two sets:", fruits1 ^ fruits2)

    # 10. Subset, Superset, Disjoint
    def subset_superset_disjoint(self):
        A = {1, 2}
        B = {1, 2, 3, 4}
        print("-----------subset_superset_disjoint--------------")
        print(f"A - {A}, B - {B}")
        print("Is A subset of B?", A.issubset(B))
        print("Is B superset of A?", B.issuperset(A))
        print("Is A disjoint with {5, 6}?", A.isdisjoint({5, 6}))

setObj = SetExample()
setObj.create_set()
setObj.add_element()
setObj.remove_element()
setObj.pop_element()
setObj.clear_set()
setObj.union_set()
setObj.intersection_set()
setObj.difference_set()
setObj.example_symmetric_difference_Set()
setObj.subset_superset_disjoint()