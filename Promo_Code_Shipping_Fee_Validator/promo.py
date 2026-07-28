#prompts user for their total order amount and promo code

def userinput1():
    promo_code = input("Promo code: ").strip().lower()
    return promo_code

#SHIPPING FEE CALCULATION fixed 50 pesos
def shippingfee():
    amount_to_pay = int(input("Total amount: "))
    shipping_fee = 50
    total = amount_to_pay + shipping_fee
    discount = shipping_fee - 2.5   
    luckyday = discount
    amount = amount_to_pay
    if amount_to_pay % 2 ==0: #if it is a even number automatically giving a 5% discount
        print(f"Lucky Day 5% off! discount: ₱{amount - luckyday}")
    else:
        return total
    return amount


#main output using the match conditional for set promo codes
def main():
    user1 = userinput1()
    total = shippingfee()
    shipping_fee = 50
    match user1:
        case "maiipitkangani" | "tanginalala" | "8080":
            print(f"Subtotal: ₱{total}, Shipping: {shipping_fee * 0.50} Thanks for shopping")
        case "freeship" | "freeshipping":
            print(f"Subtotal: ₱{total}, Shipping: {shipping_fee - 50} Thanks for shopping")
        case _:
            print(f"Total with shipping: ₱{total}, Thanks for shopping")

main()
