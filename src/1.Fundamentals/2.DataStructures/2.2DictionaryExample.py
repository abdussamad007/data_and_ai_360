class  DictionaryExample:
    def __init__(self):
        self.person ={"name":"Bob", "city":"Pune","age":45}

    def create_dictionary(self):
        empty_dict = {}
        sample_dict = {"name":"Bob", "city":"Pune","age":45}
        return  empty_dict, sample_dict

    def access_elements(self):
        return self.person["name"], self.person["city"], self.person["age"]

    def add_update_values(self):
        self.person["age"] = 50
        self.person["profession"]="Writer"
        return self.person

    def remove_items(self):
        removed_city = self.person.pop("city", None)
        if "age" in self.person:
            del self.person["age"]
        last_item = self.person.popitem()
        return  removed_city,last_item, self.person
    def loop_dictionary(self):
        keys = [key for key in self.person]
        key_values =[(key,val) for key,val in self.person.items()]
        values = [val for val in self.person.values()]
        return keys,key_values,values

    def dict_methods(self):
        key_exist = "name" in self.person
        all_keys = list(self.person.keys())
        all_values = list(self.person.values())
        all_items = list(self.person.items())
        copy_dict =self.person.copy()
        return key_exist,all_keys,all_values,all_items,copy_dict

    def nested_dict(self):
        students = {
            "student1": {"name":"Alice","roll_no":1},
            "student2": {"name":"Bob","roll_no":2},
            "student3": {"name":"Charlie","roll_no":3}
        }
        return students,students["student1"]["name"]

    def dict_comprehension(self):
        squares = {x:x*x for x in range(1,6)}
        return  squares

    def merge_dict(self):
        dict1 = {"a":1,"b":2}
        dict2 = {"c":3,"d":4}
        merged_dict = {**dict1,**dict2}
        return merged_dict

dictionaryExample = DictionaryExample()
print("Dictionary Created",dictionaryExample.create_dictionary())
print("access_elements: ", dictionaryExample.access_elements())
print("add_update_values: ",dictionaryExample.add_update_values)
print("remove_items: ",dictionaryExample.remove_items())
print("loop_dictionary: ",dictionaryExample.loop_dictionary())
print("dict_methods: ",dictionaryExample.dict_methods())
print("nested_dict: ",dictionaryExample.nested_dict())
print("dict_comprehension: ",dictionaryExample.dict_comprehension())
print("merge_dict: ",dictionaryExample.merge_dict())