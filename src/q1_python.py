# Question 1 - Functions and Conditionals
# Topic: Temperature Converter
#
# Task 1:
# Write a function called convertTemp that accepts two arguments:
#   - value: a numeric temperature value
#   - unit: a string, either "C" for Celsius or "F" for Fahrenheit
#
# The function should:
#   - Convert Celsius to Fahrenheit if unit is "C"  →  Formula: (value × 9/5) + 32
#   - Convert Fahrenheit to Celsius if unit is "F"  →  Formula: (value − 32) × 5/9
#   - Return -1 if unit is neither "C" nor "F"
#   - Round the result to 2 decimal places before returning



def convertTemp(value, unit):
    if unit == "C":
        return round((value * 9/5) + 32, 2)
    elif unit == "F":
        return round((value - 32) * 5/9, 2)
    else:
        return -1

# Task 2:
# Call the function with the following inputs and print each result:
#   convertTemp(100, "C")     → Expected: 212.0
#   convertTemp(32, "F")      → Expected: 0.0
#   convertTemp(37, "C")      → Expected: 98.6
#   convertTemp("invalid","X")→ Expected: -1

# Add your code here
print(convertTemp(100, "C"))
print(convertTemp(32, "F"))
print(convertTemp(37, "C"))
print(convertTemp("invalid", "X"))

#PS C:\Users\IT_en\Desktop\sctp_git_assignment\sctp-aie-technical-entry-test-main\sctp-aie-technical-entry-test-main\src\python>  & 'c:\python314\python.exe' 'c:\Users\IT_en\.vscode\extensions\ms-python.debugpy-2025.18.0\bundled\libs\debugpy\launcher' '62047' '--' 'c:\Users\IT_en\Desktop\sctp_git_assignment\sctp-aie-technical-entry-test-main\sctp-aie-technical-entry-test-main\src\python\q1_python.py' 
#212.0
#0.0
#98.6
#-1