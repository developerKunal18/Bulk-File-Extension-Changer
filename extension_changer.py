import os

folder = input("Enter folder path: ")
old_ext = input("Enter old extension (without dot): ")
new_ext = input("Enter new extension (without dot): ")

if not os.path.isdir(folder):
    print("Invalid folder path")
else:
    changed = 0

    for file in os.listdir(folder):
        path = os.path.join(folder, file)

        if os.path.isfile(path):
            name, ext = os.path.splitext(file)

            if ext == "." + old_ext:
                new_name = name + "." + new_ext
                new_path = os.path.join(folder, new_name)

                os.rename(path, new_path)
                changed += 1

    print(f"{changed} file(s) renamed successfully.")
