"""
Task pool for concurrent processing.
"""

import asyncio
from typing import List, Any, Callable, Optional
from dataclasses import dataclass
from enum import Enum


class TaskState(Enum):
    """Task execution states."""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class Task:
    """Represents a task in the pool."""
    id: str
    func: Callable
    args: tuple
    kwargs: dict
    state: TaskState = TaskState.PENDING
    result: Optional[Any] = None
    error: Optional[Exception] = None


class TaskPool:
    """Pool for managing concurrent tasks."""

    def __init__(self, max_concurrent: int = 4):
        """
        Initialize task pool.

        Args:
            max_concurrent: Maximum number of concurrent tasks
        """
        self.max_concurrent = max_concurrent
        self.tasks: List[Task] = []
        self.semaphore = asyncio.Semaphore(max_concurrent)

    def add_task(self, task_id: str, func: Callable, *args, **kwargs) -> None:
        """
        Add a task to the pool.

        Args:
            task_id: Unique task identifier
            func: Function to execute
            *args: Positional arguments
            **kwargs: Keyword arguments
        """
        # Check for duplicate task IDs
        if any(task.id == task_id for task in self.tasks):
            raise ValueError(f"Task with ID '{task_id}' already exists")

        task = Task(
            id=task_id,
            func=func,
            args=args,
            kwargs=kwargs
        )
        self.tasks.append(task)

    async def execute_all(self) -> List[Task]:
        """
        Execute all tasks in the pool concurrently.

        Returns:
            List of completed tasks
        """
        async def execute_task(task: Task) -> Task:
            async with self.semaphore:
                task.state = TaskState.RUNNING
                try:
                    task.result = await task.func(*task.args, **task.kwargs)
                    task.state = TaskState.COMPLETED
                except Exception as e:
                    task.error = e
                    task.state = TaskState.FAILED
                return task

        # Create tasks
        coroutines = [execute_task(task) for task in self.tasks]

        # Execute concurrently
        results = await asyncio.gather(*coroutines, return_exceptions=True)

        # Update tasks with results
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                self.tasks[i].error = result
                self.tasks[i].state = TaskState.FAILED
            else:
                self.tasks[i] = result

        return self.tasks

    async def execute_batch(self, batch_size: int) -> List[Task]:
        """
        Execute tasks in batches.

        Args:
            batch_size: Number of tasks per batch

        Returns:
            List of completed tasks
        """
        all_results = []

        for i in range(0, len(self.tasks), batch_size):
            batch = self.tasks[i:i + batch_size]

            # Execute batch
            batch_coroutines = []
            for task in batch:
                async def execute_single(task):
                    async with self.semaphore:
                        task.state = TaskState.RUNNING
                        try:
                            task.result = await task.func(*task.args, **task.kwargs)
                            task.state = TaskState.COMPLETED
                        except Exception as e:
                            task.error = e
                            task.state = TaskState.FAILED
                        return task

                batch_coroutines.append(execute_single(task))

            batch_results = await asyncio.gather(*batch_coroutines, return_exceptions=True)
            all_results.extend(batch_results)

        return all_results

    def get_completed_tasks(self) -> List[Task]:
        """Get all completed tasks."""
        return [task for task in self.tasks if task.state == TaskState.COMPLETED]

    def get_failed_tasks(self) -> List[Task]:
        """Get all failed tasks."""
        return [task for task in self.tasks if task.state == TaskState.FAILED]

    def get_pending_tasks(self) -> List[Task]:
        """Get all pending tasks."""
        return [task for task in self.tasks if task.state == TaskState.PENDING]

    def get_running_tasks(self) -> List[Task]:
        """Get all running tasks."""
        return [task for task in self.tasks if task.state == TaskState.RUNNING]

    def clear_completed(self) -> None:
        """Remove completed tasks from the pool."""
        self.tasks = [task for task in self.tasks if task.state != TaskState.COMPLETED]

    def reset_failed(self) -> None:
        """Reset failed tasks to pending state."""
        for task in self.tasks:
            if task.state == TaskState.FAILED:
                task.state = TaskState.PENDING
                task.error = None
                task.result = None
