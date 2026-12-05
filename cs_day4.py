# Bina 'for' ya 'while' loop ke saare clients ki fees jodna (Recursion)
client_fees = [5000, 8000, 6000, 3000]

def total_revenue(fees_list):
    # 1. Base Case: Agar list khali ho gayi to 0 wapas karo aur ruk jao
    if len(fees_list) == 0:
        return 0
    
    # 2. Recursive Step: Pehli fee + baaki bachi list ka total
    return fees_list[0] + total_revenue(fees_list[1:])

print("Pawan Web Solutions Total Revenue: ₹", total_revenue(client_fees))