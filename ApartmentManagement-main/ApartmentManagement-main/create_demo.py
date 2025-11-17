#!/usr/bin/env python
import os
import django
import sys

# Setup Django
sys.path.append('.')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'apartment_project.settings')
django.setup()

from users.models import User
from buildings.models import Building, Apartment
from payments.models import Dues
from complaints.models import Complaint
from announcements.models import Announcement

def create_demo_data():
    print("Creating demo accounts...")

    # Create admin user
    try:
        admin = User.objects.create_user(
            username='admin@apartman.com',  # Explicitly set username
            email='admin@apartman.com',
            password='admin123',
            first_name='Sistem',
            last_name='Yoneticisi',
            role=User.ADMIN
        )
        print('Admin created: admin@apartman.com / admin123')
    except Exception as e:
        admin = User.objects.filter(email='admin@apartman.com').first()
        if admin:
            print('Admin already exists')
        else:
            print(f'Error creating admin: {e}')
            return

    # Create building
    try:
        building = Building.objects.create(
            name='Demo Apartmani',
            address='Istanbul, Turkiye',
            admin=admin
        )
        print('Building created')
    except Exception as e:
        building = Building.objects.filter(name='Demo Apartmani').first()
        if building:
            print('Building already exists')
        else:
            print(f'Error creating building: {e}')
            return

    # Create resident
    try:
        resident = User.objects.create_user(
            username='resident@example.com',  # Explicitly set username
            email='resident@example.com',
            password='password123',
            first_name='Ahmet',
            last_name='Yilmaz',
            role=User.RESIDENT
        )
        print('Resident created: resident@example.com / password123')
    except Exception as e:
        resident = User.objects.filter(email='resident@example.com').first()
        if resident:
            print('Resident already exists')
        else:
            print(f'Error creating resident: {e}')
            return

    # Create apartment
    try:
        apartment = Apartment.objects.create(
            building=building,
            number='101',
            floor=1,
            resident=resident,
            owner=resident
        )
        print('Apartment created')
    except Exception as e:
        apartment = Apartment.objects.filter(building=building, number='101').first()
        if apartment:
            print('Apartment already exists')
        else:
            print(f'Error creating apartment: {e}')

    # Create caretaker
    try:
        caretaker = User.objects.create_user(
            username='caretaker@example.com',  # Explicitly set username
            email='caretaker@example.com',
            password='password123',
            first_name='Mehmet',
            last_name='Kapici',
            role=User.CARETAKER
        )
        building.caretaker = caretaker
        building.save()
        print('Caretaker created: caretaker@example.com / password123')
    except Exception as e:
        caretaker = User.objects.filter(email='caretaker@example.com').first()
        if caretaker:
            print('Caretaker already exists')
            building.caretaker = caretaker
            building.save()
        else:
            print(f'Error creating caretaker: {e}')

    # Create sample dues
    try:
        from datetime import datetime
        dues = Dues.objects.create(
            building=building,
            amount=500,
            month=datetime.now().month,
            year=datetime.now().year,
            due_date=datetime.now().date(),
            created_by=admin
        )
        print('Sample dues created')
    except Exception as e:
        print(f'Error creating dues: {e}')

    # Create sample complaint
    try:
        complaint = Complaint.objects.create(
            building=building,
            apartment=apartment,
            title='Test Sikayeti',
            description='Bu bir test sikayetidir.',
            category='maintenance',
            created_by=resident
        )
        print('Sample complaint created')
    except Exception as e:
        print(f'Error creating complaint: {e}')

    # Create sample announcement
    try:
        announcement = Announcement.objects.create(
            building=building,
            title='Test Duyurusu',
            content='Bu bir test duyurusudur.',
            created_by=admin
        )
        print('Sample announcement created')
    except Exception as e:
        print(f'Error creating announcement: {e}')

    print("\nDemo data creation completed!")
    print("\nDemo Accounts:")
    print("Admin: admin@apartman.com / admin123")
    print("Resident: resident@example.com / password123")
    print("Caretaker: caretaker@example.com / password123")
    print("\nServer is running at: http://127.0.0.1:8000")

if __name__ == '__main__':
    create_demo_data()