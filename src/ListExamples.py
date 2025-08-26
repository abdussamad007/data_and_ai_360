class ListExamples():
    def create_and_access_elements(self):
        fruits =["apple","banana","Pear"]
        print("List:",fruits)
        print("first element:",fruits[1])
        print("last element: ",fruits[-1])
    def add_elements(self):
        nums = [1,2,3]
        nums.append(4) #at at the end
        nums.insert(1,10) # add at the index 1
        nums.extend([6,7]) #add at the ends
        print("nums list:",nums)
    def remove_elements(self):
        nums = [1,2,3,4,5]
        nums.remove(4) #remove the number 4
        nums.pop() #remove the last element
        del nums[0] #remove by index.
        print("after  remove nums list:",nums)
    # Updating Elements
    def update_element(self):
        nums = [1,2,3,4,5]
        #nums[1]=20 #update 1st element
        nums[2:4]=[30,40]
        print("after update nums list nums[2:4]=[30,40]:",nums)
    # Searching Elements
    def search_elements(self):
        nums = [10,20,30,40,50,10]
        index = nums.index(30) #index of 30.
        print("#index of 30: ",index)
        print("count of 10", nums.count(10))
    def sorting_elements(self):
        nums=[30,10,9,100,45,56,19]
        nums.sort()#ascending sort
        print("nums.sort() ascending:",nums)
        nums.sort(reverse=True)
        print("nums.sort(reverse=True) discending:", nums)

    def slicing_elements(self):
        nums = [10,20,30,40,50,60]
        print("Slicing [2:5]",nums[2:5]) #index based starts from 0
        print("Every 2nd Element: ",nums[::2]) #starting from 1st element.

    def copying_list(self):
        nums=[10,20,30,40,50]
        copy1=nums.copy()
        copy2=nums[:100]
        print("\nOriginal:", nums, "| Copy1:", copy1, "| Copy2:", copy2)
    def combined_elements(self):
        a=[1,2]
        b=[3,4]
        combined = a+b
        repeated = a*3 #repeat three times.
        print("\nCombined:", combined)
        print("Repeated:", repeated)

listEample = ListExamples()
listEample.create_and_access_elements()
listEample.add_elements()
listEample.remove_elements()
listEample.update_element()
listEample.search_elements()
listEample.sorting_elements()
listEample.slicing_elements()
listEample.copying_list()
listEample.combined_elements()