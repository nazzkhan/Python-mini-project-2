# define the menu of the resturantent
menu={
    "Pastha":100,
    "Pizza":20,
    "Burger":40,
    "Salad":60,
    "Coffee":100    
}
print(menu)

# greeting the customer
print("welcome to python our cafe!")
print("Pastha: 100\nPizza: 20\nBurger: 40\nSalad: 60\nCoffee:100")


order_total=0
#100+20=120 this will be stored in order_total variable 

item_1=input("enter the name of item u want to order:")
if item_1 in menu:
    order_total+=menu[item_1] # from the menu the user choses an item and it will be added to the order_total
    print(f"your item {item_1} is added to your oder")
else:
    print(f"sorry your  item {item_1} is not available in our menu")
    
    
    
another_order=input("do u want to add another item (yes/no):")
if another_order =="yes":
    item_2=input("enter the name of the second item u want to order:")
    if item_2 in menu:
        order_total+=menu[item_2]
        print(f"the another item {item_2} is added to your order") 
    else:
        print(f"sorry your item  {item_2} is not available in our menu")  
        
        
print(f"Tthe total ammount of ur order is:{order_total}")                 


