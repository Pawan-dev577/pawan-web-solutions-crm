import heapq


def get_top_k_clients(fees: list[int], k: int) -> list[int]:
    min_heap = []

    for fee in fees:
        heapq.heappush(min_heap, fee)
        # Agar heap mein k se zyada items ho jayein, toh sabse chhota hata do
        if len(min_heap) > k:
            heapq.heappop(min_heap)

    # Top K elements ko bade se chhote kram mein return karo
    return sorted(min_heap, reverse=True)


# Interview Test Case
project_fees = [5000, 18000, 3000, 25000, 12000, 40000, 8000]
top_3 = get_top_k_clients(project_fees, 3)

print(f"All Fees     : {project_fees}")
print(f"Top 3 Clients: {top_3}")