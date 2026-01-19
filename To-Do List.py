import json
import os
from datetime import datetime
import sys

class TodoList:
    def __init__(self, filename="todo_list.json"):
        """Initialize the to-do list with a JSON file for storage"""
        self.filename = filename
        self.tasks = self.load_tasks()
    
    def load_tasks(self):
        """Load tasks from the JSON file"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    return json.load(file)
            except (json.JSONDecodeError, IOError):
                # If file is corrupted or can't be read, return empty list
                return []
        return []
    
    def save_tasks(self):
        """Save tasks to the JSON file"""
        try:
            with open(self.filename, 'w') as file:
                json.dump(self.tasks, file, indent=4)
        except IOError as e:
            print(f"Error saving tasks: {e}")
    
    def add_task(self, description):
        """Add a new task to the list"""
        if not description.strip():
            print("Task description cannot be empty!")
            return False
        
        # Create a new task with a unique ID
        task_id = 1
        if self.tasks:
            task_id = max(task['id'] for task in self.tasks) + 1
        
        new_task = {
            'id': task_id,
            'description': description.strip(),
            'status': 'pending',
            'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'completed_at': None
        }
        
        self.tasks.append(new_task)
        self.save_tasks()
        print(f"Task added successfully (ID: {task_id})")
        return True
    
    def delete_task(self, task_id):
        """Delete a task by ID"""
        # Find the task with the given ID
        for i, task in enumerate(self.tasks):
            if task['id'] == task_id:
                deleted_description = task['description']
                del self.tasks[i]
                self.save_tasks()
                print(f"Task '{deleted_description}' (ID: {task_id}) deleted successfully.")
                return True
        
        # If we get here, the task wasn't found
        print(f"Error: Task with ID {task_id} does not exist.")
        return False
    
    def mark_done(self, task_id):
        """Mark a task as completed"""
        for task in self.tasks:
            if task['id'] == task_id:
                if task['status'] == 'completed':
                    print(f"Task '{task['description']}' is already marked as completed.")
                    return True
                
                task['status'] = 'completed'
                task['completed_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.save_tasks()
                print(f"Task '{task['description']}' marked as completed!")
                return True
        
        # If we get here, the task wasn't found
        print(f"Error: Task with ID {task_id} does not exist.")
        return False
    
    def list_tasks(self, filter_type="all"):
        """List all tasks, with optional filtering"""
        if not self.tasks:
            print("No tasks in your to-do list.")
            return
        
        # Filter tasks if needed
        tasks_to_show = []
        if filter_type == "all":
            tasks_to_show = self.tasks
            print("\n" + "="*60)
            print("ALL TASKS")
            print("="*60)
        elif filter_type == "pending":
            tasks_to_show = [task for task in self.tasks if task['status'] == 'pending']
            print("\n" + "="*60)
            print("PENDING TASKS")
            print("="*60)
        elif filter_type == "completed":
            tasks_to_show = [task for task in self.tasks if task['status'] == 'completed']
            print("\n" + "="*60)
            print("COMPLETED TASKS")
            print("="*60)
        else:
            print("Invalid filter type. Showing all tasks.")
            tasks_to_show = self.tasks
        
        if not tasks_to_show:
            print(f"No {filter_type} tasks found.")
            return
        
        # Display tasks in a formatted table
        print(f"{'ID':<5} {'Status':<12} {'Description':<30} {'Created':<20}")
        print("-"*70)
        
        for task in tasks_to_show:
            status_display = "✓" if task['status'] == 'completed' else "○"
            status_text = f"{status_display} {task['status']}"
            
            # Truncate description if too long
            description = task['description']
            if len(description) > 28:
                description = description[:25] + "..."
            
            print(f"{task['id']:<5} {status_text:<12} {description:<30} {task['created_at']:<20}")
            
            # Show completion date if task is completed
            if task['status'] == 'completed' and task['completed_at']:
                print(f"     Completed on: {task['completed_at']}")
        
        # Show summary
        pending_count = sum(1 for task in self.tasks if task['status'] == 'pending')
        completed_count = sum(1 for task in self.tasks if task['status'] == 'completed')
        print(f"\nSummary: {pending_count} pending, {completed_count} completed, {len(self.tasks)} total")
    
    def clear_all(self):
        """Clear all tasks from the list"""
        if not self.tasks:
            print("The to-do list is already empty.")
            return False
        
        confirmation = input("Are you sure you want to delete ALL tasks? (yes/no): ")
        if confirmation.lower() == 'yes':
            self.tasks = []
            self.save_tasks()
            print("All tasks have been deleted.")
            return True
        else:
            print("Operation cancelled.")
            return False

def display_menu():
    """Display the main menu"""
    print("\n" + "="*60)
    print("TO-DO LIST APPLICATION")
    print("="*60)
    print("1. Add a new task")
    print("2. List all tasks")
    print("3. List pending tasks")
    print("4. List completed tasks")
    print("5. Mark a task as done")
    print("6. Delete a task")
    print("7. Clear all tasks")
    print("8. Exit")
    print("="*60)

def get_positive_integer(prompt):
    """Get a positive integer from user input with validation"""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Please enter a positive number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    """Main function to run the to-do list application"""
    todo_list = TodoList()
    
    print("Welcome to the To-Do List Application!")
    print(f"Tasks are stored in '{todo_list.filename}'")
    
    while True:
        display_menu()
        
        try:
            choice = input("\nEnter your choice (1-8): ").strip()
            
            if choice == '1':
                # Add a new task
                description = input("Enter task description: ")
                todo_list.add_task(description)
            
            elif choice == '2':
                # List all tasks
                todo_list.list_tasks("all")
            
            elif choice == '3':
                # List pending tasks
                todo_list.list_tasks("pending")
            
            elif choice == '4':
                # List completed tasks
                todo_list.list_tasks("completed")
            
            elif choice == '5':
                # Mark a task as done
                if not todo_list.tasks:
                    print("No tasks available to mark as done.")
                    continue
                    
                todo_list.list_tasks("pending")
                if any(task['status'] == 'pending' for task in todo_list.tasks):
                    task_id = get_positive_integer("\nEnter the ID of the task to mark as done: ")
                    todo_list.mark_done(task_id)
            
            elif choice == '6':
                # Delete a task
                if not todo_list.tasks:
                    print("No tasks available to delete.")
                    continue
                    
                todo_list.list_tasks("all")
                task_id = get_positive_integer("\nEnter the ID of the task to delete: ")
                todo_list.delete_task(task_id)
            
            elif choice == '7':
                # Clear all tasks
                todo_list.clear_all()
            
            elif choice == '8':
                # Exit the application
                print("Goodbye! Your tasks have been saved.")
                break
            
            else:
                print("Invalid choice. Please enter a number between 1 and 8.")
        
        except KeyboardInterrupt:
            print("\n\nProgram interrupted. Saving tasks before exit...")
            todo_list.save_tasks()
            sys.exit(0)
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            print("Please try again.")

if __name__ == "__main__":
    main()