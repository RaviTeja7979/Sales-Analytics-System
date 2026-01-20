with open('sales_data.txt','r', encoding="utf-8") as file:
    for key, value in file:
        print(key, ':', ' ', value )