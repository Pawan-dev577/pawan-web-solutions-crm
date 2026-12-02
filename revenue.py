# Function (हमारी कमाई गिनने वाली मशीन)
def check_business_report():
    print("========================================")
    print("   PAWAN WEB SOLUTIONS - PROFIT REPORT  ")
    print("========================================")

    total_clients = 0
    total_revenue = 0.0
    total_advance = 0.0

    # फ़ाइल को पढ़ने ("r") के लिए खोलना
    with open("clients_record.txt", "r") as file:
        # फ़ाइल की हर लाइन को एक-एक करके पढ़ना (for loop)
        for line in file:
            if line.strip() == "":
                continue
            
            total_clients += 1
            
            # लाइन से Final Price और Advance निकालना
            # उदाहरण लाइन: Client: Dr. Sharma | Plan: ... | Final: Rs.4499 | Advance: Rs.2249.5
            parts = line.split("|")
            
            final_str = parts[2].split("Rs.")[1].strip()
            advance_str = parts[3].split("Rs.")[1].strip()
            
            total_revenue += float(final_str)
            total_advance += float(advance_str)

    print(f"Total Clients Closed : {total_clients}")
    print(f"Total Business Value : Rs. {total_revenue}")
    print(f"Total 50% Advance    : Rs. {total_advance}")
    print("========================================")

# फंक्शन को चालू (Call) करना
check_business_report()
# किसी खास क्लाइंट को खोजने का फ़ंक्शन
def search_client():
    search_name = input("\nKis client ka record khojna hai? (Naam likhein ya skip karne ke liye Enter dabayein): ").strip()
    
    if search_name == "":
        return

    found = False
    print(f"\n--- '{search_name}' ke liye Search Result ---")
    with open("clients_record.txt", "r") as file:
        for line in file:
            if search_name.lower() in line.lower():
                print("👉", line.strip())
                found = True

    if not found:
        print("❌ Is naam ka koi client nahi mila.")

# Search फंक्शन को भी चलाना
search_client()