from django.core.management.base import BaseCommand
from products.models import Product
import random

class Command(BaseCommand):
    help = 'Populate database with demo products'

    def handle(self, *args, **options):
        # Women's products
        women_products = [
            {
                'name': 'Elegant Summer Dress',
                'sku': 'WOM-DRESS-001',
                'description': 'A beautiful summer dress perfect for any occasion. Made with high-quality cotton blend for comfort and style.',
                'price': 89.99,
                'category': 'women',
                'stock_quantity': 25
            },
            {
                'name': 'Classic Blouse',
                'sku': 'WOM-BLOUSE-002',
                'description': 'A timeless blouse that goes with everything. Professional yet stylish design.',
                'price': 45.99,
                'category': 'women',
                'stock_quantity': 30
            },
            {
                'name': 'Skinny Jeans',
                'sku': 'WOM-JEANS-003',
                'description': 'Comfortable and stylish skinny jeans with stretch fabric for the perfect fit.',
                'price': 65.99,
                'category': 'women',
                'stock_quantity': 40
            },
            {
                'name': 'Cardigan Sweater',
                'sku': 'WOM-SWEATER-004',
                'description': 'Soft and warm cardigan perfect for layering. Available in multiple colors.',
                'price': 55.99,
                'category': 'women',
                'stock_quantity': 20
            },
            {
                'name': 'Maxi Skirt',
                'sku': 'WOM-SKIRT-005',
                'description': 'Elegant maxi skirt with floral pattern. Perfect for summer events.',
                'price': 75.99,
                'category': 'women',
                'stock_quantity': 15
            },
            {
                'name': 'Denim Jacket',
                'sku': 'WOM-JACKET-006',
                'description': 'Classic denim jacket with modern fit. Versatile for any season.',
                'price': 85.99,
                'category': 'women',
                'stock_quantity': 35
            },
            {
                'name': 'Pencil Skirt',
                'sku': 'WOM-SKIRT-007',
                'description': 'Professional pencil skirt for office wear. Comfortable stretch fabric.',
                'price': 49.99,
                'category': 'women',
                'stock_quantity': 25
            },
            {
                'name': 'Tank Top',
                'sku': 'WOM-TOPS-008',
                'description': 'Comfortable tank top for casual wear. Made with breathable cotton.',
                'price': 19.99,
                'category': 'women',
                'stock_quantity': 50
            },
            {
                'name': 'Winter Coat',
                'sku': 'WOM-COAT-009',
                'description': 'Warm winter coat with faux fur trim. Perfect for cold weather.',
                'price': 120.99,
                'category': 'women',
                'stock_quantity': 10
            },
            {
                'name': 'Evening Gown',
                'sku': 'WOM-GOWN-010',
                'description': 'Stunning evening gown for special occasions. Elegant design with sequin details.',
                'price': 200.99,
                'category': 'women',
                'stock_quantity': 5
            },
            {
                'name': 'Crop Top',
                'sku': 'WOM-TOPS-011',
                'description': 'Trendy crop top for summer fashion. Perfect for pairing with high-waisted bottoms.',
                'price': 29.99,
                'category': 'women',
                'stock_quantity': 30
            },
            {
                'name': 'Pleated Skirt',
                'sku': 'WOM-SKIRT-012',
                'description': 'Classic pleated skirt with schoolgirl charm. Versatile for various occasions.',
                'price': 39.99,
                'category': 'women',
                'stock_quantity': 20
            },
            {
                'name': 'Blazer Jacket',
                'sku': 'WOM-BLAZER-013',
                'description': 'Professional blazer for office wear. Structured fit with modern details.',
                'price': 95.99,
                'category': 'women',
                'stock_quantity': 15
            },
            {
                'name': 'Hoodie',
                'sku': 'WOM-HOODIE-014',
                'description': 'Comfortable hoodie for casual wear. Soft fleece lining for warmth.',
                'price': 45.99,
                'category': 'women',
                'stock_quantity': 40
            },
            {
                'name': 'Shorts',
                'sku': 'WOM-SHORTS-015',
                'description': 'Comfortable shorts for summer. High-waisted design with stretch fabric.',
                'price': 35.99,
                'category': 'women',
                'stock_quantity': 25
            },
            {
                'name': 'Turtleneck Sweater',
                'sku': 'WOM-SWEATER-016',
                'description': 'Warm turtleneck sweater for winter. Soft wool blend for comfort.',
                'price': 65.99,
                'category': 'women',
                'stock_quantity': 20
            },
            {
                'name': 'Midi Dress',
                'sku': 'WOM-DRESS-017',
                'description': 'Elegant midi dress for semi-formal occasions. Flattering fit with modern design.',
                'price': 85.99,
                'category': 'women',
                'stock_quantity': 15
            }
        ]

        # Men's products
        men_products = [
            {
                'name': 'Classic White Shirt',
                'sku': 'MEN-SHIRT-001',
                'description': 'Timeless white shirt perfect for any occasion. Made with premium cotton.',
                'price': 59.99,
                'category': 'men',
                'stock_quantity': 30
            },
            {
                'name': 'Slim Fit Jeans',
                'sku': 'MEN-JEANS-002',
                'description': 'Modern slim fit jeans with stretch comfort. Perfect for casual and smart casual wear.',
                'price': 75.99,
                'category': 'men',
                'stock_quantity': 35
            },
            {
                'name': 'Casual T-Shirt',
                'sku': 'MEN-TSHIRT-003',
                'description': 'Comfortable cotton t-shirt for everyday wear. Available in multiple colors.',
                'price': 25.99,
                'category': 'men',
                'stock_quantity': 50
            },
            {
                'name': 'Suit Jacket',
                'sku': 'MEN-SUIT-004',
                'description': 'Professional suit jacket for formal occasions. Tailored fit with modern design.',
                'price': 150.99,
                'category': 'men',
                'stock_quantity': 15
            },
            {
                'name': 'Hooded Sweatshirt',
                'sku': 'MEN-HOODIE-005',
                'description': 'Comfortable hooded sweatshirt for casual wear. Soft fleece lining.',
                'price': 55.99,
                'category': 'men',
                'stock_quantity': 40
            },
            {
                'name': 'Polo Shirt',
                'sku': 'MEN-POLO-006',
                'description': 'Classic polo shirt for smart casual wear. Breathable cotton pique fabric.',
                'price': 45.99,
                'category': 'men',
                'stock_quantity': 25
            },
            {
                'name': 'Chino Pants',
                'sku': 'MEN-CHINO-007',
                'description': 'Versatile chino pants for casual and office wear. Comfortable fit with stretch.',
                'price': 65.99,
                'category': 'men',
                'stock_quantity': 30
            },
            {
                'name': 'Winter Jacket',
                'sku': 'MEN-JACKET-008',
                'description': 'Warm winter jacket with insulation. Perfect for cold weather protection.',
                'price': 120.99,
                'category': 'men',
                'stock_quantity': 20
            },
            {
                'name': 'Dress Shirt',
                'sku': 'MEN-DRESS-009',
                'description': 'Professional dress shirt for formal occasions. Wrinkle-resistant fabric.',
                'price': 70.99,
                'category': 'men',
                'stock_quantity': 25
            },
            {
                'name': 'Cargo Shorts',
                'sku': 'MEN-SHORTS-010',
                'description': 'Comfortable cargo shorts with multiple pockets. Perfect for outdoor activities.',
                'price': 40.99,
                'category': 'men',
                'stock_quantity': 35
            },
            {
                'name': 'Sweater Vest',
                'sku': 'MEN-VEST-011',
                'description': 'Classic sweater vest for layering. Wool blend for warmth and comfort.',
                'price': 50.99,
                'category': 'men',
                'stock_quantity': 20
            },
            {
                'name': 'Denim Jacket',
                'sku': 'MEN-DENIM-012',
                'description': 'Timeless denim jacket for casual wear. Classic fit with modern details.',
                'price': 85.99,
                'category': 'men',
                'stock_quantity': 30
            },
            {
                'name': 'Track Pants',
                'sku': 'MEN-TRACK-013',
                'description': 'Comfortable track pants for athletic wear. Moisture-wicking fabric.',
                'price': 35.99,
                'category': 'men',
                'stock_quantity': 40
            },
            {
                'name': 'Blazer',
                'sku': 'MEN-BLAZER-014',
                'description': 'Smart blazer for semi-formal occasions. Structured fit with modern styling.',
                'price': 110.99,
                'category': 'men',
                'stock_quantity': 15
            },
            {
                'name': 'Henley Shirt',
                'sku': 'MEN-HENLEY-015',
                'description': 'Casual henley shirt with button placket. Soft cotton fabric for comfort.',
                'price': 35.99,
                'category': 'men',
                'stock_quantity': 25
            },
            {
                'name': 'Cargo Pants',
                'sku': 'MEN-CARGO-016',
                'description': 'Functional cargo pants with multiple pockets. Durable fabric for outdoor use.',
                'price': 60.99,
                'category': 'men',
                'stock_quantity': 20
            },
            {
                'name': 'Turtleneck Sweater',
                'sku': 'MEN-TURTLE-017',
                'description': 'Warm turtleneck sweater for winter. Wool blend for insulation.',
                'price': 75.99,
                'category': 'men',
                'stock_quantity': 15
            }
        ]

        # Children's products
        children_products = [
            {
                'name': 'Kids T-Shirt',
                'sku': 'KID-TSHIRT-001',
                'description': 'Comfortable cotton t-shirt for kids. Fun designs and bright colors.',
                'price': 15.99,
                'category': 'children',
                'stock_quantity': 40
            },
            {
                'name': 'Children\'s Jeans',
                'sku': 'KID-JEANS-002',
                'description': 'Durable jeans for active kids. Stretch fabric for comfort and movement.',
                'price': 35.99,
                'category': 'children',
                'stock_quantity': 30
            },
            {
                'name': 'Kids Dress',
                'sku': 'KID-DRESS-003',
                'description': 'Adorable dress for special occasions. Soft fabric with cute patterns.',
                'price': 45.99,
                'category': 'children',
                'stock_quantity': 25
            },
            {
                'name': 'Children\'s Sweater',
                'sku': 'KID-SWEATER-004',
                'description': 'Warm sweater for kids. Soft wool blend with fun designs.',
                'price': 30.99,
                'category': 'children',
                'stock_quantity': 35
            },
            {
                'name': 'Kids Shorts',
                'sku': 'KID-SHORTS-005',
                'description': 'Comfortable shorts for active kids. Lightweight fabric for summer.',
                'price': 20.99,
                'category': 'children',
                'stock_quantity': 45
            },
            {
                'name': 'Children\'s Jacket',
                'sku': 'KID-JACKET-006',
                'description': 'Warm jacket for kids. Water-resistant fabric with fun colors.',
                'price': 55.99,
                'category': 'children',
                'stock_quantity': 20
            },
            {
                'name': 'Kids Pajamas',
                'sku': 'KID-PAJAMA-007',
                'description': 'Comfortable pajamas for kids. Soft cotton with fun patterns.',
                'price': 25.99,
                'category': 'children',
                'stock_quantity': 30
            },
            {
                'name': 'Children\'s Shirt',
                'sku': 'KID-SHIRT-008',
                'description': 'Casual shirt for kids. Breathable cotton with button-up design.',
                'price': 22.99,
                'category': 'children',
                'stock_quantity': 35
            },
            {
                'name': 'Kids Skirt',
                'sku': 'KID-SKIRT-009',
                'description': 'Cute skirt for girls. Lightweight fabric with twirl-friendly design.',
                'price': 28.99,
                'category': 'children',
                'stock_quantity': 25
            },
            {
                'name': 'Children\'s Hoodie',
                'sku': 'KID-HOODIE-010',
                'description': 'Warm hoodie for kids. Soft fleece lining with fun graphics.',
                'price': 35.99,
                'category': 'children',
                'stock_quantity': 30
            },
            {
                'name': 'Kids Pants',
                'sku': 'KID-PANTS-011',
                'description': 'Comfortable pants for kids. Stretch fabric with adjustable waist.',
                'price': 32.99,
                'category': 'children',
                'stock_quantity': 40
            },
            {
                'name': 'Children\'s Blouse',
                'sku': 'KID-BLOUSE-012',
                'description': 'Pretty blouse for girls. Soft fabric with feminine details.',
                'price': 38.99,
                'category': 'children',
                'stock_quantity': 20
            },
            {
                'name': 'Kids Sweatshirt',
                'sku': 'KID-SWEAT-013',
                'description': 'Comfortable sweatshirt for kids. Soft cotton blend for everyday wear.',
                'price': 28.99,
                'category': 'children',
                'stock_quantity': 35
            },
            {
                'name': 'Children\'s Vest',
                'sku': 'KID-VEST-014',
                'description': 'Warm vest for kids. Lightweight insulation for layering.',
                'price': 42.99,
                'category': 'children',
                'stock_quantity': 25
            },
            {
                'name': 'Kids Romper',
                'sku': 'KID-ROMPER-015',
                'description': 'Adorable romper for toddlers. Easy to wear with snap closures.',
                'price': 35.99,
                'category': 'children',
                'stock_quantity': 30
            },
            {
                'name': 'Children\'s Cardigan',
                'sku': 'KID-CARDIGAN-016',
                'description': 'Soft cardigan for kids. Perfect for layering in cooler weather.',
                'price': 40.99,
                'category': 'children',
                'stock_quantity': 20
            }
        ]

        # Combine all products
        all_products = women_products + men_products + children_products

        # Create products
        created_count = 0
        for product_data in all_products:
            product, created = Product.objects.get_or_create(
                sku=product_data['sku'],
                defaults=product_data
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created product: {product.name}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} products')
        )