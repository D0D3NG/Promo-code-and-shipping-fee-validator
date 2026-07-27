#prompts user for their total order amount and promo code

def userinput1():
    promo_code = input("Promo code: ").strip()
    return promo_code

def shippingfee():
    amount_to_pay = int(input("Total amount: "))
    shipping_fee = 50
    total = amount_to_pay + shipping_fee
    luckyday = shipping_fee * 0.05

    if amount_to_pay % 2 ==0:
        print(f"Lucky Day 5% off! ₱{luckyday} total: ₱{total - luckyday}")
    else:
        return total - luckyday
    return total

def main():
    user1 = userinput1()
    total = shippingfee()
    match user1:
        case "maiipitkangani" | "tanginalala" | "8080":
            print(f"total: ₱{total * 0.5}, Thanks for shopping")
        case "freeship | freeshipping":
            print(f"Total: ₱{total / 1}, Thanks for shopping")
        case _:
            print(f"Total: ₱{total}, Thanks for shopping")

main()