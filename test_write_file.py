from functions.write_file_content import write_file

def run_tests():
    print("Running write_file tests...\n")

    result1 = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(f"Test 1 (basic write): {result1}")

    result2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(f"Test 2 (nested directory): {result2}")

    result3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(f"Test 3 (security check): {result3}")

    print("\nTests completed.")

if __name__ == "__main__":
    run_tests()