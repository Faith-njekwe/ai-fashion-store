from store.models import MenProduct, WomenProduct, ChildrenProduct, Accessory

# Run this script to populate your database with sample data
# python manage.py shell < sample_data.py

from django.db import transaction

with transaction.atomic():
    # Women's clothing
    womens_products = [
        {'name': 'Red Floral Dress', 'description': 'Beautiful red floral summer dress perfect for any occasion', 'price': 89.99, 'size': 'M', 'color': 'Red', 'image': 'https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?w=400&h=400&fit=crop'},
        {'name': 'Black Elegant Dress', 'description': 'Classic black evening dress with sophisticated design', 'price': 129.99, 'size': 'L', 'color': 'Black', 'image': 'https://images.unsplash.com/photo-1566479179817-82e7f7e62b0e?w=400&h=400&fit=crop'},
        {'name': 'Blue Denim Jeans', 'description': 'Comfortable high-waisted blue denim jeans', 'price': 69.99, 'size': 'M', 'color': 'Blue', 'image': 'https://images.unsplash.com/photo-1582418702059-97ebafb35d09?w=400&h=400&fit=crop'},
        {'name': 'White Cotton Blouse', 'description': 'Crisp white cotton blouse perfect for work or casual wear', 'price': 45.99, 'size': 'S', 'color': 'White', 'image': 'https://images.unsplash.com/photo-1551218372-a8789b81b253?w=400&h=400&fit=crop'},
        {'name': 'Pink Hoodie', 'description': 'Cozy pink pullover hoodie with soft fleece lining', 'price': 55.99, 'size': 'M', 'color': 'Pink', 'image': 'https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=400&h=400&fit=crop'},
        {'name': 'Black Leggings', 'description': 'High-performance black yoga leggings with moisture-wicking fabric', 'price': 39.99, 'size': 'M', 'color': 'Black', 'image': 'https://images.unsplash.com/photo-1506629905607-41e4901dddc1?w=400&h=400&fit=crop'},
        {'name': 'Navy Blue Trousers', 'description': 'Professional navy blue tailored trousers', 'price': 79.99, 'size': 'L', 'color': 'Navy Blue', 'image': 'https://images.unsplash.com/photo-1584464491033-06628f3a6b7b?w=400&h=400&fit=crop'},
        {'name': 'Grey Cardigan', 'description': 'Soft grey knit cardigan perfect for layering', 'price': 65.99, 'size': 'M', 'color': 'Grey', 'image': 'https://images.unsplash.com/photo-1551698618-1dfe5d97d256?w=400&h=400&fit=crop'},
        {'name': 'Green Midi Skirt', 'description': 'Elegant green midi skirt with pleated design', 'price': 54.99, 'size': 'S', 'color': 'Green', 'image': 'https://images.unsplash.com/photo-1583496661160-fb5886a13c7e?w=400&h=400&fit=crop'},
        {'name': 'Purple Sweater', 'description': 'Warm purple wool sweater for cool weather', 'price': 72.99, 'size': 'L', 'color': 'Purple', 'image': 'https://images.unsplash.com/photo-1576871337632-b9aef4c17ab9?w=400&h=400&fit=crop'},
        {'name': 'Yellow Tank Top', 'description': 'Bright yellow cotton tank top for summer', 'price': 25.99, 'size': 'S', 'color': 'Yellow', 'image': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400&h=400&fit=crop'},
        {'name': 'Burgundy Blazer', 'description': 'Sophisticated burgundy blazer for professional wear', 'price': 119.99, 'size': 'M', 'color': 'Burgundy', 'image': 'https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?w=400&h=400&fit=crop'},
        {'name': 'Red Knit Cardigan', 'description': 'Cozy red knit cardigan with button-up front', 'price': 58.99, 'size': 'M', 'color': 'Red', 'image': 'https://images.unsplash.com/photo-1583000035123-56e8b87040f5?w=400&h=400&fit=crop'},
        {'name': 'Black Ankle Boots', 'description': 'Stylish black ankle boots with side zipper', 'price': 99.99, 'size': '8', 'color': 'Black', 'image': 'https://images.unsplash.com/photo-1519741497674-611481863552?w=400&h=400&fit=crop'},
        {'name': 'Nude High Heels', 'description': 'Elegant nude high-heeled pumps perfect for formal events', 'price': 89.99, 'size': '7', 'color': 'Nude', 'image': 'https://images.unsplash.com/photo-1562183241-b937e95585b6?w=400&h=400&fit=crop'},
        {'name': 'White Nike Sneakers', 'description': 'Comfortable white Nike sneakers for everyday wear', 'price': 74.99, 'size': '8', 'color': 'White', 'image': 'https://images.unsplash.com/photo-1600180758895-17a4e14d80db?w=400&h=400&fit=crop'},
        {'name': 'Casual Striped Tee', 'description': 'Soft cotton casual striped t-shirt in neutral tones', 'price': 27.99, 'size': 'M', 'color': 'White/Beige', 'image': 'https://images.unsplash.com/photo-1603252109360-909f3a6146f1?w=400&h=400&fit=crop'},
        {'name': 'White Wrap Blouse', 'description': 'Chic white wrap blouse with tie waist', 'price': 49.99, 'size': 'S', 'color': 'White', 'image': 'https://images.unsplash.com/photo-1570211776086-6f011b3f81aa?w=400&h=400&fit=crop'},
        {'name': 'Pink Satin Evening Dress', 'description': 'Elegant pink satin evening dress for special occasions', 'price': 134.99, 'size': 'L', 'color': 'Pink', 'image': 'https://images.unsplash.com/photo-1551024601-bec78aea704b?w=400&h=400&fit=crop'},
        {'name': 'Multi-coloured Sundress', 'description': 'Light and breezy multi-coloured sundress perfect for warm weather', 'price': 30.99, 'size': 'M', 'color': 'Multi-coloured', 'image': 'https://images.unsplash.com/photo-1520975922071-a28b2e48d04c?w=400&h=400&fit=crop'},
        {'name': 'Black Party Dress', 'description': 'Chic black party dress with fitted silhouette', 'price': 49.99, 'size': 'M', 'color': 'Black', 'image': 'https://images.unsplash.com/photo-1587831990711-23ca6441447b?w=400&h=400&fit=crop'},
        {'name': 'Beige Knit Top', 'description': 'Casual beige knit top with relaxed fit', 'price': 34.99, 'size': 'S', 'color': 'Beige', 'image': 'https://images.unsplash.com/photo-1584093722681-9b3aef9c58e7?w=400&h=400&fit=crop'},
        {'name': 'Luxury Wool Coat', 'description': 'Premium long wool coat with cashmere blend, perfect for winter elegance', 'price': 349.99, 'size': 'M', 'color': 'Camel', 'image': 'https://images.unsplash.com/photo-1558769132-92b99e1e5e2f?w=400&h=400&fit=crop'},
        {'name': 'Casual Rain Coat', 'description': 'Lightweight waterproof rain coat, ideal for everyday use', 'price': 20.99, 'size': 'L', 'color': 'Navy', 'image': 'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?w=400&h=400&fit=crop'}
    ]

    for product_data in womens_products:
        product, created = WomenProduct.objects.get_or_create(
            name=product_data['name'],
            defaults={
                'description': product_data['description'],
                'price': product_data['price'],
                'size': product_data['size'],
                'color': product_data['color'],
                'image': product_data['image']
            }
        )
        if not created and not product.image:
            # Add image to existing product if it doesn't have one
            product.image = product_data['image']
            product.save()
        if created:
            print(f"Created women's product: {product.name}")

    # Men's clothing
    mens_products = [
        {'name': 'Blue Denim Jacket', 'description': 'Classic blue denim jacket with vintage wash', 'price': 89.99, 'size': 'L', 'color': 'Blue', 'image': 'https://images.unsplash.com/photo-1551418290-a80d0cd3b2e6?w=400&h=400&fit=crop'},
        {'name': 'Black Hoodie', 'description': 'Comfortable black pullover hoodie with kangaroo pocket', 'price': 59.99, 'size': 'M', 'color': 'Black', 'image': 'https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=400&h=400&fit=crop'},
        {'name': 'White Polo Shirt', 'description': 'Classic white cotton polo shirt with collar', 'price': 35.99, 'size': 'L', 'color': 'White', 'image': 'https://images.unsplash.com/photo-1586790170083-2f9ceadc732d?w=400&h=400&fit=crop'},
        {'name': 'Grey Sweatpants', 'description': 'Cozy grey cotton sweatpants for lounging', 'price': 42.99, 'size': 'M', 'color': 'Grey', 'image': 'https://images.unsplash.com/photo-1506629905607-41e4901dddc1?w=400&h=400&fit=crop'},
        {'name': 'Navy Chinos', 'description': 'Smart casual navy chino trousers', 'price': 67.99, 'size': 'L', 'color': 'Navy', 'image': 'https://images.unsplash.com/photo-1473966968600-fa801b869a1a?w=400&h=400&fit=crop'},
        {'name': 'Red Flannel Shirt', 'description': 'Warm red and black checkered flannel shirt', 'price': 49.99, 'size': 'M', 'color': 'Red', 'image': 'https://images.unsplash.com/photo-1602810318383-e386cc2a3ccf?w=400&h=400&fit=crop'},
        {'name': 'Green Cargo Pants', 'description': 'Practical green cargo pants with multiple pockets', 'price': 74.99, 'size': 'L', 'color': 'Green', 'image': 'https://images.unsplash.com/photo-1584464491033-06628f3a6b7b?w=400&h=400&fit=crop'},
        {'name': 'Black Jeans', 'description': 'Slim fit black denim jeans', 'price': 79.99, 'size': 'M', 'color': 'Black', 'image': 'https://images.unsplash.com/photo-1582418702059-97ebafb35d09?w=400&h=400&fit=crop'},
        {'name': 'Blue T-Shirt', 'description': 'Basic blue cotton crew neck t-shirt', 'price': 19.99, 'size': 'L', 'color': 'Blue', 'image': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400&h=400&fit=crop'},
        {'name': 'Brown Leather Jacket', 'description': 'Genuine brown leather motorcycle jacket', 'price': 199.99, 'size': 'M', 'color': 'Brown', 'image': 'https://images.unsplash.com/photo-1551698618-1dfe5d97d256?w=400&h=400&fit=crop'},
        {'name': 'Orange Athletic Shorts', 'description': 'Breathable orange athletic shorts for sports', 'price': 29.99, 'size': 'M', 'color': 'Orange', 'image': 'https://images.unsplash.com/photo-1591195853828-11db59a44f6b?w=400&h=400&fit=crop'},
        {'name': 'Purple Track Jacket', 'description': 'Sporty purple track jacket with zip closure', 'price': 64.99, 'size': 'L', 'color': 'Purple', 'image': 'https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=400&h=400&fit=crop'},
        {'name': 'Black Running Shorts', 'description': 'Lightweight black running shorts with moisture-wicking fabric', 'price': 27.99, 'size': 'M', 'color': 'Black', 'image': 'https://images.unsplash.com/photo-1584466977773-3b0b0d5a76b1?w=400&h=400&fit=crop'},
        {'name': 'White Soccer Jersey', 'description': 'Breathable white soccer jersey with modern fit', 'price': 39.99, 'size': 'L', 'color': 'White', 'image': 'https://images.unsplash.com/photo-1625842397375-34e723a15f12?w=400&h=400&fit=crop'},
        {'name': 'Navy Half-Zip Pullover', 'description': 'Comfortable navy half-zip pullover for layering', 'price': 54.99, 'size': 'L', 'color': 'Navy', 'image': 'https://images.unsplash.com/photo-1552346154-21d32810aba9?w=400&h=400&fit=crop'},
        {'name': 'Grey Lightweight Hoodie', 'description': 'Casual grey lightweight hoodie with front pocket', 'price': 44.99, 'size': 'M', 'color': 'Grey', 'image': 'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?w=400&h=400&fit=crop'},
        {'name': 'Black Puffer Coat', 'description': 'Warm black puffer coat with insulated padding for winter', 'price': 119.99, 'size': 'XL', 'color': 'Black', 'image': 'https://images.unsplash.com/photo-1586868149466-0a52f0d0e01b?w=400&h=400&fit=crop'},
        {'name': 'Classic White Sneakers', 'description': 'Versatile and stylish white sneakers for everyday wear', 'price': 69.99, 'size': '10', 'color': 'White', 'image': 'https://images.unsplash.com/photo-1600180758895-17a4e14d80db?w=400&h=400&fit=crop'},
        {'name': 'Green Graphic Tee', 'description': 'Casual green graphic t-shirt with soft cotton fabric', 'price': 24.99, 'size': 'M', 'color': 'Green', 'image': 'https://images.unsplash.com/photo-1618354691567-6d24d5e1e8b7?w=400&h=400&fit=crop'},
        {'name': 'Blue Training Jersey', 'description': 'Performance blue training jersey designed for comfort and mobility', 'price': 34.99, 'size': 'L', 'color': 'Blue', 'image': 'https://images.unsplash.com/photo-1606813907290-27b52d52e3a0?w=400&h=400&fit=crop'}
    ]

    for product_data in mens_products:
        product, created = MenProduct.objects.get_or_create(
            name=product_data['name'],
            defaults={
                'description': product_data['description'],
                'price': product_data['price'],
                'size': product_data['size'],
                'color': product_data['color'],
                'image': product_data['image']
            }
        )
        if not created and not product.image:
            product.image = product_data['image']
            product.save()
        if created:
            print(f"Created men's product: {product.name}")

    # Kids' clothing
    kids_products = [
        {'name': 'Rainbow Unicorn Dress', 'description': 'Colorful unicorn-themed dress for little girls', 'price': 34.99, 'size': 'S', 'color': 'Multicolor', 'image': 'https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?w=400&h=400&fit=crop'},
        {'name': 'Blue Dinosaur T-Shirt', 'description': 'Fun blue t-shirt with dinosaur print', 'price': 16.99, 'size': 'M', 'color': 'Blue', 'image': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400&h=400&fit=crop'},
        {'name': 'Pink Tutu Skirt', 'description': 'Adorable pink tulle tutu skirt', 'price': 22.99, 'size': 'S', 'color': 'Pink', 'image': 'https://images.unsplash.com/photo-1583496661160-fb5886a13c7e?w=400&h=400&fit=crop'},
        {'name': 'Green Cargo Shorts', 'description': 'Practical green cargo shorts for boys', 'price': 24.99, 'size': 'M', 'color': 'Green', 'image': 'https://images.unsplash.com/photo-1591195853828-11db59a44f6b?w=400&h=400&fit=crop'},
        {'name': 'Yellow Raincoat', 'description': 'Bright yellow waterproof raincoat', 'price': 39.99, 'size': 'L', 'color': 'Yellow', 'image': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=400&h=400&fit=crop'},
        {'name': 'Red Superhero Hoodie', 'description': 'Cool red hoodie with superhero design', 'price': 32.99, 'size': 'M', 'color': 'Red', 'image': 'https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=400&h=400&fit=crop'},
        {'name': 'Purple Leggings', 'description': 'Stretchy purple leggings for active kids', 'price': 18.99, 'size': 'S', 'color': 'Purple', 'image': 'https://images.unsplash.com/photo-1506629905607-41e4901dddc1?w=400&h=400&fit=crop'},
        {'name': 'White School Shirt', 'description': 'Classic white button-up shirt for school', 'price': 26.99, 'size': 'M', 'color': 'White', 'image': 'https://images.unsplash.com/photo-1586790170083-2f9ceadc732d?w=400&h=400&fit=crop'},
        {'name': 'Black Jeans', 'description': 'Durable black denim jeans for kids', 'price': 34.99, 'size': 'L', 'color': 'Black', 'image': 'https://images.unsplash.com/photo-1582418702059-97ebafb35d09?w=400&h=400&fit=crop'},
        {'name': 'Orange Sports Jersey', 'description': 'Breathable orange sports jersey', 'price': 28.99, 'size': 'M', 'color': 'Orange', 'image': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400&h=400&fit=crop'},
        {'name': 'Grey Sweatshirt', 'description': 'Cozy grey pullover sweatshirt', 'price': 31.99, 'size': 'L', 'color': 'Grey', 'image': 'https://images.unsplash.com/photo-1576871337632-b9aef4c17ab9?w=400&h=400&fit=crop'},
        {'name': 'Navy School Trousers', 'description': 'Formal navy trousers for school uniform', 'price': 29.99, 'size': 'M', 'color': 'Navy', 'image': 'https://images.unsplash.com/photo-1584464491033-06628f3a6b7b?w=400&h=400&fit=crop'},
        {'name': 'Hello Kitty Sneakers', 'description': 'Adorable pink Hello Kitty sneakers for girls', 'price': 44.99, 'size': 'M', 'color': 'Pink', 'image': 'https://images.unsplash.com/photo-1606813907290-27b52d52e3a0?w=400&h=400&fit=crop'},
        {'name': 'Adidas Kids Runners', 'description': 'Comfortable Adidas running shoes for active kids', 'price': 59.99, 'size': 'M', 'color': 'White/Blue', 'image': 'https://images.unsplash.com/photo-1600185365926-3cbd2e4ed9c8?w=400&h=400&fit=crop'},
        {'name': 'Cartoon Animal Rain Boots', 'description': 'Waterproof kids’ rain boots with fun animal prints', 'price': 20.00, 'size': 'S', 'color': 'Multicolor', 'image': 'https://images.unsplash.com/photo-1586864388360-089b00c918af?w=400&h=400&fit=crop'},
        {'name': 'Superhero Backpack', 'description': 'Durable superhero-themed backpack with multiple compartments', 'price': 35.99, 'size': 'One Size', 'color': 'Red/Blue', 'image': 'https://images.unsplash.com/photo-1612281945912-7a1b2e33b36f?w=400&h=400&fit=crop'},
        {'name': 'Princess Tiara Set', 'description': 'Sparkly princess tiara and wand set for dress-up play', 'price': 9.99, 'size': 'One Size', 'color': 'Silver/Pink', 'image': 'https://images.unsplash.com/photo-1519681393784-d120267933ba?w=400&h=400&fit=crop'}
    ]

    for product_data in kids_products:
        product, created = ChildrenProduct.objects.get_or_create(
            name=product_data['name'],
            defaults={
                'description': product_data['description'],
                'price': product_data['price'],
                'size': product_data['size'],
                'color': product_data['color'],
                'image': product_data['image']
            }
        )
        if not created and not product.image:
            product.image = product_data['image']
            product.save()
        if created:
            print(f"Created kids' product: {product.name}")

    # Accessories
    accessories_data = [
        {'name': 'Gold Chain Necklace', 'description': 'Elegant 18k gold plated chain necklace', 'price': 79.99, 'accessory_type': 'jewelry', 'color': 'Gold', 'material': 'Gold Plated', 'image': 'https://images.unsplash.com/photo-1515562141207-7a88fb7ce338?w=400&h=400&fit=crop'},
        {'name': 'Black Leather Handbag', 'description': 'Stylish black leather handbag with multiple compartments', 'price': 129.99, 'accessory_type': 'bags', 'color': 'Black', 'material': 'Leather', 'image': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400&h=400&fit=crop'},
        {'name': 'Blue Baseball Cap', 'description': 'Casual blue cotton baseball cap with adjustable strap', 'price': 24.99, 'accessory_type': 'hats', 'color': 'Blue', 'material': 'Cotton', 'image': 'https://images.unsplash.com/photo-1588850561407-ed78c282e89b?w=400&h=400&fit=crop'},
        {'name': 'Red Silk Scarf', 'description': 'Luxurious red silk scarf with floral pattern', 'price': 65.99, 'accessory_type': 'scarves', 'color': 'Red', 'material': 'Silk', 'image': 'https://images.unsplash.com/photo-1584464491033-06628f3a6b7b?w=400&h=400&fit=crop'},
        {'name': 'Brown Leather Belt', 'description': 'Classic brown leather belt with metal buckle', 'price': 45.99, 'accessory_type': 'belts', 'color': 'Brown', 'material': 'Leather', 'image': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400&h=400&fit=crop'},
        {'name': 'Black Sunglasses', 'description': 'Trendy black frame sunglasses with UV protection', 'price': 89.99, 'accessory_type': 'sunglasses', 'color': 'Black', 'material': 'Plastic', 'image': 'https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=400&h=400&fit=crop'},
        {'name': 'Silver Watch', 'description': 'Elegant silver stainless steel watch', 'price': 199.99, 'accessory_type': 'watches', 'color': 'Silver', 'material': 'Stainless Steel', 'image': 'https://images.unsplash.com/photo-1524592094714-0f0654e20314?w=400&h=400&fit=crop'},
        {'name': 'White Pearl Earrings', 'description': 'Classic white pearl stud earrings', 'price': 54.99, 'accessory_type': 'jewelry', 'color': 'White', 'material': 'Pearl', 'image': 'https://images.unsplash.com/photo-1515562141207-7a88fb7ce338?w=400&h=400&fit=crop'},
        {'name': 'Green Canvas Backpack', 'description': 'Durable green canvas backpack perfect for school or travel', 'price': 67.99, 'accessory_type': 'bags', 'color': 'Green', 'material': 'Canvas', 'image': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400&h=400&fit=crop'},
        {'name': 'Grey Beanie Hat', 'description': 'Warm grey knit beanie for cold weather', 'price': 19.99, 'accessory_type': 'hats', 'color': 'Grey', 'material': 'Wool', 'image': 'https://images.unsplash.com/photo-1588850561407-ed78c282e89b?w=400&h=400&fit=crop'},
        {'name': 'Purple Cashmere Scarf', 'description': 'Soft purple cashmere scarf for winter', 'price': 89.99, 'accessory_type': 'scarves', 'color': 'Purple', 'material': 'Cashmere', 'image': 'https://images.unsplash.com/photo-1584464491033-06628f3a6b7b?w=400&h=400&fit=crop'},
        {'name': 'Black Fabric Belt', 'description': 'Adjustable black fabric belt with D-ring closure', 'price': 29.99, 'accessory_type': 'belts', 'color': 'Black', 'material': 'Fabric', 'image': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400&h=400&fit=crop'},
        {'name': 'Blue Umbrella', 'description': 'Compact and durable blue umbrella with windproof design', 'price': 12.99, 'accessory_type': 'umbrellas', 'color': 'Blue', 'material': 'Polyester', 'image': 'https://images.unsplash.com/photo-1600185365926-3cbd2e4ed9c8?w=400&h=400&fit=crop'},
        {'name': 'Dinosaur Umbrella', 'description': 'Fun kids umbrella featuring colorful dinosaur prints', 'price': 6.99, 'accessory_type': 'umbrellas', 'color': 'Multicolor', 'material': 'Polyester', 'image': 'https://images.unsplash.com/photo-1612281945912-7a1b2e33b36f?w=400&h=400&fit=crop'},
        {'name': 'Gold Earrings', 'description': 'Elegant 14k gold hoop earrings', 'price': 120.00, 'accessory_type': 'jewelry', 'color': 'Gold', 'material': 'Gold', 'image': 'https://images.unsplash.com/photo-1515562141207-7a88fb7ce338?w=400&h=400&fit=crop'},
        {'name': 'Silver Earrings', 'description': 'Stylish sterling silver drop earrings', 'price': 89.00, 'accessory_type': 'jewelry', 'color': 'Silver', 'material': 'Sterling Silver', 'image': 'https://images.unsplash.com/photo-1515562141207-7a88fb7ce338?w=400&h=400&fit=crop'},
        {'name': 'Pandora Bracelet', 'description': 'Charm bracelet by Pandora with customizable beads', 'price': 150.00, 'accessory_type': 'jewelry', 'color': 'Silver', 'material': 'Sterling Silver', 'image': 'https://images.unsplash.com/photo-1601924582975-7e92f9d17e2f?w=400&h=400&fit=crop'},
        {'name': 'Rolex Watch', 'description': 'Luxury Rolex watch with stainless steel case and automatic movement', 'price': 12000.00, 'accessory_type': 'watches', 'color': 'Silver', 'material': 'Stainless Steel', 'image': 'https://images.unsplash.com/photo-1524592094714-0f0654e20314?w=400&h=400&fit=crop'},
        {'name': 'Silver Heart Necklace', 'description': 'Delicate sterling silver necklace with heart pendant', 'price': 95.00, 'accessory_type': 'jewelry', 'color': 'Silver', 'material': 'Sterling Silver', 'image': 'https://images.unsplash.com/photo-1519681393784-d120267933ba?w=400&h=400&fit=crop'},
        {'name': 'Blue Light Glasses', 'description': 'Modern blue light blocking glasses with clear frames', 'price': 19.99, 'accessory_type': 'glasses', 'color': 'Clear', 'material': 'Plastic', 'image': 'https://images.unsplash.com/photo-1575980203819-8c14e4e3e5f1?w=400&h=400&fit=crop'},
        {'name': 'Brown Handbag', 'description': 'Compact and stylish brown faux leather handbag, perfect for everyday use', 'price': 39.99, 'accessory_type': 'bags', 'color': 'Brown', 'material': 'Faux Leather', 'image': 'https://images.unsplash.com/photo-1618354691550-6b6b4cfe5d41?w=400&h=400&fit=crop'},
        {'name': 'Budget-Friendly Sunglasses', 'description': 'Lightweight black frame sunglasses with UV400 protection', 'price': 14.99, 'accessory_type': 'sunglasses', 'color': 'Black', 'material': 'Plastic', 'image': 'https://images.unsplash.com/photo-1518552781623-fc2fdf9f1b8b?w=400&h=400&fit=crop'},
        {'name': 'Classic Bifold Wallet', 'description': 'Affordable brown faux leather bifold wallet with multiple card slots', 'price': 19.99, 'accessory_type': 'wallets', 'color': 'Brown', 'material': 'Faux Leather', 'image': 'https://images.unsplash.com/photo-1618354691550-6b6b4cfe5d41?w=400&h=400&fit=crop'},
        {'name': 'Casual Black Cap', 'description': 'Cool black cap with adjustable strap', 'price': 12.99, 'accessory_type': 'hats', 'color': 'Black', 'material': 'Denim', 'image': 'https://images.unsplash.com/photo-1503342217505-b0a15ec3261c?w=400&h=400&fit=crop'}
    ]

    for accessory_data in accessories_data:
        accessory, created = Accessory.objects.get_or_create(
            name=accessory_data['name'],
            defaults={
                'description': accessory_data['description'],
                'price': accessory_data['price'],
                'accessory_type': accessory_data['accessory_type'],
                'color': accessory_data['color'],
                'material': accessory_data['material'],
                'image': accessory_data['image']
            }
        )
        if not created and not accessory.image:
            accessory.image = accessory_data['image']
            accessory.save()
        if created:
            print(f"Created accessory: {accessory.name}")

print("Sample data creation completed!")
