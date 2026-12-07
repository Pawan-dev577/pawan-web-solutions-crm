def generate_all_packages(services: list[str]) -> list[list[str]]:
    result = []

    def backtrack(index: int, current_combo: list[str]):
        # Base case: jab saari services par faisla ho jaye
        if index == len(services):
            result.append(current_combo.copy())
            return

        # Rasta 1: Current service ko EXCLUDE karo (mat lo)
        backtrack(index + 1, current_combo)

        # Rasta 2: Current service ko INCLUDE karo (le lo)
        current_combo.append(services[index])
        backtrack(index + 1, current_combo)
        current_combo.pop()  # Backtrack: wapas pehle jaisa karo

    backtrack(0, [])
    return result


# Interview Test Case
agency_services = ["SEO", "Ads", "Logo"]
all_combos = generate_all_packages(agency_services)

print(f"Total Combinations: {len(all_combos)}")
for combo in all_combos:
    print(combo)