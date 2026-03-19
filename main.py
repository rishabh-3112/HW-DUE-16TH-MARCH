# Mirrored right-angled triangle

rows = 5

for i in range(1, rows + 1):
    # Print spaces
    print(" " * (rows - i), end="")
    
    # Print stars
    print("*" * i)