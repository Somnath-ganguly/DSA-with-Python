# Python program to evaluate postfix expression using stack

def evaluate_postfix(expression):

    stack = []

    # Traverse expression
    for char in expression:

        # If operand, push into stack
        if char.isdigit():
            stack.append(int(char))

        # If operator
        else:
            b = stack.pop()
            a = stack.pop()

            if char == '+':
                stack.append(a + b)

            elif char == '-':
                stack.append(a - b)

            elif char == '*':
                stack.append(a * b)

            elif char == '/':
                stack.append(a / b)

    # Final result
    return stack.pop()


# Input postfix expression
postfix = "23*54*+9-"

# Function call
result = evaluate_postfix(postfix)

# Output
print("Postfix Expression:", postfix)
print("Evaluation Result:", result)