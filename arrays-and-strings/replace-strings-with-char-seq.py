# Given a string and its length, replace all spaces with
# the string '%20'
# do this in place without creating a new string
# assume there is enough spaces at the end of the string to fit the new characters


def sol(s: str, n: int):
    # s is the string
    # n is the true length
    # the strategy here is to do 1 forward pass to count all of the spaces
    # then we mark the new ending index with a simple n + 2*num_spaces
    # for each space we need 2 extra indices
    # then we iterate backwards from this index and fill in the characters as needed
    # if we see a space we insert %20 else we insert the same character

    # this backwards iteration prevents us from overwriting characters that haven't been copied

    num_spaces = s[:n].count(" ")
    new_end = n - 1 + 2 * num_spaces
    s = list(s)
    for i in range(n - 1, -1, -1):
        if s[i] == " ":
            s[new_end] = "0"
            s[new_end - 1] = "2"
            s[new_end - 2] = "%"
            new_end -= 3
        else:
            s[new_end] = s[i]
            new_end -= 1
    return "".join(s)


def main():
    tests = [("Mr John Smith    ", 13, "Mr%20John%20Smith")]

    for s, n, res in tests:
        assert sol(s, n) == res
    print("All tests passed")


if __name__ == "__main__":
    main()
