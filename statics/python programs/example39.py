"""a small project for product management company"""


stock = {}  # main stock

menu = """  
    MENU
    press1 for Product Manager
    press2 for Customer
    press3 for exit
"""

status = True

while status:
    print(menu)
    choice = int(input("enter your role"))

    if choice == 1:
        print("welcome to product management department")

        product_manager_menu = """
            MENU
            1 ADD PRODUCT
            2 VIEW PRODUCT
            3 DELETE PRODUCT
            4 EXIT
        """

        manager_flag = True

        while manager_flag:
            sub_dict = {}  # detailed dictionary
            print(product_manager_menu)

            manager_choice = int(input("enter your choice:"))

            if manager_choice == 1:
                product_name = input("enter product name")
                qty = int(input("enter product quantity"))
                price = int(input("enter price"))

                if product_name in stock.keys():
                    sub_dict["price"] = price
                else:
                    sub_dict["qty"] = qty
                    sub_dict["price"] = price
                    stock[product_name] = sub_dict
                    print(stock)

            elif manager_choice == 2:
                print("view product")
                print("product name \t\t QTY. \t\t PRICE")

                for k in stock.keys():
                    print(f"{k} no of boxes qty. \t\t price")

                for k in stock.keys():
                    print(f"{k} no. of boxes qty, {stock[k]['qty']} per box price: rs{stock[k]['price']}")

            elif manager_choice == 3:
                product_name = input("enter product name which you want to remove:")

                if product_name in stock.keys():
                    stock.pop(product_name)

            elif manager_choice == 4:
                manager_flag = False

    elif choice == 2:
        pass

    elif choice == 3:
        status = False

    else:
        print("invalid input")
