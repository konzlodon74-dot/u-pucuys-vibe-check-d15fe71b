import os

LINE = "My codebase is a Jenga tower held together by TODO comments and duct-taped dependencies, where every hotfix is me quietly sliding out one block while whispering 'don't fall' at production."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
