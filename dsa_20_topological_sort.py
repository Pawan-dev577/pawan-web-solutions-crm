from collections import deque


def find_project_order(num_tasks: int, dependencies: list[list[int]]) -> list[int]:
    graph = {i: [] for i in range(num_tasks)}
    in_degree = [0] * num_tasks

    # Dependency [task, prerequisite] ka matlab: prerequisite -> task
    for task, prereq in dependencies:
        graph[prereq].append(task)
        in_degree[task] += 1

    # Jin tasks ki koi rukawat (in_degree == 0) nahi hai, unhe queue mein daalo
    queue = deque([i for i in range(num_tasks) if in_degree[i] == 0])
    execution_order = []

    while queue:
        curr_task = queue.popleft()
        execution_order.append(curr_task)

        for next_task in graph[curr_task]:
            in_degree[next_task] -= 1
            if in_degree[next_task] == 0:
                queue.append(next_task)

    # Agar saare tasks poore ho gaye toh order return karo, warna cycle hai
    return execution_order if len(execution_order) == num_tasks else []


# Interview Test Case 1: Valid Project Workflow
deps = [[1, 0], [2, 0], [3, 1], [3, 2]]
print("Valid Task Order :", find_project_order(4, deps))

# Interview Test Case 2: Deadlock / Cycle (0 aur 1 ek doosre par nirbhar)
deadlock_deps = [[1, 0], [0, 1]]
print("Deadlock Check   :", find_project_order(2, deadlock_deps))