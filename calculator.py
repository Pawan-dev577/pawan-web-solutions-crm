print("=== Pawan Web Solutions - Smart Billing System ===")

while True:
    print("\n--- Naya Bill Banayein ---")
    client_name = input("Client ka naam likhein (band karne ke liye 'exit' likhein): ")
    
    # अगर 'exit' लिखा तो लूप रुक जाएगा
    if client_name.lower() == "exit":
        print("Billing System band ho raha hai. Dhanyavaad Pawan Bhai!")
        break

    print("\nPlan chunein:")
    print("1. Starter Website (Rs. 2999)")
    print("2. Pro React Booking App (Rs. 4999)")
    choice = input("1 ya 2 likhein: ")

    if choice == "1":
        plan_name = "Starter Website"
        price = 2999
    elif choice == "2":
        plan_name = "Pro React Booking App"
        price = 4999
    else:
        print("Galat number! Default Starter plan lagaya ja raha hai.")
        plan_name = "Starter Website"
        price = 2999

    discount = int(input("Kitna discount dena hai (Rs mein, nahi to 0 likhein): "))
    final_price = price - discount
    advance = final_price / 2

    print("\n==============================")
    print("       FINAL QUOTATION        ")
    print("==============================")
    print("Client Name  :", client_name)
    print("Selected Plan:", plan_name)
    print("Final Price  : Rs.", final_price)
    print("50% Advance  : Rs.", advance)
    print("==============================")

    with open("clients_record.txt", "a") as file:
        file.write(f"Client: {client_name} | Plan: {plan_name} | Final: Rs.{final_price} | Advance: Rs.{advance}\n")

    print("✅ Bill save ho gaya! Ab aap agle client ka bill bana sakte hain.")