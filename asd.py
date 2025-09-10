import os



print("sere")


if not os.path.exists("asd/asd"):
    os.makedirs("asd/asd")

with open("asd/asd/demofile.txt", "a") as f:
  f.write("Now the file has more content!")