"""
SuperClaude Execution Engine

The task runner: plan tasks by their dependencies and run each group in parallel.

Usage:
    from superclaude.execution import ParallelExecutor, Task
"""

from .parallel import (
    ExecutionPlan,
    ParallelExecutor,
    Task,
    TaskStatus,
    should_parallelize,
)

__all__ = [
    "ExecutionPlan",
    "ParallelExecutor",
    "Task",
    "TaskStatus",
    "should_parallelize",
]
