# Flow Manager Microservice (Python)

## Overview
This project implements a generic Flow Manager system that executes tasks sequentially based on configurable conditions.
The flow definition is provided via JSON, making the system extensible and reusable.

## Features
- Sequential task execution
- Conditional flow control (success/failure)
- JSON-driven configuration
- Microservice architecture using FastAPI
- Easily extensible task registry

## Project Structure
flow-manager/
├── app.py # FastAPI entry point
├── flow_manager.py # Core flow execution engine
├── tasks.py # Task implementations
├── sample_flow.json # Example flow configuration
├── requirements.txt
└── README.md


## How Flow Works
1. Flow execution starts from `start_task`
2. Each task returns success or failure
3. Conditions determine next task or flow termination
4. Flow ends when no next task is defined or `end` is reached

## Running the Project

### Install dependencies
pip install -r requirements.txt

### Start the server
uvicorn app:app --reload

### Execute the flow
curl -X POST http://127.0.0.1:8000/execute-flow \
-H "Content-Type: application/json" \
-d @sample_flow.json