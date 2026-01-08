from fastapi import FastAPI
from flow_manager import FlowManager
from tasks import (
    task1_fetch_data,
    task2_process_data,
    task3_store_data
)

app = FastAPI()

TASK_REGISTRY = {
    "task1": task1_fetch_data,
    "task2": task2_process_data,
    "task3": task3_store_data
}

@app.post("/execute-flow")
def execute_flow(flow_json: dict):
    manager = FlowManager(flow_json, TASK_REGISTRY)
    manager.execute()
    return {"message": "Flow executed successfully"}
