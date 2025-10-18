from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer, CheckEligibilitySerializer
from .models import Customer, Loan
from .utils import calculate_emi, compute_credit_score
from .serializers import CustomerSerializer
class RegisterView(APIView):
    def post(self, request):
        s = RegisterSerializer(data=request.data)
        if not s.is_valid():
            return Response(s.errors, status=status.HTTP_400_BAD_REQUEST)
        data = s.validated_data
        approved_limit = round(36 * data['monthly_income'])
        customer = Customer.objects.create(
            first_name=data['first_name'],
            last_name=data.get('last_name',''),
            age=data.get('age'),
            monthly_income=data['monthly_income'],
            phone_number=data.get('phone_number',''),
            approved_limit=approved_limit
        )
        return Response(CustomerSerializer(customer).data, status=status.HTTP_201_CREATED)
class CheckEligibilityView(APIView):
    def post(self, request):
        s = CheckEligibilitySerializer(data=request.data)
        if not s.is_valid():
            return Response(s.errors, status=status.HTTP_400_BAD_REQUEST)
        d = s.validated_data
        try:
            customer = Customer.objects.get(customer_id=d['customer_id'])
        except Customer.DoesNotExist:
            return Response({'error':'customer not found'}, status=status.HTTP_404_NOT_FOUND)
        score = compute_credit_score(customer)
        emi = calculate_emi(d['loan_amount'], d['interest_rate'], d['tenure'])
        if emi > 0.5 * customer.monthly_income:
            return Response({'approval': False, 'reason': 'EMI exceeds 50% of monthly income'}, status=status.HTTP_200_OK)
        corrected_rate = d['interest_rate']
        if score > 50:
            pass
        elif 30 <= score <= 50:
            corrected_rate = max(corrected_rate, 12)
        elif 10 <= score < 30:
            corrected_rate = max(corrected_rate, 16)
        else:
            return Response({'approval': False, 'reason': 'Low credit score'}, status=status.HTTP_200_OK)
        monthly_installment = round(calculate_emi(d['loan_amount'], corrected_rate, d['tenure']),2)
        return Response({
            'customer_id': customer.customer_id,
            'approval': True,
            'interest_rate': d['interest_rate'],
            'corrected_interest_rate': corrected_rate,
            'tenure': d['tenure'],
            'monthly_installment': monthly_installment
        }, status=status.HTTP_200_OK)
