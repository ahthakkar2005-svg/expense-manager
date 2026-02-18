# expenses/models.py

from django.db import models
from users.models import User

class Expense(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    ]

    employee = models.ForeignKey(User, on_delete=models.CASCADE, related_name='expenses')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, default='USD')
    description = models.TextField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)

    # In a real app, this would be more dynamic
    current_approver = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='approvals')

    def __str__(self):
        return f"Expense by {self.employee.username} for {self.amount} {self.currency}"