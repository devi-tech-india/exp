from django.db import models

class Expense(models.Model):
    expense_date = models.DateField()
    category = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_mode = models.CharField(max_length=20)
    description = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.category} - {self.amount}"
