from functions.get_files_info import get_files_info


print('get_files_info("calculator", "."):\nResult for current directory:')
result = get_files_info("calculator", ".")
print(f"  {result.replace(chr(10), chr(10) + '  ')}")
print()

print('get_files_info("calculator", "pkg"):\nResult for \'pkg\' directory:')
result = get_files_info("calculator", "pkg")
print(f"  {result.replace(chr(10), chr(10) + '  ')}")
print()


print('get_files_info("calculator", "/bin"):\nResult for \'/bin\' directory:')
result = get_files_info("calculator", "/bin")
print(f"    {result}")
print()


print('get_files_info("calculator", "../"):\nResult for \'../\' directory:')
result = get_files_info("calculator", "../")
print(f"    {result}")