class TaskResult:
    def __init__(self, status: str, data=None):
        self.status = status
        self.data = data


def task1_fetch_data(context):
    print("Executing Task 1: Fetch Data")
    data = {"raw": [1, 2, 3]}
    return TaskResult(status="success", data=data)


def task2_process_data(context):
    print("Executing Task 2: Process Data")
    raw_data = context.get("task1")
    if not raw_data:
        return TaskResult(status="failure")

    processed = [x * 2 for x in raw_data["raw"]]
    return TaskResult(status="success", data={"processed": processed})


def task3_store_data(context):
    print("Executing Task 3: Store Data")
    processed_data = context.get("task2")
    if not processed_data:
        return TaskResult(status="failure")

    print("Data stored:", processed_data)
    return TaskResult(status="success")
