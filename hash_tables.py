
# Lab: Hash Tables
# Ransom Note Problem

def can_construct(ransomNote, magazine):
    # Create a hash table to count magazine characters
    char_count = {}

    # Count each character in the magazine
    for char in magazine:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1

    # Check whether the ransom note can be constructed
    for char in ransomNote:
        if char not in char_count or char_count[char] == 0:
            return False

        char_count[char] -= 1

    return True


# Test the function
print("=== Hash Tables: Ransom Note ===")

print(can_construct("a", "b"))
print(can_construct("aa", "ab"))
print(can_construct("aa", "aab"))
print(can_construct("hello", "olleh"))
print(can_construct("apple", "apples"))


# Display expected results
print("\nExpected Results:")
print("False")
print("False")
print("True")
print("True")
print("True")

