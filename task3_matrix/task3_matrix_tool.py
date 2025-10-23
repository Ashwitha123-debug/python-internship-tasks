# Task 3: Matrix Operations Tool
import numpy as np

def input_matrix(name):
    print(f"\nEnter the details for {name}:")
    rows = int(input("Number of rows: "))
    cols = int(input("Number of columns: "))
    print(f"Enter the matrix elements row by row, separated by space:")
    matrix = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        while len(row) != cols:
            print("Incorrect number of elements. Try again.")
            row = list(map(float, input(f"Row {i+1}: ").split()))
        matrix.append(row)
    return np.array(matrix)

def print_matrix(matrix):
    print("\nResult:")
    for row in matrix:
        print("  ".join(map(str, row)))

def main():
    print("=== Matrix Operations Tool ===")
    
    while True:
        print("\nSelect an operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Transpose")
        print("5. Determinant")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            A = input_matrix("Matrix A")
            B = input_matrix("Matrix B")
            if A.shape != B.shape:
                print("Error: Matrices must have the same shape for addition!")
            else:
                result = A + B
                print_matrix(result)
        
        elif choice == '2':
            A = input_matrix("Matrix A")
            B = input_matrix("Matrix B")
            if A.shape != B.shape:
                print("Error: Matrices must have the same shape for subtraction!")
            else:
                result = A - B
                print_matrix(result)
        
        elif choice == '3':
            A = input_matrix("Matrix A")
            B = input_matrix("Matrix B")
            if A.shape[1] != B.shape[0]:
                print("Error: Number of columns in A must equal number of rows in B!")
            else:
                result = np.dot(A, B)
                print_matrix(result)
        
        elif choice == '4':
            A = input_matrix("Matrix")
            result = A.T
            print_matrix(result)
        
        elif choice == '5':
            A = input_matrix("Matrix")
            if A.shape[0] != A.shape[1]:
                print("Error: Determinant can only be calculated for square matrices!")
            else:
                det = np.linalg.det(A)
                print(f"\nDeterminant: {det}")
        
        elif choice == '6':
            print("Exiting Matrix Operations Tool. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()
