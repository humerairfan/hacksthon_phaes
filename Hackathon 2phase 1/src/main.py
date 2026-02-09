"""
Main Module - Entry Point and Application Orchestration

This module coordinates the application flow and user interaction loop.
"""

import sys
import todo_manager
import display


def handle_add_todo() -> None:
    """Handle the 'Add todo' menu option."""
    title = display.get_user_input("Enter todo title: ")

    success, message = todo_manager.add_todo(title)

    if success:
        display.display_success(message)
    else:
        display.display_error(message)


def handle_view_all_todos() -> None:
    """Handle the 'View all todos' menu option."""
    todos_list = todo_manager.view_all_todos()
    display.display_todos(todos_list)


def handle_update_todo() -> None:
    """Handle the 'Update todo' menu option."""
    todo_id = display.get_integer_input("Enter todo ID: ")

    if todo_id is None:
        return  # Error already displayed by get_integer_input

    new_title = display.get_user_input("Enter new title: ")

    success, message = todo_manager.update_todo(todo_id, new_title)

    if success:
        display.display_success(message)
    else:
        display.display_error(message)


def handle_delete_todo() -> None:
    """Handle the 'Delete todo' menu option."""
    todo_id = display.get_integer_input("Enter todo ID: ")

    if todo_id is None:
        return  # Error already displayed by get_integer_input

    success, message = todo_manager.delete_todo(todo_id)

    if success:
        display.display_success(message)
    else:
        display.display_error(message)


def handle_mark_complete() -> None:
    """Handle the 'Mark todo as complete' menu option."""
    todo_id = display.get_integer_input("Enter todo ID: ")

    if todo_id is None:
        return  # Error already displayed by get_integer_input

    success, message = todo_manager.mark_todo_complete(todo_id)

    if success:
        display.display_success(message)
    else:
        display.display_error(message)


def handle_quit() -> bool:
    """Handle the 'Quit' menu option."""
    display.display_goodbye()
    return True  # Signal to exit


def run_menu_loop() -> None:
    """
    Run the main interactive menu loop.

    Continuously displays menu, gets user choice, and routes to handlers
    until user chooses to quit.
    """
    while True:
        try:
            display.display_menu()
            choice = display.get_user_input("Enter your choice (1-6): ")

            if choice == "1":
                handle_add_todo()
            elif choice == "2":
                handle_view_all_todos()
            elif choice == "3":
                handle_update_todo()
            elif choice == "4":
                handle_delete_todo()
            elif choice == "5":
                handle_mark_complete()
            elif choice == "6":
                if handle_quit():
                    break
            else:
                display.display_error("Invalid choice. Please enter a number between 1 and 6.")

            display.display_separator()

        except KeyboardInterrupt:
            print("\n")
            display.display_goodbye()
            break
        except Exception as e:
            display.display_error(f"An unexpected error occurred: {e}")
            display.display_error("Please try again.")


def main() -> None:
    """
    Main entry point for the Todo application.

    Runs the interactive menu loop until user chooses to quit.
    """
    # Load existing todos from file
    todo_manager.load_data()

    # Show welcome message
    display.display_welcome()

    # Show how many todos were loaded
    count = todo_manager.get_todos_count()
    if count > 0:
        print(f"[INFO] Loaded {count} todo(s) from previous session.\n")

    # Run the app
    run_menu_loop()
    sys.exit(0)


if __name__ == "__main__":
    main()
