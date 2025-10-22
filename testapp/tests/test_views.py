from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculation_list_url = reverse('calculation-list')


    def test_get_endpoint(self):
        Calculation.objects.create(first_number=10.0, second_number=5.0, operation='add')
        response = self.client.get(self.calculation_list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['first_number'], 10.0)

    def test_post_endpoint(self):

        data = {'first_number': 15.75, 'second_number': 3.25, 'operation': 'add'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 19.0)

        data = {'first_number': -10.5, 'second_number': 0.0, 'operation': 'add'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -10.5)

        data = {'first_number': 10.0, 'second_number': 'invalid_number', 'operation': 'add'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('second_number', response.data)

        data = {'first_number': 5.5, 'operation': 'add'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('second_number', response.data)

        data = {'first_number': 5.5, 'second_number': 2.0, 'operation': 'subtract'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 3.5)

        data = {'first_number': 5.0, 'second_number': -3.0, 'operation': 'subtract'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 8.0)

        data = {'first_number': 'abc', 'second_number': 2.0, 'operation': 'subtract'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('first_number', response.data)

        data = {'first_number': 10.0, 'operation': 'subtract'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('second_number', response.data)

        data = {'first_number': 12.3, 'second_number': 4.5, 'operation': 'multiply'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 55.35)

        data = {'first_number': 10.0, 'second_number': -0.5, 'operation': 'multiply'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -5.0)

        data = {'first_number': 'invalid', 'second_number': 5.0, 'operation': 'multiply'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('first_number', response.data)

        data = {'first_number': 7.0, 'operation': 'multiply'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('second_number', response.data)

        data = {'first_number': 10.5, 'second_number': 2.5, 'operation': 'divide'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 4.2)

        data = {'first_number': -7.0, 'second_number': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -3.5)

        data = {'first_number': 0.0, 'second_number': 5.0, 'operation': 'divide'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 0.0)

        data = {'first_number': 5.0, 'second_number': 0.0, 'operation': 'divide'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)
        self.assertEqual(response.data['non_field_errors'][0], "Division by zero is not allowed.")

        data = {'first_number': 10.0, 'second_number': 'invalid', 'operation': 'divide'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('second_number', response.data)