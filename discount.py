

def calculate_discount(price, discount_percent):
  if discount_percent >= 20:
    discount_amount = (discount_percent / 100)*price
    final_price = price - discount_amount
    return final_price
  else:
    return price

original_price = float(input("Enter the original price:"))
discount = float(input("Enter discount percentage:"))

final_price = calculate_discount(original_price, discount)
print("Final price:",final_price)  
  
