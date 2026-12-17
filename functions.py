import sqlite3


class Tasks:
  def __init__(self, tasks: str, is_done: int = 0, task_id: int | None = None):
    self.id = task_id
    self.tasks = tasks
    self.is_done = is_done

  def __str__(self):
    if self.is_done == 0 :
      return f"{self.tasks} | not done"
    else:
      return f"{self.tasks} | done"
class Manager:
  def __init__(self):
    self.conn = sqlite3.connect("to_do.db")
    self.cursor =self.conn.cursor()
    with open("schema.sql","r") as f:
      self.cursor.executescript(f.read())

  def close(self):
    self.conn.close()

  def add_task(self, task: Tasks):
    self.cursor.execute("""INSERT INTO to_do ("task","is_done") VALUES (?,?)""", (task.tasks, task.is_done))
    self.conn.commit()
    return (self.cursor.lastrowid or 0) >= 1

  def get_all(self):
    data = self.cursor.execute("""SELECT * FROM to_do""").fetchall()
    tasks = []
    for task in data:
      tasks.append(Tasks(task[1], task[2], task[0]))
    return tasks

  def unfinished(self):
    tasks = self.get_all()
    return list(filter(lambda t:t.is_done == 0, tasks))

  def finished(self):
    tasks = self.get_all()
    return list(filter(lambda t:t.is_done == 1, tasks))

  def mark_done(self,task_id: int):
    self.cursor.execute("""UPDATE to_do SET is_done = 1 WHERE id = ?""",(task_id,))
    self.conn.commit()
    return self.cursor.rowcount >0