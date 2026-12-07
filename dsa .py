from collections import deque


def shortest_referral_hops(network: dict[str, list[str]], start: str, target: str) -> int:
    visited = set([start])
    queue = deque([(start, 0)])  # (current_person, steps_taken)

    while queue:
        person, steps = queue.popleft()
        if person == target:
            return steps

        for friend in network.get(person, []):
            if friend not in visited:
                visited.add(friend)
                queue.append((friend, steps + 1))

    return -1  # Agar koi connection na mile


# Interview Test Case: Referral Network Graph
referral_graph = {
    "Pawan": ["Apex Clinic", "Pro Fitness"],
    "Apex Clinic": ["Spice Kitchen", "Metro Dental"],
    "Pro Fitness": ["City Gym"],
    "Spice Kitchen": [],
    "Metro Dental": [],
    "City Gym": []
}

hops = shortest_referral_hops(referral_graph, "Pawan", "Metro Dental")
print(f"Pawan se Metro Dental tak minimum steps: {hops}")