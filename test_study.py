import study as planner

def setup_function():
    # Limpa antes de cada teste
    planner.clear_tasks()

def test_add_task():
    result = planner.add_task("Estudar matemática")
    assert result == "Estudar matemática"
    assert len(planner.get_tasks()) == 1
    assert planner.get_tasks()[0]["tarefa"] == "Estudar matemática"
    assert not planner.get_tasks()[0]["concluida"]

def test_complete_task_valid_index():
    planner.add_task("Ler livro de redes")
    success = planner.complete_task(0)
    assert success
    assert planner.get_tasks()[0]["concluida"]

def test_complete_task_invalid_index():
    planner.add_task("Ver aula de sistemas")
    success = planner.complete_task(2)
    assert not success
    assert not planner.get_tasks()[0]["concluida"]

def test_get_tasks_multiple():
    planner.add_task("Tarefa 1")
    planner.add_task("Tarefa 2")
    tasks = planner.get_tasks()
    assert len(tasks) == 2
    assert tasks[0]["tarefa"] == "Tarefa 1"
    assert tasks[1]["tarefa"] == "Tarefa 2"
