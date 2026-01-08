from tasks import (
    task1_fetch_data,
    task2_process_data,
    task3_store_data,
    TaskResult
)

def test_task1_fetch_data_success():
    context = {}
    result = task1_fetch_data(context)

    assert isinstance(result, TaskResult)
    assert result.status == "success"
    assert "raw" in result.data


def test_task2_process_data_success():
    context = {
        "task1": {"raw": [1, 2, 3]}
    }
    result = task2_process_data(context)

    assert result.status == "success"
    assert result.data["processed"] == [2, 4, 6]


def test_task2_process_data_failure():
    context = {}
    result = task2_process_data(context)

    assert result.status == "failure"


def test_task3_store_data_success():
    context = {
        "task2": {"processed": [2, 4, 6]}
    }
    result = task3_store_data(context)

    assert result.status == "success"
