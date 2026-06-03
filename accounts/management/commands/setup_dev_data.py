import datetime
from django.core.management.base import BaseCommand
from accounts.models import Login
from customers.models import Customer_data, Vehicle
from sellers.models import manager_data
from schedules.models import Schedule


class Command(BaseCommand):
    help = "Populate database with clean, initial development data including users, schedules, and profiles."

    def handle(self, *args, **kwargs):
        self.stdout.write("Setting up development data...")

        # 1. Clear existing users/schedules just in case
        Login.objects.all().delete()
        Schedule.objects.all().delete()

        # 2. Create Admin (Superuser)
        admin_user = Login.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        self.stdout.write(self.style.SUCCESS(f"Superuser/Admin created: '{admin_user.username}' (password: admin123)"))

        # 3. Create Seller
        seller_user = Login.objects.create_user('seller1', 'seller1@example.com', 'seller123')
        seller_user.is_manager = True
        seller_user.save()
        
        manager_data.objects.create(
            user=seller_user,
            Name='John Doe',
            employee_no='EMP101',
            contact='9876543210',
            email='seller1@example.com',
            specialization='Engine & Transmission'
        )
        self.stdout.write(self.style.SUCCESS(f"Seller user created: '{seller_user.username}' (password: seller123)"))

        # 4. Create Customer
        customer_user = Login.objects.create_user('customer1', 'customer1@example.com', 'customer123')
        customer_user.is_customer = True
        customer_user.save()

        cust_profile = Customer_data.objects.create(
            user=customer_user,
            Name='Alice Smith',
            phone_number='9876543211',
            email='customer1@example.com',
            license_no='DL-998877'
        )

        # Create Vehicle
        vehicle = Vehicle.objects.create(
            customer=cust_profile,
            car_name='Tesla Model 3',
            number_plate='KA01AB1234',
            vehicle_type='sedan'
        )
        self.stdout.write(self.style.SUCCESS(f"Customer user created: '{customer_user.username}' (password: customer123) with vehicle Tesla Model 3"))

        # 5. Create Schedules
        today = datetime.date.today()
        s1 = Schedule.objects.create(
            date=today + datetime.timedelta(days=1),
            starting_time=datetime.time(9, 0),
            ending_time=datetime.time(11, 0),
            is_available=True
        )
        s2 = Schedule.objects.create(
            date=today + datetime.timedelta(days=1),
            starting_time=datetime.time(11, 30),
            ending_time=datetime.time(13, 30),
            is_available=True
        )
        s3 = Schedule.objects.create(
            date=today + datetime.timedelta(days=2),
            starting_time=datetime.time(14, 0),
            ending_time=datetime.time(16, 0),
            is_available=True
        )
        self.stdout.write(self.style.SUCCESS("Schedules seeded successfully."))
        self.stdout.write(self.style.SUCCESS("All development data set up successfully! Ready to test."))
