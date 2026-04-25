# Question 3 - String Manipulation
# Topic: Name Formatting Utility
#
# Task 1:
# Write a function called formatName(firstName, lastName) that accepts two strings
# and returns a formatted string in this format: "lastName, firstName"
# Example: formatName("John", "Smith") → "Smith, John"

def formatName(firstName, lastName):
    return f"{lastName}, {firstName}"


# Task 2:
# Write a function called formatInitials(firstName, lastName) that returns the
# initials of the person as a string in uppercase.
# Example: formatInitials("john", "smith") → "J.S."
# Note: your function should handle inputs in any case (upper, lower, or mixed)
# and always produce properly capitalised output.

def formatInitials(firstName, lastName):
    return f"{firstName[0].upper()}.{lastName[0].upper()}."


# Task 3:
# Call both functions with the following inputs and print each result:
#   formatName("Alice", "Tan")  → Expected: "Tan, Alice"
#   formatName("bob", "lim")    → Expected: "Lim, Bob"
#   formatInitials("Alice","Tan") → Expected: "A.T."
#   formatInitials("bob","lim")   → Expected: "B.L."

# Add your code here
print(formatName("Alice", "Tan")) 
print(formatName("bob", "lim"))         
print(formatInitials("Alice", "Tan")) 
print(formatInitials("bob", "lim"))

# Corresponding output
#PS C:\Users\IT_en\Desktop\sctp_git_assignment\sctp-aie-technical-entry-test-main\sctp-aie-technical-entry-test-main\src\python>  & 'c:\python314\python.exe' 'c:\Users\IT_en\.vscode\extensions\ms-python.debugpy-2025.18.0\bundled\libs\debugpy\launcher' '55639' '--' 'c:\Users\IT_en\Desktop\sctp_git_assignment\sctp-aie-technical-entry-test-main\sctp-aie-technical-entry-test-main\src\python\q3_python.py' 
#Tan, Alice
#lim, bob    Note - lim is not Lim as there was no requirement to capitalize the first letter except for initial. so is bob.
#A.T.
#B.L.