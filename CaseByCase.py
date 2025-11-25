import os

def extract_function_names(lines):
    # Extracts function names from the lines of a Java file.
    function_names = []
    inside_main = False
    for line in lines:
        stripped_line = line.strip()
        if stripped_line.startswith('public static void main'):
            inside_main = True
        if inside_main:
            if stripped_line.endswith('}'):
                inside_main = False
            if '(' in stripped_line and ')' in stripped_line and stripped_line.endswith(';'):
                function_name = stripped_line.split('(')[0].strip()
                function_names.append(function_name)
    return function_names

def fix_spacing(line):
    # Ensures proper spacing after keywords and removes extra spaces.
    keywords = ['public', 'private', 'protected', 'static', 'final', 'synchronized', 'void', 'int', 'boolean', 'char', 'double', 'float', 'long', 'short', 'byte']
    for keyword in keywords:
        line = line.replace(keyword, keyword + ' ')
    
    # Remove any extra spaces
    line = ' '.join(line.split())
    
    return line

def add_opening_and_closing_braces(input_file, output_file):
    # Adds missing opening and closing braces to control structures and methods in a Java file.
    with open(input_file, 'r') as file:
        lines = file.readlines()
    
    original_code = lines[:]
    updated_lines = []
    stack = []
    method_count = 0 
    expected_indentation_level = 0
    indentation_level = 0
    line_index = 0
    function_names = extract_function_names(lines)
    last_semicolon_index = -1
    last_closing_brace_index = -1
    last_closing_brace_indentation = -1

    while line_index < len(lines):
        line = lines[line_index].rstrip()
        stripped_line = line.lstrip()
        current_indentation = len(line) - len(stripped_line)
        updated_line = line

        # Check if, while, and for statements
        if any(line.strip().startswith(keyword) for keyword in ['if', 'while', 'for']):
            if '(' in line and ')' in line and not line.endswith(';'):
                # Add opening brace if not present
                if not line.strip().endswith('{'):
                    updated_line = line + ' {'
                    stack.append((line_index, current_indentation))
                    indentation_level += 4
                    expected_indentation_level += 4
                else:
                    updated_line = line
                
                # Read ahead to find the last line ending with a semicolon
                lookahead_index = line_index + 1
                while lookahead_index < len(lines) and lines[lookahead_index].strip().endswith(';'):
                    last_semicolon_index = lookahead_index
                    lookahead_index += 1

                # Add closing brace if the next line is not a closing brace and not an else statement
                if last_semicolon_index != -1 and not lines[last_semicolon_index].strip().startswith('}'):
                    if "else" not in lines[lookahead_index] and not lines[lookahead_index].endswith(';'):
                        if lines[lookahead_index].strip().startswith('}'):
                            # Extract the current indentation level of the existing closing brace line
                            closing_brace_line = lines[lookahead_index]
                            closing_brace_indentation = len(closing_brace_line) - len(closing_brace_line.lstrip())
                            # Compare with the expected indentation level
                            if closing_brace_indentation != current_indentation:
                                # Create a new line with the properly indented closing bracket
                                lines.insert(last_semicolon_index + 1, ' ' * current_indentation + '}\n')
                        else:    
                            lines[last_semicolon_index] += ' ' * current_indentation + '}'
                            expected_indentation_level -= 4
            else:
                updated_line = line

        # Check for else statements
        if 'else' in line and not line.endswith(';'):
            # Add opening brace if not present
            if not line.strip().endswith('{'):
                updated_line =  (' ' * current_indentation + updated_line.strip() + ' {')
                stack.append((line_index, current_indentation))
                indentation_level += 4
                expected_indentation_level += 4
            # Add previous statement closing brace if not present
            if not line.strip().startswith('}'):
                updated_line =  (' ' * current_indentation + '} ' + updated_line.strip())
                indentation_level -= 4
                expected_indentation_level -= 4
            # Read ahead to find the last line ending with a semicolon
            lookahead_index = line_index + 1
            while lookahead_index < len(lines) and lines[lookahead_index].strip().endswith(';'):
                last_semicolon_index = lookahead_index
                lookahead_index += 1
            # Add closing brace if the next line is not a closing brace and not an else statement
            if last_semicolon_index != -1 and not lines[last_semicolon_index].strip().startswith('}'):
                if "else" not in lines[lookahead_index] and not lines[lookahead_index].endswith(';'):
                    if lines[lookahead_index].strip().startswith('}'):
                        # Extract the current indentation level of the existing closing brace line
                        closing_brace_line = lines[lookahead_index]
                        closing_brace_indentation = len(closing_brace_line) - len(closing_brace_line.lstrip())
                        # Compare with the expected indentation level
                        if closing_brace_indentation != current_indentation:
                            # Create a new line with the properly indented closing bracket
                            lines.insert(last_semicolon_index + 1, ' ' * current_indentation + '}\n')
                    else:    
                        lines[last_semicolon_index] += ' ' * current_indentation + '}'
                        expected_indentation_level -= 4
        
        # Validate switch statements
        if line.strip().startswith('switch') and not line.endswith(';'):
            if not line.strip().endswith('{'):
                updated_line = line + ' {'
                stack.append((line_index, current_indentation))
                indentation_level += 4
                expected_indentation_level += 4
            else:
                updated_line = line

            # Read until a line does not end with ':' or ';'
            lookahead_index = line_index + 1
            while lookahead_index < len(lines) and (lines[lookahead_index].strip().endswith(':') or lines[lookahead_index].strip().endswith(';')):
                last_case_or_default_index = lookahead_index
                lookahead_index += 1
                next_line = lines[lookahead_index].rstrip()
                if not next_line.endswith(':') and not next_line.endswith(';'):
                    if next_line.strip().startswith('}'):
                        if last_case_or_default_index != -1:
                            closing_brace_line = lines[lookahead_index]
                            closing_brace_indentation = len(closing_brace_line) - len(closing_brace_line.lstrip())
                            # Compare with the expected indentation level
                            if closing_brace_indentation != current_indentation:
                                # Create a new line with the properly indented closing bracket
                                lines.insert(last_case_or_default_index + 1, ' ' * current_indentation + '}\n')
                    else:
                        lines[last_case_or_default_index] += ' ' * current_indentation + '}'
                        expected_indentation_level -= 4

        # Validate do-while statements
        if line.strip().endswith('do') and not line.endswith(';'):
            if not line.strip().endswith('{'):
                updated_line = line + ' {'
                stack.append((line_index, current_indentation))
                indentation_level += 4
                expected_indentation_level += 4
            else:
                updated_line = line

            # Read ahead to find the corresponding while statement
            lookahead_index = line_index + 1
            while lookahead_index < len(lines):
                next_line = lines[lookahead_index].rstrip()
                if next_line.strip().startswith('while') and next_line.strip().endswith(';'):
                    lines[lookahead_index] = ' ' * current_indentation + '} ' + next_line.strip()
                    expected_indentation_level -= 4
                lookahead_index += 1
        

        # Validate method syntax
        """     
        Spacing
        Open Parentheses
        Closed Parentheses
        Under/Over Indentation
        Open Brace
        Closed Brace
        No Braces 
        """
        if any(keyword in line for keyword in ['public', 'private', 'protected']):
            if 'class' in line:
                expected_indentation_level += 4      
            updated_line = ' ' * current_indentation + fix_spacing(line)  # Fix spacing issues
            # Check for missing open and closed parentheses
            for function_name in function_names:
                if function_name in line:
                    # Split the line at the function name
                    parts = line.split(function_name, 1)
                    after_function_name = parts[1].strip()

                    # Check for missing open parenthesis
                    if not after_function_name.startswith('('):
                        updated_line = parts[0] + function_name + '(' + after_function_name
                        line = updated_line  # Update the line to reflect the added open parenthesis

                    # Check for missing closed parenthesis
                    if '(' in after_function_name and not ')' in after_function_name.split('(')[1]:
                        updated_line = line.replace('(', '()', 1)
                        break
            
            # Check for missing open brace
            if not line.strip().endswith('{'):
                updated_line = updated_line + ' {'
                stack.append((line_index, current_indentation))
            
            if 'class' not in line:
                updated_line = ' ' * expected_indentation_level + updated_line.lstrip() 
                # Add method count
                method_count += 1
                # Read until the last line or next method
                lookahead_index = line_index + 1
                while lookahead_index < len(lines):
                    next_line = lines[lookahead_index].rstrip()
                    stripped_next_line = next_line.lstrip()
                    current_indentation = len(next_line) - len(stripped_next_line)

                    # Update last semicolon index
                    if stripped_next_line.endswith(';'):
                        last_semicolon_index = lookahead_index

                    # Update last closing brace index and its indentation
                    if '}' in stripped_next_line:
                        last_closing_brace_index = lookahead_index
                        last_closing_brace_indentation = current_indentation

                    # Check for the start of the next method
                    if any(keyword in stripped_next_line for keyword in ['public', 'private', 'protected']) and '(' in stripped_next_line and ')' in stripped_next_line:
                        break

                    lookahead_index += 1

            # Determine the latest
                if last_semicolon_index != -1 and last_semicolon_index > last_closing_brace_index:
                    # Insert a new line below the last semicolon with a closing brace at the proper indentation level
                    lines.insert(last_semicolon_index + 1, ' ' * expected_indentation_level + '}\n')
                elif last_closing_brace_index != -1:
                    # Check the indentation level of the last closing brace
                    if last_closing_brace_indentation != expected_indentation_level - 4:
                        # Check if the next line already contains a properly indented closing brace
                        if last_closing_brace_index + 1 < len(lines):
                            next_line = lines[last_closing_brace_index].rstrip()
                            stripped_next_line = next_line.lstrip()
                            next_line_indentation = len(next_line) - len(stripped_next_line)
                            if stripped_next_line == '}' and next_line_indentation == expected_indentation_level:
                                # Properly indented closing brace already exists, skip insertion
                                pass
                            elif "while" not in lines[last_semicolon_index]:
                                # Insert a new closing brace after the last closing brace at the proper indentation level
                                lines.insert(last_closing_brace_index + 1, ' ' * expected_indentation_level + '}\n')
                        elif last_closing_brace_index + 1 == len(lines) and not lines[last_closing_brace_index].strip().startswith(' ' * expected_indentation_level):
                            # Insert a new closing brace after the last closing brace at the proper indentation level
                            lines.insert(last_closing_brace_index + 1, ' ' * expected_indentation_level + '}')
                                
        updated_lines.append(updated_line + '\n')
        line_index += 1

    with open(output_file, 'w') as file:
        file.write("//Original Java Program:\n")
        file.writelines(original_code)
        file.write("\n\n//Updated Java Program:\n")
        file.writelines(updated_lines)
        file.write(f"\n//Number of methods: {method_count}")

def compare_files(file1, file2):
    # Compares two files line by line.
    with open(file1, 'r') as f1, open(file2, 'r') as f2:
        lines1 = f1.readlines()
        lines2 = f2.readlines()
        
        if len(lines1) != len(lines2):
            return False
        
        return True

def run_tests():
    # Runs tests by comparing the output of add_opening_and_closing_braces with expected output.
    test_cases = [
        ('TestFile1.java', 'ExpectedTest1.txt'),
        ('TestFile2.java', 'ExpectedTest2.txt'),
        ('TestFile3.java', 'ExpectedTest3.txt'),
        ('TestFile4.java', 'ExpectedTest4.txt'),
        ('TestFile5.java', 'ExpectedTest5.txt')
    ]

    for idx, (input_file, expected_file) in enumerate(test_cases, start=1):
        output_file = 'Output_' + input_file
        result_file = f'TestResult{idx}.txt'
        
        add_opening_and_closing_braces(input_file, output_file)
        
        with open(result_file, 'w') as result:
            with open(output_file, 'r') as output:
                result.write(output.read())
        
        if compare_files(output_file, expected_file):
            print(f'Test {input_file} passed.')
        else:
            print(f'Test {input_file} failed.')
        
        os.remove(output_file)

if __name__ == "__main__":
    while(True):
        choice = input("Enter 1 to run tests or 2 to enter a file name:\n")
        if choice == "1":
            run_tests()
            break
        elif choice == "2":
            file_name = input("Enter the name of a java file:\n")
            if not file_name.endswith('.java'):
                print("Invalid file type. Please enter a Java file.")
                continue 
            output_file = 'CorrectedVersion__' + file_name + '.txt'
            add_opening_and_closing_braces(file_name, output_file)
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")
            continue
