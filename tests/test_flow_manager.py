from flow_manager import FlowManager
from tasks import (
    task1_fetch_data,
    task2_process_data,
    task3_store_data
)

TASK_REGISTRY = {
    "task1": task1_fetch_data,
    "task2": task2_process_data,
    "task3": task3_store_data
}

FLOW_CONFIG = {
    "flow": {
        "id": "test_flow",
        "name": "Test Flow",
        "start_task": "task1",
        "tasks": [
            {"name": "task1"},
            {"name": "task2"},
            {"name": "task3"}
        ],
        "conditions": [
            {
                "source_task": "task1",
                "outcome": "success",
                "target_task_success": "task2",
                "target_task_failure": "end"
            },
            {
                "source_task": "task2",
                "outcome": "success",
                "target_task_success": "task3",
                "target_task_failure": "end"
            }
        ]
    }
}

def test_flow_execution_success(capsys):
    manager = FlowManager(FLOW_CONFIG, TASK_REGISTRY)
    manager.execute()

    captured = capsys.readouterr()
    assert "Flow execution completed" in captured.out
