menu = {
    'pizza': 50,
    'salad': 30,
    'burger': 100,
    'pop corn': 150,
    'chicken puff': 40
}

print('Welcome to our Coders Cafe')
print('pizza:50\nsalad:30\nburger:100\npop corn:150\nchicken puff:40')

order_total = 0

order_item = input('Enter your item: ')

if order_item in menu:
    order_total += menu[order_item]

    order = input('Do you want anything else (Yes/No): ')

    while order == 'Yes' :
        order_item2 = input('Enter your next item: ')

        if order_item2 in menu:
            order_total += menu[order_item2]
            print(f'Your current order value is {order_total}')
        else:
            print('You entered a wrong item')

        order = input('Do you want anything else (Yes/No): ')

    print(f'Your total order value is {order_total}')

else:
    print('You entered a wrong item')