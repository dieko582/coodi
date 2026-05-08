def myfunction1(n):
    # Base case: Literal interpretation of the provided image
    # Note: If n > 0, this function will return immediately.
    if n > 0:
        return
    
    # Recursive calls and non-recursive work
    for i in range(0, n + 1):
        print("Codingal")
    
    # Using floor division (//) for integer results in Python
    myfunction1(n // 2)
    myfunction1(n // 3)

def myfunction2(n):
    # Base case
    if n <= 1:
        return
    
    # Non-recursive work
    print("Codingal")
    
    # Recursive call
    myfunction2(n - 1)

# --- Example Usage ---
# To test function 2, uncomment the line below:
# myfunction2(5)
