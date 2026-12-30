def main():
    try:
        with open("students.txt", "w") as file:
            file.write("Ali\n")
            file.write("Sara\n")
            file.write("Reza\n")
            file.write("Maryam\n")

        with open("students.txt", "r") as file:
            names = file.readlines()

        print("Number of students:", len(names))
        print("Student names:")
        for name in names:
            print(name.strip())

    except OSError as error:
        print("File error:", error)


if __name__ == "__main__":
    main()
