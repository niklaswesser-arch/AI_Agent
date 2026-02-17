from functions.get_file_content import get_file_content
from config import MAX_FILE_READ_CHARS

print("=" * 60)
print("Test 1: lorem.txt (should be truncated)")
print("=" * 60)
result = get_file_content("calculator", "lorem.txt")
print(f"Content length: {len(result)} characters")
if len(result) >= MAX_FILE_READ_CHARS:
    print(f"Last 200 characters:\n{result[-200:]}")
else:
    print("ERROR: File was not truncated!")
print()

print("=" * 60)
print("Test 2: main.py")
print("=" * 60)
result = get_file_content("calculator", "main.py")
print(result)
print()

print("=" * 60)
print("Test 3: pkg/calculator.py")
print("=" * 60)
result = get_file_content("calculator", "pkg/calculator.py")
print(result)
print()

print("=" * 60)
print("Test 4: /bin/cat (should error - outside working directory)")
print("=" * 60)
result = get_file_content("calculator", "/bin/cat")
print(result)
print()

print("=" * 60)
print("Test 5: pkg/does_not_exist.py (should error - file not found)")
print("=" * 60)
result = get_file_content("calculator", "pkg/does_not_exist.py")
print(result)
print()