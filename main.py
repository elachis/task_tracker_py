todos = []

while True:
    user_prompt = input("Do you want to 'see' or 'add' or 'edit' to your todos? or 'exit': ")
    user_prompt = user_prompt.strip()

    match user_prompt:
        case 'add':
            todo = input('Enter your Todo: ')
            todos.append(todo)
        case 'see':
            for item in todos:
                item = item.capitalize()
                print(item)
        case 'edit':
            which = int(input("which todo do you want to edit?: "))
            which -= 1  # Adjust for zero-based index
            new_todo = input("Enter the new todo: ")
            todos[which] = new_todo
        case 'exit':
            break
        case ran:
            print("wtf gng ts not funny, enter a valid command ts pmo")
print('Bye-bye')