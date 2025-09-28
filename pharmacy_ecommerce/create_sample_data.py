#!/usr/bin/env python
"""
Script to create sample data for the pharmacy e-commerce system.
Run this script to populate the database with sample categories and products.
"""

import os
import sys
import django
from decimal import Decimal
from datetime import date, timedelta

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pharmacy_ecommerce.settings')
django.setup()

from pharmacy.models import Category, Product


def create_categories():
    """Create sample categories"""
    categories_data = [
        {
            'name': 'Pain Relief',
            'slug': 'pain-relief',
            'description': 'Over-the-counter and prescription pain relief medications including analgesics, anti-inflammatories, and topical treatments.'
        },
        {
            'name': 'Vitamins & Supplements',
            'slug': 'vitamins-supplements',
            'description': 'Essential vitamins, minerals, and dietary supplements for optimal health and wellness.'
        },
        {
            'name': 'Cold & Flu',
            'slug': 'cold-flu',
            'description': 'Medications and remedies for cold, flu, cough, and respiratory symptoms.'
        },
        {
            'name': 'Digestive Health',
            'slug': 'digestive-health',
            'description': 'Products for digestive issues including antacids, probiotics, and stomach remedies.'
        },
        {
            'name': 'First Aid',
            'slug': 'first-aid',
            'description': 'Essential first aid supplies, bandages, antiseptics, and wound care products.'
        },
        {
            'name': 'Personal Care',
            'slug': 'personal-care',
            'description': 'Personal hygiene and care products including oral care, skin care, and hygiene items.'
        },
        {
            'name': 'Prescription Medications',
            'slug': 'prescription-medications',
            'description': 'Prescription-only medicines requiring valid prescription from licensed healthcare provider.'
        },
        {
            'name': 'Baby & Child Care',
            'slug': 'baby-child-care',
            'description': 'Specialized healthcare products for infants, children, and pediatric care.'
        }
    ]
    
    created_categories = []
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            slug=cat_data['slug'],
            defaults=cat_data
        )
        created_categories.append(category)
        if created:
            print(f"Created category: {category.name}")
        else:
            print(f"Category already exists: {category.name}")
    
    return created_categories


def create_products(categories):
    """Create sample products"""
    products_data = [
        # Pain Relief
        {
            'name': 'Ibuprofen 200mg Tablets',
            'slug': 'ibuprofen-200mg-tablets',
            'description': 'Fast-acting pain relief for headaches, muscle aches, arthritis, backache, toothaches, and minor aches and pains. Reduces fever and inflammation.',
            'category': 'pain-relief',
            'price': Decimal('8.99'),
            'discount_price': Decimal('6.99'),
            'stock_quantity': 150,
            'prescription_required': 'not_required',
            'manufacturer': 'HealthCorp',
            'dosage': '200mg tablets, take 1-2 tablets every 4-6 hours',
            'ingredients': 'Ibuprofen 200mg, Microcrystalline cellulose, Croscarmellose sodium, Hypromellose, Titanium dioxide',
            'side_effects': 'May cause stomach upset, dizziness, or drowsiness. Rare: allergic reactions, stomach bleeding.',
            'usage_instructions': 'Take with food or milk to reduce stomach irritation. Do not exceed 6 tablets in 24 hours unless directed by a doctor.',
            'is_featured': True
        },
        {
            'name': 'Acetaminophen Extra Strength 500mg',
            'slug': 'acetaminophen-extra-strength-500mg',
            'description': 'Extra strength acetaminophen for effective pain relief and fever reduction. Gentle on the stomach.',
            'category': 'pain-relief',
            'price': Decimal('12.49'),
            'stock_quantity': 200,
            'prescription_required': 'not_required',
            'manufacturer': 'PainAway',
            'dosage': '500mg tablets, take 1-2 tablets every 4-6 hours',
            'ingredients': 'Acetaminophen 500mg, Pregelatinized starch, Powdered cellulose, Sodium starch glycolate',
            'side_effects': 'Generally well tolerated. Rare: skin rash, liver damage with overdose.',
            'usage_instructions': 'Do not exceed 8 tablets in 24 hours. Do not use with other acetaminophen-containing products.',
            'is_featured': True
        },
        
        # Vitamins & Supplements
        {
            'name': 'Vitamin D3 2000 IU Softgels',
            'slug': 'vitamin-d3-2000-iu-softgels',
            'description': 'High-potency Vitamin D3 supplement to support bone health, immune function, and overall wellness.',
            'category': 'vitamins-supplements',
            'price': Decimal('15.99'),
            'discount_price': Decimal('12.99'),
            'stock_quantity': 100,
            'prescription_required': 'not_required',
            'manufacturer': 'VitaLife',
            'dosage': '2000 IU softgels, take 1 daily with food',
            'ingredients': 'Vitamin D3 (Cholecalciferol) 2000 IU, Soybean oil, Gelatin, Glycerin',
            'usage_instructions': 'Take one softgel daily with a meal containing fat for better absorption.',
            'is_featured': True
        },
        {
            'name': 'Multivitamin Complete Daily',
            'slug': 'multivitamin-complete-daily',
            'description': 'Complete daily multivitamin with essential vitamins and minerals for men and women.',
            'category': 'vitamins-supplements',
            'price': Decimal('24.99'),
            'stock_quantity': 75,
            'prescription_required': 'not_required',
            'manufacturer': 'NutriMax',
            'dosage': 'Take 1 tablet daily with breakfast',
            'ingredients': 'Vitamin A, C, D, E, K, B-Complex, Calcium, Iron, Magnesium, Zinc, and more',
            'usage_instructions': 'Take with food to minimize stomach upset. Best taken in the morning.',
        },
        
        # Cold & Flu
        {
            'name': 'DayQuil Cold & Flu Relief',
            'slug': 'dayquil-cold-flu-relief',
            'description': 'Non-drowsy daytime cold and flu relief. Relieves nasal congestion, cough, and minor aches.',
            'category': 'cold-flu',
            'price': Decimal('11.99'),
            'stock_quantity': 80,
            'prescription_required': 'not_required',
            'manufacturer': 'ColdCare',
            'dosage': 'Take 2 capsules every 4 hours, max 8 capsules in 24 hours',
            'ingredients': 'Acetaminophen, Dextromethorphan HBr, Phenylephrine HCl',
            'side_effects': 'May cause nervousness, dizziness, or sleeplessness.',
            'usage_instructions': 'Do not exceed recommended dose. Do not use with other acetaminophen products.',
        },
        {
            'name': 'Throat Lozenges Honey Lemon',
            'slug': 'throat-lozenges-honey-lemon',
            'description': 'Soothing throat lozenges with honey and lemon for temporary relief of sore throat and cough.',
            'category': 'cold-flu',
            'price': Decimal('4.99'),
            'stock_quantity': 120,
            'prescription_required': 'not_required',
            'manufacturer': 'SootheCare',
            'dosage': 'Dissolve 1 lozenge slowly in mouth every 2 hours as needed',
            'ingredients': 'Menthol, Honey, Natural lemon flavor, Corn syrup, Sugar',
            'usage_instructions': 'Allow lozenge to dissolve slowly. Do not chew or swallow whole.',
        },
        
        # Digestive Health
        {
            'name': 'Antacid Tablets Ultra Strength',
            'slug': 'antacid-tablets-ultra-strength',
            'description': 'Fast-acting antacid tablets for heartburn, acid indigestion, and upset stomach relief.',
            'category': 'digestive-health',
            'price': Decimal('7.49'),
            'stock_quantity': 90,
            'prescription_required': 'not_required',
            'manufacturer': 'DigestEase',
            'dosage': 'Chew 2-4 tablets as needed, max 16 tablets in 24 hours',
            'ingredients': 'Calcium carbonate, Magnesium hydroxide, Simethicone',
            'usage_instructions': 'Chew thoroughly before swallowing. Take with water if needed.',
        },
        {
            'name': 'Probiotic Daily Balance',
            'slug': 'probiotic-daily-balance',
            'description': 'Daily probiotic supplement with 10 billion CFU to support digestive and immune health.',
            'category': 'digestive-health',
            'price': Decimal('29.99'),
            'discount_price': Decimal('24.99'),
            'stock_quantity': 60,
            'prescription_required': 'not_required',
            'manufacturer': 'GutHealth',
            'dosage': 'Take 1 capsule daily with or without food',
            'ingredients': 'Lactobacillus acidophilus, Bifidobacterium lactis, Lactobacillus plantarum',
            'usage_instructions': 'Store in refrigerator for maximum potency. Take consistently for best results.',
        },
        
        # First Aid
        {
            'name': 'Adhesive Bandages Assorted Sizes',
            'slug': 'adhesive-bandages-assorted-sizes',
            'description': 'Sterile adhesive bandages in assorted sizes for minor cuts, scrapes, and wounds.',
            'category': 'first-aid',
            'price': Decimal('5.99'),
            'stock_quantity': 200,
            'prescription_required': 'not_required',
            'manufacturer': 'FirstAid Plus',
            'usage_instructions': 'Clean wound before applying. Change bandage daily or when wet.',
        },
        {
            'name': 'Antiseptic Wound Cleanser',
            'slug': 'antiseptic-wound-cleanser',
            'description': 'Antiseptic cleanser for cleaning minor cuts, scrapes, and burns to prevent infection.',
            'category': 'first-aid',
            'price': Decimal('8.99'),
            'stock_quantity': 85,
            'prescription_required': 'not_required',
            'manufacturer': 'WoundCare',
            'ingredients': 'Benzalkonium chloride 0.13%, Purified water',
            'usage_instructions': 'Apply to affected area 1-3 times daily. May sting temporarily.',
        },
        
        # Personal Care
        {
            'name': 'Fluoride Toothpaste Whitening',
            'slug': 'fluoride-toothpaste-whitening',
            'description': 'Whitening toothpaste with fluoride for cavity protection and stain removal.',
            'category': 'personal-care',
            'price': Decimal('4.49'),
            'stock_quantity': 150,
            'prescription_required': 'not_required',
            'manufacturer': 'SmileBright',
            'ingredients': 'Sodium fluoride, Hydrated silica, Sorbitol, Sodium lauryl sulfate',
            'usage_instructions': 'Brush teeth thoroughly, preferably after each meal or at least twice a day.',
        },
        
        # Prescription Medications
        {
            'name': 'Amoxicillin 500mg Capsules',
            'slug': 'amoxicillin-500mg-capsules',
            'description': 'Prescription antibiotic for bacterial infections. Requires valid prescription.',
            'category': 'prescription-medications',
            'price': Decimal('25.99'),
            'stock_quantity': 50,
            'prescription_required': 'required',
            'manufacturer': 'PharmaCorp',
            'dosage': 'As prescribed by physician, typically 500mg every 8 hours',
            'ingredients': 'Amoxicillin trihydrate 500mg',
            'side_effects': 'May cause nausea, diarrhea, or allergic reactions.',
            'usage_instructions': 'Take exactly as prescribed. Complete full course even if feeling better.',
        },
        {
            'name': 'Lisinopril 10mg Tablets',
            'slug': 'lisinopril-10mg-tablets',
            'description': 'ACE inhibitor for high blood pressure and heart conditions. Prescription required.',
            'category': 'prescription-medications',
            'price': Decimal('18.99'),
            'stock_quantity': 40,
            'prescription_required': 'required',
            'manufacturer': 'CardioMed',
            'dosage': 'As prescribed, typically once daily',
            'ingredients': 'Lisinopril 10mg',
            'side_effects': 'May cause dizziness, dry cough, or elevated potassium levels.',
            'usage_instructions': 'Take at the same time each day. Monitor blood pressure regularly.',
        },
        
        # Baby & Child Care
        {
            'name': 'Children\'s Acetaminophen Liquid',
            'slug': 'childrens-acetaminophen-liquid',
            'description': 'Gentle liquid acetaminophen for children\'s pain and fever relief. Cherry flavored.',
            'category': 'baby-child-care',
            'price': Decimal('9.99'),
            'stock_quantity': 70,
            'prescription_required': 'not_required',
            'manufacturer': 'KidsCare',
            'dosage': 'Based on child\'s weight and age - see package instructions',
            'ingredients': 'Acetaminophen, Cherry flavor, Corn syrup, Purified water',
            'usage_instructions': 'Use only enclosed measuring device. Consult pediatrician for children under 2.',
        }
    ]
    
    # Create a mapping of category slugs to category objects
    category_map = {cat.slug: cat for cat in categories}
    
    created_products = []
    for prod_data in products_data:
        category_slug = prod_data.pop('category')
        category = category_map.get(category_slug)
        
        if not category:
            print(f"Category not found for slug: {category_slug}")
            continue
        
        prod_data['category'] = category
        
        # Set expiry date for products (1-2 years from now)
        if 'expiry_date' not in prod_data:
            prod_data['expiry_date'] = date.today() + timedelta(days=365 + (hash(prod_data['slug']) % 365))
        
        product, created = Product.objects.get_or_create(
            slug=prod_data['slug'],
            defaults=prod_data
        )
        created_products.append(product)
        
        if created:
            print(f"Created product: {product.name}")
        else:
            print(f"Product already exists: {product.name}")
    
    return created_products


def main():
    """Main function to create sample data"""
    print("Creating sample data for PharmaCare...")
    print("=" * 50)
    
    # Create categories
    print("\nCreating categories...")
    categories = create_categories()
    
    # Create products
    print("\nCreating products...")
    products = create_products(categories)
    
    print("\n" + "=" * 50)
    print(f"Sample data creation complete!")
    print(f"Created {len(categories)} categories and {len(products)} products.")
    print("\nYou can now:")
    print("1. Run the development server: python manage.py runserver")
    print("2. Visit http://127.0.0.1:8000/ to see the website")
    print("3. Visit http://127.0.0.1:8000/admin/ to manage data")
    print("   - Username: admin")
    print("   - Password: admin123")


if __name__ == '__main__':
    main()