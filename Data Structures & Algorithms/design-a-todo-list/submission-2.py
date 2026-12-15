from dataclasses import dataclass
from typing import List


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
        self.user_tasks = {}  # userId -> [task_ids]

    def addTask(self, userId: int, taskDescription: str, dueDate: int, tags: List[str]) -> int:
        tags = set(tags)
        task_id = self.task_id_counter

        new_task = Task(task_id, userId, taskDescription, dueDate, tags)
        self.tasks.append(new_task)

        # Index by userId
        if userId not in self.user_tasks:
            self.user_tasks[userId] = []
        self.user_tasks[userId].append(task_id)

        self.task_id_counter += 1
        return task_id

    def _getUserUnfinishedTasks(self, userId: int) -> List[Task]:
        """Helper: get unfinished tasks for a user, sorted by due date"""
        if userId not in self.user_tasks:
            return []

        tasks = [
            self.tasks[task_id - 1]
            for task_id in self.user_tasks[userId]
            if not self.tasks[task_id - 1].completed
        ]
        return sorted(tasks, key=lambda t: t.due_date)

    def getAllTasks(self, userId: int) -> List[str]:
        return [t.description for t in self._getUserUnfinishedTasks(userId)]

    def getTasksForTag(self, userId: int, tag: str) -> List[str]:
        return [t.description for t in self._getUserUnfinishedTasks(userId) if tag in t.tags]

    def completeTask(self, userId: int, taskId: int) -> None:
        index = taskId - 1
        if 0 <= index < len(self.tasks):
            task = self.tasks[index]
            if task.user_id == userId and not task.completed:
                task.completed = True
