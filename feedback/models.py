from django.db import models
from customers.models import Customer_data
from work_management.models import WorkOrder


class Feedback(models.Model):
    user = models.ForeignKey(Customer_data, on_delete=models.CASCADE)
    work_order = models.ForeignKey(
        WorkOrder, on_delete=models.SET_NULL, null=True, blank=True,
        verbose_name='Related Work Order'
    )
    text_me = models.TextField(verbose_name='Feedback Message')
    date = models.DateTimeField(auto_now_add=True)
    replay = models.TextField(null=True, blank=True, verbose_name='Admin Reply')

    def __str__(self):
        return f"Feedback by {self.user.Name} – {str(self.text_me)[:40]}"

    class Meta:
        ordering = ['-date']
