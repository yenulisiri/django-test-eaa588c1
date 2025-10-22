from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            first_number=10.0,
            second_number=5.0,
            operation='add',
            result=15.0  # The result will be recalculated on save, this is just for initial create
        )
        self.assertEqual(calculation.first_number, 10.0)
        self.assertEqual(calculation.second_number, 5.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 15.0)  # Result is calculated during save

    def test_model_validation(self):

        with self.assertRaises(ValidationError) as context:
            calculation = Calculation(first_number=10.0, second_number=0.0, operation='divide')
            calculation.clean()

        self.assertEqual(str(context.exception), "['Division by zero is not allowed.']") # Correctly check the error message

        calculation = Calculation(first_number=-1000.0, second_number=5.0, operation='add')
        calculation.full_clean() #Call full_clean to trigger validation
        self.assertEqual(calculation.first_number, -1000.0)
        

    def test_model_methods(self):
        calculation = Calculation.objects.create(
            first_number=10.0,
            second_number=5.0,
            operation='add'
        )
        self.assertEqual(calculation.result, 15.0)

        calculation = Calculation.objects.create(
            first_number=10.0,
            second_number=5.0,
            operation='subtract'
        )
        self.assertEqual(calculation.result, 5.0)

        calculation = Calculation.objects.create(
            first_number=10.0,
            second_number=5.0,
            operation='multiply'
        )
        self.assertEqual(calculation.result, 50.0)

        calculation = Calculation.objects.create(
            first_number=10.0,
            second_number=5.0,
            operation='divide'
        )
        self.assertEqual(calculation.result, 2.0)
        
        self.assertEqual(str(calculation), "10.0 divide 5.0 = 2.0") # String representation