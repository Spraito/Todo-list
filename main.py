from functions import Tasks, Manager


class ListApp:
  def __init__(self):
    self.task = Manager()

  def menu(self):
    print("\n=== TO-DO MANAGER ===")
    print("0. Exit")
    print("1. View all tasks")
    print("2. View unfinished tasks")
    print("3. View finished tasks")
    print("4. Add a task")
    print("5. Mark task as done")
    

  def execute(self):
    self.menu()
    while True:
      try:
        command = int(input("choice: "))

        if command == 0:
          self.task.close()
          break
        elif command == 1:  
          tasks = self.task.get_all()
          if not tasks:
            print("No tasks yet.")
          else:
            for index, task in enumerate(tasks, start = 1):
              print(f"[{index}] {task}")
        elif command == 2: 
          tasks = self.task.unfinished()
          if not tasks:
            print("No unfinished tasks yet.")
          else:
            for index, task in enumerate(tasks, start = 1):
              print(f"[{index}] {task}")

        elif command == 3: 
          tasks = self.task.finished()
          if not tasks:
            print("No finished tasks yet.")
          else:
            for index, task in enumerate(tasks, start = 1):
              print(f"[{index}] {task}")

        elif command == 4:
          task = input("task: ")

          if self.task.add_task(Tasks(task)):
            print("Task successfully added.")
          else:
            print("Task was not added")
        
        elif command == 5:
          for index, task in enumerate(self.task.unfinished(), start=1):
            print(f"[{index}] {task}")
          task_id = int(input("task no.: "))
          if task_id>=1 and task_id<=len(self.task.unfinished()):
            selected = self.task.unfinished()[task_id-1]
            if self.task.mark_done(selected.id):
              print("Task is finished.")
          

        else: 
          self.menu()

          
      except ValueError:
        print("Enter a valid number")
        self.menu() 

if __name__ == "__main__":
  l = ListApp()
  l.execute()
