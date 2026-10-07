# 7. Implement a generator that yields vowels from a string.

def seventh(name):
    vowels = "AaEeIiOoUu"

    for ch in name:
        if ch in vowels:
            yield ch


for ch in seventh("priya"):
    print(ch, end=" ")
print()