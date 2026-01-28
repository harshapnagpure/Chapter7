n = 3 
for i in range(3):
    print(" "*(n-i-1), end="")#i=3-0-1=2 , i=3-1-1=1, i=3-2-1=0  ....formula for printing space
    print("*"*(2*i+1), end="")#i=2*0+1=1 , i=2*1+1=3, i=2*2+1=5....formula for printing star
    print(" "*(n-i-1))        #i=3-0-1=2 , i=3-1-1=1, i=3-2-1=0  ....formula for printing space


# n = 3

# for i  in range(n):
#     print(" " * (n - i - 1), end="")
#     print("*"*(2*i+1))
# for j  in range(n-1):
#     print(" "*(j+1), end="")
#     print("*"*(2*(n-j-1)-1))
    
# n = 8
# for i  in range(8):
#     print(" " * (n - i - 1), end="")
#     print("*"*(2*i+1))
# for j in range(8):
#     print(" "*(j+1), end="")
#     print("*"*(2*(n-j-1)-1))



# def print_A():
#     print("    *    ")
#     print("   * *   ")
#     print("  *   *  ")  
#     print(" *     * ")
#     print("  *   *  ")
#     print("   * *   ") 
#     print("  *   *  ")  
#      print(" *     * ")
#     print("  *   *  ")
#     print("   * *   ") 
#     print("    *    ")

# print_A()





         
                 