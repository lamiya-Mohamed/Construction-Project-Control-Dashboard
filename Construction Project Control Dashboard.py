import matplotlib.pyplot as plt

class Task:
    def __init__(self, task_name, responsible, delivery_date, status, estimated_cost):
        self.task_name = task_name
        self.responsible = responsible
        self.delivery_date = delivery_date
        self.status = status.lower()  # توحيد الحروف لتجنب مشاكل المقارنة
        self.estimated_cost = estimated_cost

    def is_completed(self):
        return self.status == "completed"

class Resource:
    def __init__(self, supplier_name, role, availability):
        self.supplier_name = supplier_name
        self.role = role
        self.availability = availability

    def is_available(self):
        return self.availability == "متاح"

class Risk:
    def __init__(self, name_danger, impact, probability, mitigation_plan):
        self.name_danger = name_danger
        self.impact = impact
        self.probability = probability
        self.mitigation_plan = mitigation_plan

    def calculate_risk_score(self):
        return self.impact * self.probability

class Project:
    def __init__(self, project_name):
        self.project_name = project_name
        self.task_list = []
        self.risk_list = []
        self.resource_list = []

    def add_task(self, task):
        self.task_list.append(task)

    def add_risk(self, risk):
        self.risk_list.append(risk)

    def add_resource(self, resource):
        self.resource_list.append(resource)

    def calculate_total_cost(self):
        return sum(task.estimated_cost for task in self.task_list)

    def count_completed_tasks(self):
        return sum(1 for task in self.task_list if task.is_completed())

    def count_pending_tasks(self):
        return sum(1 for task in self.task_list if not task.is_completed())

    def calculate_overall_risk(self):
        return sum(risk.calculate_risk_score() for risk in self.risk_list)

    def save_project_to_file(self, filename="project.txt"):
        with open(filename, "w", encoding="utf-8") as file:
            file.write(f"Project Name: {self.project_name}\n\n")
            file.write("Tasks:\n")
            for task in self.task_list:
                file.write(f"{task.task_name}, {task.responsible}, {task.status}, {task.estimated_cost}\n")
            file.write("\nRisks:\n")
            for risk in self.risk_list:
                file.write(f"{risk.name_danger}, Impact: {risk.impact}, Probability: {risk.probability}, "
                           f"Mitigation: {risk.mitigation_plan}, Score: {risk.calculate_risk_score()}\n")

    def plot_dashboard(self):
        tasks_name = [task.task_name for task in self.task_list]
        task_status = [1 if task.is_completed() else 0 for task in self.task_list]
        risk_score = [risk.calculate_risk_score() for risk in self.risk_list]

        plt.figure(figsize=(10,5))

        # Plot task completion status
        plt.subplot(1,2,1)
        plt.bar(tasks_name, task_status, color='green')
        plt.title("Task Completion Status")
        plt.ylabel("Completed=1 / Pending=0")
        plt.xticks(rotation=45)

        # Plot risk scores
        plt.subplot(1,2,2)
        plt.bar([risk.name_danger for risk in self.risk_list], risk_score, color='red')
        plt.title("Risk Scores")
        plt.ylabel("Score")
        plt.xticks(rotation=45)

        plt.tight_layout()
        plt.show()


# Example usage
p1 = Project("البنك العربي الافريقي")
t1 = Task("Site Preparation", "Civil Team", "2025-01-15", "Completed", 500000)
t2 = Task("Foundation Work", "Engineering Team", "2025-02-01", "Pending", 750000)
r1 = Risk("Labor shortage", 3, 4, "Hire subcontractors")
r2 = Risk("Material Delay", 2, 5, "Order materials early")

p1.add_task(t1)
p1.add_task(t2)
p1.add_risk(r1)
p1.add_risk(r2)

# Save project data
p1.save_project_to_file()

# Plot dashboard
p1.plot_dashboard()
