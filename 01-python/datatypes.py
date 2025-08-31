# Numeric Types
integer_num = 42               # int
float_num = 3.14159            # float
complex_num = 2 + 3j           # complex

print("Integer:", integer_num, type(integer_num))
print("Float:", float_num, type(float_num))
print("Complex:", complex_num, type(complex_num))

# Sequence Types
string_val = "Hello, Python!"   # str
list_val = [1, 2, 3, 4, 5]     # list # mutable
tuple_val = ("apple", "banana", "cherry")  # tuple # immutable
range_val = range(5)           # range

print("String:", string_val, type(string_val))
print("List:", list_val, type(list_val))
print("Tuple:", tuple_val, type(tuple_val))
print("Range:", list(range_val), type(range_val))

# Mapping Type
dict_val = {"name": "Abhinav", "age": 23}  # dict
print("Dictionary:", dict_val, type(dict_val))

# Set Types
set_val = {1, 2, 3, 4, 5}      # set # mutable
frozenset_val = frozenset([1, 2, 3, 2, 1])  # frozenset # immutable

print("Set:", set_val, type(set_val))
print("FrozenSet:", frozenset_val, type(frozenset_val))

# Boolean Type
bool_val = True
print("Boolean:", bool_val, type(bool_val))

# Binary Types
bytes_val = b"hello"                  # bytes
bytearray_val = bytearray(5)          # bytearray
memoryview_val = memoryview(b"hello") # memoryview

print("Bytes:", bytes_val, type(bytes_val))
print("Bytearray:", bytearray_val, type(bytearray_val))
print("Memoryview:", memoryview_val, type(memoryview_val))

# None Type
none_val = None
print("NoneType:", none_val, type(none_val))
