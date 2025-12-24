length = float(input("Enter the length of the zander(in cm): "))

legal_limit = 42

if length < legal_limit:
    short_by = legal_limit - length
    print("The zander is too small, released back into the lake.")
    print(f"It is {short_by:.1f}cm below the size limit.")
else:
    print(f"The zander is more than {legal_limit}cm. You may keep it.")