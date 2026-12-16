from collections import deque

def can_finish(num_courses, prerequisites):
    # Step 1: Graph (Adjacency List) और हर कोर्स की शर्तों की गिनती (in_degree) बनाओ
    graph = {i: [] for i in range(num_courses)}
    in_degree = [0] * num_courses

    for course, pre in prerequisites:
        graph[pre].append(course)  # pre पूरा होने पर 'course' खुलता है
        in_degree[course] += 1     # 'course' पर 1 शर्त बढ़ गई

    # Step 2: जिन कोर्स पर कोई शर्त नहीं (in_degree == 0), उन्हें Queue में डालो
    queue = deque([i for i in range(num_courses) if in_degree[i] == 0])
    completed_courses = 0

    # Step 3: एक-एक करके कोर्स पूरा करो और अगले कोर्स अनलॉक करो
    while queue:
        curr = queue.popleft()
        completed_courses += 1

        for next_course in graph[curr]:
            in_degree[next_course] -= 1
            if in_degree[next_course] == 0:
                queue.append(next_course)

    # Step 4: अगर सारे कोर्स पूरे हो गए तो True, वरना Cycle है (False)
    return completed_courses == num_courses

# Test Case 1: 0 -> 1 -> 2 -> 3 (कोई Cycle नहीं -> Expected: True)
prereq1 = [[1, 0], [2, 1], [3, 2]]
print("Can finish Schedule 1:", can_finish(4, prereq1))

# Test Case 2: 0 -> 1 aur 1 -> 0 (Cycle फँस गई -> Expected: False)
prereq2 = [[1, 0], [0, 1]]
print("Can finish Schedule 2:", can_finish(2, prereq2))