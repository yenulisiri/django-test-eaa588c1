from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculationAPIView(APIView):
    """
    API endpoint for performing calculations.
    """
    def post(self, request):
        """
        Performs a calculation based on the data provided in the request.
        """
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            try:
                serializer.save()  # This triggers the calculation in the model's save method.
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        """
        Retrieves all calculation records.
        """
        calculations = Calculation.objects.all()
        serializer = CalculationSerializer(calculations, many=True)
        return Response(serializer.data)

class CalculationDetailAPIView(APIView):
    """
    API endpoint for retrieving, updating, and deleting a specific calculation.
    """
    def get_object(self, pk):
        try:
            return Calculation.objects.get(pk=pk)
        except Calculation.DoesNotExist:
            return None

    def get(self, request, pk):
        """
        Retrieves a specific calculation by its primary key.
        """
        calculation = self.get_object(pk)
        if calculation:
            serializer = CalculationSerializer(calculation)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        """
        Updates a specific calculation by its primary key.
        """
        calculation = self.get_object(pk)
        if not calculation:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = CalculationSerializer(calculation, data=request.data)
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        """
        Deletes a specific calculation by its primary key.
        """
        calculation = self.get_object(pk)
        if not calculation:
            return Response(status=status.HTTP_404_NOT_FOUND)

        calculation.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)