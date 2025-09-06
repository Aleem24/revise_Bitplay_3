def swap1(a,b):

    a = a ^ b
    b = b ^ a
    a = a ^ b
    print(f"After swapping a = {a} and b = {b}" )

swap1(1,2)