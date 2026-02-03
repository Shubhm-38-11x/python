# f1 = open("file1.txt", "r")
# print(f1.read())

# with open("file2.txt", "w") as f1:
#   f1.write("python")

# with open("file2.txt") as f1:
#   print(f1.read())

# f = open("file3.txt", "x")
# import os
# os.remove("file3.txt")
try:
  f = open("file2.txt")
  try:
    f.write("vaishnav shubham")
  except:
    print("cant write to file")
  finally:
    f.close()
except:
  print("cant open file")  

 