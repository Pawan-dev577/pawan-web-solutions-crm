import asyncio
import time

# Async function (jo beech mein wait karte waqt doosre kaam ko block nahi karta)
async def send_invoice(client_name: str):
    print(f"📤 {client_name} ko invoice bhejna shuru...")
    await asyncio.sleep(2)  # Maan lo email/WhatsApp API mein 2 second lagte hain
    print(f"✅ {client_name} ko invoice mil gaya!")

async def main():
    start = time.time()
    
    # Teeno clients ko ek saath (concurrently) invoice bhejna
    await asyncio.gather(
        send_invoice("CarePlus Clinic"),
        send_invoice("Royal Fitness"),
        send_invoice("City Hospital")
    )
    
    print(f"\n⚡ Total Time laga: {round(time.time() - start, 2)} seconds (6 sec ke badle!)")

asyncio.run(main())