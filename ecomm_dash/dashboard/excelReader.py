import csv
from .models import *

def handleExcelUpload(file_path):
    try:
        with open(file_path,"r") as file:
            reader = csv.DictReader(file)
            #print(reader.fieldnames)
           
            for row in reader:
                try:
                    product_id = row['ProductID']
                    product_name = row['ProductName']
                    category_name = row['Category']
                    customer_id = row['CustomerID']
                    customer_name = row['CustomerName']
                    contact_email = row['Contact Email']
                    phone_number = row['Phone Number']
                    order_id = row['OrderiD']
                    quantity_sold = row['Quantity Sold']
                    selling_price = row['Selling Price']
                    delivery_status = row['Delivery Status']
                    platform_name = row['Platform']

                    platform,_ = Platform.objects.get_or_create(platform_name = platform_name)
                    category,_= Category.objects.get_or_create(name=category_name)
                    product,_ = Product.objects.get_or_create(
                                        product_id=product_id,
                                        product_name=product_name,
                                        category=category
                                        )
                    customer,_ = Customer.objects.get_or_create(
                                        customer_id = customer_id,
                                        customer_name =   customer_name,
                                        contact_email =   contact_email,
                                        phone_number =phone_number
                                        )
                    data ={
                        
                        "order_id": order_id,
                        "product": product,
                        "customer": customer,
                        "quantity_sold": quantity_sold,
                        "selling_price": selling_price,
                        "delivery_status": delivery_status,
                    }
                    Order.objects.get_or_create(**data)
                except Exception as e:
                    print(e)

                
    except Exception as e:
        print(e)