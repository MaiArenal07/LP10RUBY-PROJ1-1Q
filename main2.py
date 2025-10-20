from pyscript import document, display

def create_order(e):
    items = [
        document.getElementById("item1"),
        document.getElementById("item2"),
        document.getElementById("item3"),
        document.getElementById("item4"),
        document.getElementById("item5")
    ]
    
    total = 0
    for item in items:
        if item.checked:
            total += float(item.value)
    
    customer_name = document.getElementById("customer").value
    customer_address = document.getElementById("address").value
    contact_number = document.getElementById("contact_number").value
    
    display(f"Order for: {customer_name}", target="order_output1", append=False)
    display(f"Address: {customer_address}", target="order_output2", append=False)
    display(f"Contact number: {contact_number}", target="order_output3", append=False)
    display(f"Total: ₱ {total:.2f}", target="show", append=False)

