
import numpy as np

class DataAnalytics:

    def __init__(self):
        self.arr = None

    def create_array(self):
        print('''\n Select the type of array to create:
                    1.1D Array
                    2.2D Array
                    3.3D Array''')

        ch=int(input("Enter your choice:"))

        if ch == 1:
            n = int(input("Enter elements: "))
            values =list(map(int,input("enter element separated by space:")) .split())
            self.arr = np.array(values)

        elif ch == 2:
            rows = int(input("Enter rows: "))
            cols = int(input("Enter columns: "))
            a = list(map(int, input("Enter elements: ").split()))
            self.arr = np.array(a).reshape(rows, cols)

        elif ch == 3:
            x = int(input("Enter blocks: "))
            rows = int(input("Enter rows: "))
            cols = int(input("Enter columns: "))
            a = list(map(int, input("Enter elements: ").split()))
            self.arr = np.array(a).reshape(x, rows, cols)

        print("Array created successfully:")
        print(self.arr)
        
    def array_operations(self):
        while True:
            print('''\nChoose an opertation:
            1. Indexing
            2. Slicing
            3. Go Back''')  

            choice = int(input("Enter your choice: "))

            if choice == 1:
                index = tuple(map(int, input("Enter index positions separated by space: ").split()))
                print("Selected Element:", self.array[index])

            elif choice == 2:
                if self.array.ndim == 1:
                    start = int(input("Enter start: "))
                    end = int(input("Enter end: "))
                    print("Sliced Array:")
                    print(self.array[start:end])    

                elif self.array.ndim == 2:
                    row = input("Enter the row range (start:end): ")
                    col = input("Enter the column range (start:end): ")

                    r1, r2 = map(int, row.split(":"))
                    c1, c2 = map(int, col.split(":"))

                    print("Sliced Array:")
                    print(self.array[r1:r2, c1:c2])

                else:
                    start = int(input("Enter starting layer: "))
                    end = int(input("Enter ending layer: "))
                    print("Sliced Array:")
                    print(self.array[start:end])

            elif choice == 3:
                break

            else:
                print("Invalid choice!")

    def math_operations(self):
        print('''\nchoose a mathemtical qperation:
                   1.Addition
                   2.Substraction
                   3.Multiplication
                   4.Division''')

        ch = int(input("Enter choice: "))
        b = list(map(int, input("Enter second array: ").split()))
        b = np.array(b).reshape(self.arr.shape)

        if ch == 1:
            print(self.arr + b)
        elif ch == 2:
            print(self.arr - b)
        elif ch == 3:
            print(self.arr * b)
        elif ch == 4:
            print(self.arr / b)

    def combine_split(self):
        print('''\nchoose an option:
                1.Combine Array
                2.Split Array''')

        ch = int(input("Enter choice: "))

        if ch == 1:
            b = list(map(int, input("Enter second array: ").split()))
            b = np.array(b).reshape(self.arr.shape)
            print(np.concatenate((self.arr, b), axis=0))

        elif ch == 2:
            n = int(input("Enter number of parts: "))
            print(np.array_split(self.arr, n))

    def search_sort_filter(self):
        print('''\nChoose an option:
                   1.Search a value
                   2.Sort the array
                   3.Filter values''')

        ch = int(input("Enter choice: "))

        if ch == 1:
            values = int(input("Enter value: "))
            print(np.where(self.arr == values))

        elif ch == 2:
            print(np.sort(self.arr, axis=-1))

        elif ch == 3:
            values = int(input("Enter value: "))
            print(self.arr[self.arr > values])

    def statistics(self):
        print('''\nChoose an option"
              1. Sum
              2. Mean
              3. Median
              4. Standard Deviation
              5. Variance ''')

        ch = int(input("Enter choice: "))

        if ch == 1:
            print(np.sum(self.arr))
        elif ch == 2:
            print(np.mean(self.arr))
        elif ch == 3:
            print(np.median(self.arr))
        elif ch == 4:
            print(np.std(self.arr))
        elif ch == 5:
            print(np.var(self.arr))

@classmethod
def project_name(cls):
    return "NumPy Analyzer"

@staticmethod
def about_project():
    return"Array operation using NumPy."

obj = DataAnalytics()

while True:
    print("\nWelcome to NumPy Analyzer")
    print("1. Create Array")
    print("2. Mathematical Operations")
    print("3. Combine or Split")
    print("4. Search, Sort or Filter")
    print("5. Aggregates and Statistics")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        obj.create_array()

    elif choice == 2:
        if obj.arr is not None:
            obj.math_operations()
        else:
            print("Create an array first!")

    elif choice == 3:
        if obj.arr is not None:
            obj.combine_split()
        else:
            print("Create an array first!")

    elif choice == 4:
        if obj.arr is not None:
            obj.search_sort_filter()
        else:
            print("Create an array first!")

    elif choice == 5:
        if obj.arr is not None:
            obj.statistics()
        else:
            print("Create an array first!")

    elif choice == 6:
        print("Thank you for using NumPy Analyzer!")
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
