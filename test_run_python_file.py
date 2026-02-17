from functions.run_python_file import run_python_file

def run_tests():
    print("Running run_python_file tests...\n")

   
    result1 = run_python_file("calculator", "main.py")
    print(f"Test 1 (main.py no args): {result1}")
    print("-" * 40)

  
    result2 = run_python_file("calculator", "main.py", ["3 + 5"])
    print(f"Test 2 (main.py with args): {result2}")
    print("-" * 40)

   
    result3 = run_python_file("calculator", "tests.py")
    print(f"Test 3 (tests.py): {result3}")
    print("-" * 40)


    result4 = run_python_file("calculator", "../main.py")
    print(f"Test 4 (path traversal): {result4}")
    print("-" * 40)

  
    result5 = run_python_file("calculator", "nonexistent.py")
    print(f"Test 5 (nonexistent file): {result5}")
    print("-" * 40)


    result6 = run_python_file("calculator", "lorem.txt")
    print(f"Test 6 (not a python file): {result6}")
    print("-" * 40)

    print("\nTests completed.")

if __name__ == "__main__":
    run_tests()