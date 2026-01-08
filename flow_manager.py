class FlowManager:
    def __init__(self, flow_config, task_registry):
        self.flow = flow_config["flow"]
        self.tasks = {task["name"]: task for task in self.flow["tasks"]}
        self.conditions = self.flow["conditions"]
        self.task_registry = task_registry
        self.context = {}

    def get_condition_for_task(self, task_name):
        for condition in self.conditions:
            if condition["source_task"] == task_name:
                return condition
        return None

    def execute(self):
        current_task_name = self.flow["start_task"]

        while current_task_name != "end":
            task_func = self.task_registry.get(current_task_name)

            if not task_func:
                raise Exception(f"Task '{current_task_name}' not implemented")

            result = task_func(self.context)
            self.context[current_task_name] = result.data

            condition = self.get_condition_for_task(current_task_name)

            if not condition:
                print("No condition found. Ending flow.")
                break

            if result.status == condition["outcome"]:
                next_task = condition["target_task_success"]
            else:
                next_task = condition["target_task_failure"]

            print(f"Task {current_task_name} → {result.status}, Next → {next_task}")
            current_task_name = next_task

        print("Flow execution completed")
