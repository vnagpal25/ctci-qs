# Write a function that checks whether string is a permutation of a palindrome
# i.e. Tact Coa returns true because of taco cat
# what do the character counts of a palindrome even look like?
# taco cat {t:2, c:2, o: 1, a: 2}
# in odd length palindromes all counts will be even except for one
# in an even length palindrome all counts will be even


# you can optimize with a bit vector since alphabet is fixed
def check_perm_palindrome(s):
    counter = {}
    s = s.lower()
    for ch in s:
        if not ord("a") <= ord(ch) <= ord("z"):
            continue
        counter[ch] = counter.get(ch, 0) + 1
    # we want at most one character with an odd count appearing
    # in even strings that is going to be 0 and odd strings will be 1

    odd_char_found = False
    for count in counter.values():
        if count % 2:
            if odd_char_found:
                return False
            odd_char_found = True
    return True


def main():
    pos_tests = ["amdam", "acrecar", "tarootr", "onon", "rederd"]
    neg_tests = ["vansh", "nagpal"]

    for test in pos_tests:
        assert check_perm_palindrome(test)
    for test in neg_tests:
        assert not check_perm_palindrome(test)
    print("All tests passed")


if __name__ == "__main__":
    main()
