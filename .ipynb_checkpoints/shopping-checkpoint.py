mamushop = [{'item':'floor', 'price':100, 'inventory':250},
            {'item':'sugar', 'price':180, 'inventory':500},
            {'item':'rice', 'price':300, 'inventory':500},
            {'item':'oil', 'price':500, 'inventory':1000},
            {'item':'ghee', 'price':500, 'inventory':500},
            {'item':'tea', 'price':400, 'inventory':100},
           {'item':'soap', 'price':200, 'inventory':50},
           {'item':'salt', 'price':50, 'inventory':100}]

def shopping():
    cart = {}
    while True:
        item_name = input("Enter the item you want to buy or press Q to exit:").lower()
        if item_name == 'q':
            break
        else:
            for a in mamushop:
                if a['item'] == item_name:
                    print(f"{item_name} {a['price']} ka hy'")
                    quantity = float(input("Kitna chaiye hy?"))
                    if a['inventory'] >= quantity:
                        cart[item_name] = a['price'] * quantity
                        a['inventory'] -= quantity
                    else:
                        print(f"{item_name} itna nhi hei")
                        break
    generate_bill(cart)


def generate_bill(cart):
    net = total(cart)
    tax = apply_tax(net)
    disc = apply_discount(net)
    for item, price in cart.items():
        print(f"""
        {item}  :  {price}
        """)
    print(f"""Total Amount : {net}
              Applied Discount : {disc}

              Tax Applied : {tax}

              Amount Payable : {net + tax - disc}""")


def total(cart):
    total_amt = sum(cart.values())
    return total_amt


def apply_discount(total_amt):
    if total_amt>=50000:
        disc = total_amt*.10
    elif total_amt >= 25000:
        disc = total_amt*.05
    elif total_amt >= 10000:
        disc = total_amt*.01
    else:
        disc = total_amt*0
    return disc


def apply_tax(total_amt):
    if total_amt>=50000:
        tax = total_amt*.05
    elif total_amt >= 25000:
        tax = total_amt*.025
    elif total_amt >= 10000:
        tax = total_amt*.001
    else:
        tax = total_amt*0
    return tax