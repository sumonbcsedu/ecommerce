from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from products.models import Category, Product
from faker import Faker
import random


class Command(BaseCommand):
    help = 'Populate the database with sample product data'

    def handle(self, *args, **options):
        fake = Faker()
        
        self.stdout.write('Creating sample data...')

        # Create categories
        categories_data = [
            
        ]

        categories = []
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults={'name': cat_data['name'], 'description': fake.text()}
            )
            categories.append(cat)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created category: {cat.name}'))

        # Create products
        products_data = [
            # হাতে তৈরি গহনা (Handmade Jewelry)
            {'name': 'স্বর্ণ নেকলেস', 'category': 'মালা(Necklace )'},
            {'name': 'চাঁদির ঝুমকা', 'category': 'মালা(Necklace )'},
            {'name': 'পাথরের আংটি', 'category': 'ব্রেসলেট(Bracelete)'},
            {'name': 'মুক্তার ব্রেসলেট', 'category': 'ব্রেসলেট(Bracelete)'},
            {'name': 'পিতলের কান্ঠি', 'category': 'মালা(Necklace )'},
            {'name': 'রুদ্রাক্ষের মালা', 'category': 'মালা(Necklace )'},
            {'name': 'রঙিন পুঁতির নেকলেস', 'category': 'মালা(Necklace )'},
            {'name': 'হাতে খোদাই করা লকেট', 'category': 'মালা(Necklace )'},
            # ব্যাগ (ব্যাগ (Bag))
            {'name': 'হাতের কাজের ব্যাগ', 'category': 'ব্যাগ (Bag)'},
            {'name': 'কাঁধের কারুশিল্প ব্যাগ', 'category': 'ব্যাগ (Bag)'},
            {'name': 'পিঠে বহনের ব্যাগ', 'category': 'ব্যাগ (Bag)'},
            {'name': 'রঙিন তাঁতের ব্যাগ', 'category': 'ব্যাগ (Bag)'},
            {'name': 'জুট থেকে তৈরি ব্যাগ', 'category': 'ব্যাগ (Bag)'},
            {'name': 'পুঁতির কাজের ছোট ব্যাগ', 'category': 'ব্যাগ (Bag)'},
            # ফুলের তোড়া (ফুলের তোড়া(Bouquets))
            {'name': 'গোলাপের তোড়া', 'category': 'ফুলের তোড়া(Bouquets)'},
            {'name': 'সূর্যমুখীর তোড়া', 'category': 'ফুলের তোড়া(Bouquets)'},
            {'name': 'মিশ্র ফুলের তোড়া', 'category': 'ফুলের তোড়া(Bouquets)'},
            {'name': 'লিলির তোড়া', 'category': 'ফুলের তোড়া(Bouquets)'},
            {'name': 'গেন্দার তোড়া', 'category': 'ফুলের তোড়া(Bouquets)'},
            {'name': 'অর্কিডের তোড়া', 'category': 'ফুলের তোড়া(Bouquets)'},
            {'name': 'বসন্তকালীন ফুলের সংগ্রহ', 'category': 'ফুলের তোড়া(Bouquets)'},
            # পোশাক (Clothing)
            
        ]

        for prod_data in products_data:
            category = next(c for c in categories if c.slug == prod_data['category'])
            
            # Set price ranges based on category
            if prod_data['category'] == 'vegetables':
                price = round(random.uniform(20, 150), 2)
                stock = random.randint(20, 200)
            elif prod_data['category'] == 'grocery':
                price = round(random.uniform(50, 500), 2)
                stock = random.randint(15, 150)
            elif prod_data['category'] == 'মালা(Necklace )':
                price = round(random.uniform(500, 2000), 2)
                stock = random.randint(5, 50)
            elif prod_data['category'] == 'ব্যাগ (Bag)':
                price = round(random.uniform(800, 3000), 2)
                stock = random.randint(5, 50)
            elif prod_data['category'] == 'ফুলের তোড়া(Bouquets)':
                price = round(random.uniform(600, 2500), 2)
                stock = random.randint(10, 100)
            else:
                price = round(random.uniform(300, 1500), 2)
                stock = random.randint(5, 100)
            
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                defaults={
                    'description': fake.text(max_nb_chars=500),
                    'category': category,
                    'price': price,
                    'stock': stock,
                    'slug': prod_data['name'].lower().replace(' ', '-').replace('(', '').replace(')', ''),
                    'status': 'active',
                    'rating': round(random.uniform(3, 5), 1),
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created product: {product.name}'))

        self.stdout.write(self.style.SUCCESS('✓ Sample data created successfully!'))
