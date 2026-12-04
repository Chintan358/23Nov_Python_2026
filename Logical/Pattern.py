# *****
# *****
# *****
# *****

# for j in range(5):
#     for i in range(5):
#         print("*",end="")
#     print()

# for i in range(5):
#     print(5*"*")

# *
# **
# ***
# ****
# *****

# lines = 5
# for i in range(5):
#     for j in range(i+1):
#         print("*",end="")
#     print()
        
        
# lines = 5
# for i in range(5):
#     print("*"*(i+1))

# *****
# ****
# ***
# **
# *

#     *
#    **
#   ***
#  ****
# *****


# lines = 9
# for i in range(lines):
#     for k in range(lines-(i+1)):
#             print(" ",end="")
#     for j in range(i+1):
#         print("*",end="")
#     print()

# lines = 9
# for i in range(lines):
#     print((lines-(i+1))*" ",(i+1)*"*")
    
#      *
#     * *
#    * * *
#   * * * *


# lines = 9
# for i in range(lines):
#     for k in range(lines-(i+1)):
#             print(" ",end="")
#     for j in range(i+1):
#         print("* ",end="")
#     print()


#      *
#     * *
#    * * *
#   * * * *
#    * * *
#     * *
#      *



#      *
#     * *
#    *   *
#   *     *
#    *   *
#     * *
#      *


# 1
# 12
# 123
# 1234
# 12345

# lines = 5
# for i in range(5):
#     for j in range(i+1):
#         print(j+1,end="")
#     print()




# 1
# 23
# 456
# 78910


# lines = 5
# k=1
# for i in range(5):
#     for j in range(i+1):
#         print(k,end=" ")
#         k+=1
#     print()



# 0
# 10
# 010
# 1010
# 01010

lines = 5
for i in range(5):
    for j in range(i+1):
        print((j+i)%2,end="")
    print()





