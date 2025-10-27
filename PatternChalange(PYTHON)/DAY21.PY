def print_reverse_alphabet_pyramid_alternative(n):
    """
    Prints a reverse alphabet pyramid pattern using a different approach.

    For example, if n = 3, the output will be:
    D
    C D
    B C D
    A B C D
    """
    for i in range(n, -1, -1):
        for j in range(i, n + 1):
            print(chr(65 + j), end=" ")
        print()

# Example usage
n = int(input("n="))
print_reverse_alphabet_pyramid_alternative(n)
