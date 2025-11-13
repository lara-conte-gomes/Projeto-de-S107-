study_tasks = []

def add_task(task):
    study_tasks.append({"tarefa": task, "concluida": False})
    return task

def get_tasks():
    return study_tasks

def complete_task(index):
    if 0 <= index < len(study_tasks):
        study_tasks[index]["concluida"] = True
        return True
    return False

def clear_tasks():  
    study_tasks.clear()
