from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError

class Calculation(models.Model):
    """
    Represents a single calculation performed by the calculator.
    """
    first_number = models.FloatField(validators=[MinValueValidator(limit_value=float('-inf'))])
    second_number = models.FloatField(validators=[MinValueValidator(limit_value=float('-inf'))])
    operation = models.CharField(max_length=10, choices=[
        ('add', 'Addition'),
        ('subtract', 'Subtraction'),
        ('multiply', 'Multiplication'),
        ('divide', 'Division')
    ])
    result = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def clean(self):
        """
        Custom validation to prevent division by zero.
        """
        if self.operation == 'divide' and self.second_number == 0:
            raise ValidationError("Division by zero is not allowed.")

    def save(self, *args, **kwargs):
        """
        Override the save method to perform the calculation and store the result.
        """
        self.clean()  # Validate before saving
        if self.operation == 'add':
            self.result = self.first_number + self.second_number
        elif self.operation == 'subtract':
            self.result = self.first_number - self.second_number
        elif self.operation == 'multiply':
            self.result = self.first_number * self.second_number
        elif self.operation == 'divide':
            self.result = self.first_number / self.second_number
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.first_number} {self.operation} {self.second_number} = {self.result}"