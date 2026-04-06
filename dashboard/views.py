from rest_framework.views import APIView
from rest_framework.response import Response
from records.models import FinancialRecord
from django.db.models import Sum

class DashboardSummary(APIView):

    def get(self, request):

        total_income = FinancialRecord.objects.filter(type="income").aggregate(Sum("amount"))["amount__sum"] or 0
        total_expense = FinancialRecord.objects.filter(type="expense").aggregate(Sum("amount"))["amount__sum"] or 0

        net_balance = total_income - total_expense

        return Response({
            "total_income": total_income,
            "total_expense": total_expense,
            "net_balance": net_balance
        })