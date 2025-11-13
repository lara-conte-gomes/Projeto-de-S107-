# planner_test_manual.py

import study as planner

planner.clear_tasks()  # Limpa tudo antes

planner.add_task("Estudar redes")
planner.add_task("Ler capítulo de SO")
planner.complete_task(1)

for i, task in enumerate(planner.get_tasks()):
    print(f"{i+1}. {task['tarefa']} - {'Feito' if task['concluida'] else 'Caminhando'}")
