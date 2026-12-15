from dataclasses import dataclass

@dataclass
class Task:
    task_id: int
    user_id: int
    description: str
    due_date: int
    tags: set[str]
    completed: bool = False


class TodoList:
    def __init__(self):
        self.task_id_counter = 1
        self.tasks = []
        

    def addTask(self, userId: int, taskDescription: str, dueDate: int, tags: List[str]) -> int:
        tags = set(tags)

        task_id = self.task_id_counter
        new_task = Task(task_id, userId, taskDescription, dueDate, tags)
        self.tasks.append(new_task)
        self.task_id_counter += 1
        
        return new_task.task_id
        
    def getAllTasks(self, userId: int) -> List[str]:
        res = []
        descriptions = []
      
        for task in self.tasks:
            if task.user_id == userId and not task.completed:
                res.append(task)

        res.sort(key=lambda task: task.due_date)
        for task in res:
            descriptions.append(task.description)
        
        return descriptions
        
        
    def getTasksForTag(self, userId: int, tag: str) -> List[str]:
        res = []
        descriptions = []
        
        for task in self.tasks:
            if task.user_id == userId and not task.completed and tag in task.tags:
                res.append(task)
        
        res.sort(key=lambda task: task.due_date)
        for task in res:
            descriptions.append(task.description)
        
        return descriptions
        
    def completeTask(self, userId: int, taskId: int) -> None:
        index = taskId - 1
        if 0 <= index < len(self.tasks):
            task = self.tasks[index]
            if task.user_id == userId and not task.completed:
                task.completed = True
