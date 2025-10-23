# Implement an algorithm that checks if a string has all unique characters (assume only lowercase letters)
# follow up: do it without using any extra data structures

# super naive solution would be O(nlogn) time by sorting the string and checking for duplicates that are adjacent

# sol 1 (hashtable) - O(n) time and O(26) = O(1) space
def sol1(s):
    chars = [0] * 26
    for char in s:
        ind = ord(char) - ord("a")
        if chars[ind]:
            return False
        chars[ind] += 1
    return True


# sol 2 (bit mask) - O(n) time and O(1) space; no extra data structures
def sol2(s):
    # the idea here is to conceptually compress the hash table used in sol1 to a bit array
    # with each bit representing 1 of 26 characters
    # to check duplicates we can use bitwise and -> O(1) time super fast because its bitwise (only a few CPU instructions)
    # a bit array can be represented as an integer
    checker = 0 # initially 0 we haven't seen anything yet
    for char in s:
        ind = ord(char) - ord("a")
        # 1 << ind is just a one-hot bit vector with a 1 corresponding to the bits index
        if checker & (1 << ind):
            return False
        # otherwise we just represent it in the state
        checker |= (1 << ind)
    return True

def main():
    tests = [("abcd", True), ("abca", False)]

    sol = sol2
    for test, res in tests:
        assert sol(test) == res
    print("All tests passed")


if __name__ == "__main__":
    main()
