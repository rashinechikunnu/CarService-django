from django.db import models
from customers.models import Customer_data, Vehicle
from schedules.models import Schedule
from sellers.models import manager_data


# ─────────────────────────────────────────────
# CUSTOMER BOOKING
# ─────────────────────────────────────────────
class customer_booking(models.Model):
    PENDING = 'pending'
    APPROVED = 'approved'
    REJECTED = 'rejected'
    STATUS_CHOICES = (
        (PENDING, 'Pending'),
        (APPROVED, 'Approved'),
        (REJECTED, 'Rejected'),
    )

    user = models.ForeignKey(Customer_data, on_delete=models.CASCADE)
    vehicle = models.ForeignKey(
        Vehicle, on_delete=models.SET_NULL, null=True, blank=True,
        help_text='Linked vehicle record (optional)'
    )
    schedule = models.ForeignKey(Schedule, on_delete=models.CASCADE)
    car_name = models.CharField(max_length=30, blank=True, default='')
    number_plate = models.CharField(max_length=15, blank=True, default='')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=PENDING, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return f"{self.car_name} – {self.user.Name}"

    class Meta:
        verbose_name = 'Booking'
        verbose_name_plural = 'Bookings'
        ordering = ['-created_at']


# ─────────────────────────────────────────────
# WORK ORDER
# ─────────────────────────────────────────────
class WorkOrder(models.Model):
    # Status pipeline: Assigned → Accepted → In Progress → Completed
    ASSIGNED = 'assigned'
    ACCEPTED = 'accepted'
    IN_PROGRESS = 'in_progress'
    COMPLETED = 'completed'
    REJECTED = 'rejected'

    STATUS_CHOICES = (
        (ASSIGNED, 'Assigned'),
        (ACCEPTED, 'Accepted'),
        (IN_PROGRESS, 'In Progress'),
        (COMPLETED, 'Completed'),
        (REJECTED, 'Rejected'),
    )

    SERVICE_CHOICES = (
        ('oil_change', 'Oil Change'),
        ('brake_service', 'Brake Service'),
        ('full_service', 'Full Service'),
        ('engine_repair', 'Engine Repair'),
        ('tyre_change', 'Tyre Change'),
        ('ac_service', 'AC Service'),
        ('other', 'Other'),
    )

    VEHICLE_TYPES = (
        ("sedan", "Sedan"),
        ("SUV", "SUV"),
        ("hatchback", "Hatchback"),
        ("others", "Others"),
    )

    PAYMENT_CHOICES = (
        ('unpaid', 'Unpaid'),
        ('paid', 'Paid'),
    )

    Name_manager = models.ForeignKey(
        manager_data, on_delete=models.CASCADE,
        verbose_name='Assigned Seller'
    )
    customer_booking_id = models.ForeignKey(
        customer_booking, on_delete=models.CASCADE, null=True, blank=True,
        verbose_name='Customer Booking'
    )

    # Service details (set by admin at assignment time)
    service_type = models.CharField(
        max_length=50, choices=SERVICE_CHOICES, null=True, blank=True,
        verbose_name='Service Type'
    )
    vehicle = models.CharField(
        max_length=50, choices=VEHICLE_TYPES, null=True, blank=True,
        verbose_name='Vehicle Type'
    )
    complaint_description = models.TextField(null=True, blank=True, verbose_name='Issue Description')

    # Status (set by seller)
    work_status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default=ASSIGNED,
        db_index=True, verbose_name='Work Status'
    )
    rejection_reason = models.TextField(null=True, blank=True, verbose_name='Rejection Reason')

    # Financials
    estimate_cost = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True,
        verbose_name='Estimated Cost (₹)'
    )
    payment_status = models.CharField(
        max_length=10, choices=PAYMENT_CHOICES, default='unpaid', db_index=True
    )

    # Timestamps
    assigned_at = models.DateTimeField(auto_now_add=True, null=True)
    accepted_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"WorkOrder #{self.pk} | {self.Name_manager} | {self.get_work_status_display()}"

    class Meta:
        verbose_name = 'Work Order'
        verbose_name_plural = 'Work Orders'
        ordering = ['-assigned_at']
