# TASK1.1: READ SALES DATA WITH ENCODING HANDLING 

# Use 'with' statement
# Handle different encodings (try 'utf-8', 'latin-1', 'cp1252')
with open('sales_data.txt','r', encoding="utf-8") as file:
    for line in file:
        print(line.strip())



#Handle different encodings (try 'utf-8', 'latin-1', 'cp1252')
with open('sales_data.txt','r', encoding="latin-1") as file:
    for line in file:
        print(line.strip())



# Handle different encodings (try 'utf-8', 'latin-1', 'cp1252')
with open('sales_data.txt','r', encoding="cp1252") as file:
    for line in file:
        print(line.strip())


# Handle FileNotFoundError with appropriate error message
try:
    with open('sales_data.txt') as f:
        content = f.read()
except FileNotFoundError as e:
    print(f"Caught error: {e}")


# Skip the header row
with open('sales_data.txt') as file:
    next(file)
    for line in file:
        print(line.strip())



# Remove empty lines
file_path= 'sales_data.txt'
output_path= 'Removed_Blank_lines.txt'

with open(file_path, 'r') as file:
    lines = file.readlines()

non_blank_lines = [line for line in lines if line.strip() ]

with open(output_path, 'w') as output_file:
    output_file.writelines(non_blank_lines)

print (f"Blank Lines removed and clean data is saved in (output_path)")




# TASK1.2: PRASE AND CLEAN DATA



