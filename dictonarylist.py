# Aim: To verify that all dictionaries in a list
# have consistent key names using assert.

def check_dictionary_list(data):
    if data:
        first_keys = set(data[0].keys())

        assert all(set(item.keys()) == first_keys
                   for item in data), \
            "All dictionaries must have the same keys"

    return "All dictionaries have consistent keys"


print(check_dictionary_list([
    {"name": "John", "age": 20},
    {"name": "Alex", "age": 25}
]))

# Output:
# All dictionaries have consistent keys
