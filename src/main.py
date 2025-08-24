from utility.Utility import  Utility
from utility.DictioNaryExample import DictionaryExample

def main():
    util = Utility()
    message = util.greet_user("Aarshiya")
    print(message)
    print("--------------Dictionary Example -----------------")
    dict = DictionaryExample()
    print("1. Create Dictionary:", dict.create_dictionary())
    print("2. Access Elements:", dict.access_elements())
    print("3. Add/Update:", dict.add_update_values())
    print("4. Remove Items:", dict.remove_items())
    print("5. Loop Dictionary:", dict.loop_dictionary())
    print("6. Dictionary Methods:", dict.dict_methods())
    print("7. Nested Dictionary:", dict.nested_dict())
    print("8. Dictionary Comprehension:", dict.dict_comprehension())
    print("9. Merge Dictionaries:", dict.merge_dict())

if __name__=="__main__":
    main()