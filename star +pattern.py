# n=5
# for i in range(n-1):
#      for j in range(i,n):
#          print(" ",end=" ")
#      for j in range(i+1):
#              print("*",end=" ")
#      for j in range(i):
#                  print("*",end=" ")      #for diamond pattern      
#      print()    
# for i in range(n):
#      for j in range(i+1):
#          print(" ",end=" ")
#      for j in range(i,n):
#              print("*",end=" ")
#      for j in range(i,n-1):
#                  print("*",end=" ")            
#      print()    


# for i in range(n):
#     for j in range(i,n):
#         print(" ",end=" ")
#     for j in range(i):
#             print("*",end=" ")
#     for j in range(i+1):
#                 print("*",end=" ")            
#     print()
# def pattern(n):
#     for i in range(n):
#         for j in range(i+1):
#             print(" ", end="")
#         for j in range(i, n):
#             print("*", end="")
#         print()                     in stucture

# # Function call
# print(pattern(5))
 # sand glass
# n=5
# for i in range(n-1):
#     for j in range(i):
#         print(" ",end="")
#     for j in range(i,n):
#         print("*",end=" ")    
#     for j in range(i,n-1):
#         print("*",end=" ")
#     print()     
# for i in range(n):
#     for j in range(i,n):
#         print(" ",end="")
#     for j in range(i):
#         print("*",end=" ")              
#     for j in range(i+1):
#         print("*",end=" ")
#     print()    
# n=5
# for i in range(n-1):
#     for j in range(i+1):
#         print("*",end="")
#     for j in range(2*(n-i-1)):
#         print(" ",end="")     
#     for j in range(i+1):
#         print("*",end="")
#     print()
# for i in range(n):
#     for j in range(i,n-1):
#         print("*",end="")
#     for j in range(2*(i+1)):
#          print(" ",end="")       
#     for j in range(i,n-1):
#         print("*",end="")
#     print()
n = 5

# Upper half
for i in range(n):
    for j in range(i+1):
        print("*", end=" ")
    for j in range(i, n-1):
        print("    ", end="")
    for j in range(i+1):
        print("*", end=" ")
    print()

# Lower half
for i in range(n-2, -1, -1):
    for j in range(i+1):
        print("*", end=" ")
    for j in range(i, n-1):
        print("    ", end="")
    for j in range(i+1):
        print("*", end=" ")
    print()