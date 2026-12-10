with open("sample_logs.txt", "w") as file :
  file.write("login at 9pam","duration of the login period is 3 hours","total data transfers is 15 gb")
try:
    with open("sample_logs.txt", "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("Sample log file was not found.")