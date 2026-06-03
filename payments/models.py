from django.db import models
from work_management.models import WorkOrder


class Payment(models.Model):
    work = models.ForeignKey(WorkOrder, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    card_number = models.CharField(max_length=16)
    cvv = models.CharField(max_length=3)
    expiry_date = models.CharField(max_length=7)
    paid_at = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return f"Payment for WorkOrder #{self.work_id}"
