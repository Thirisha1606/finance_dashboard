from rest_framework import serializers
from .models import FinancialRecord

class RecordSerializer(serializers.ModelSerializer):

    class Meta:
        model = FinancialRecord
        fields = "__all__"

    def validate_amount(self, value):

        if value <= 0:
            raise serializers.ValidationError("Amount must be greater than 0")

        return value


    def validate(self, data):

        if data["type"] == "expense" and data["amount"] > 100000:
            raise serializers.ValidationError("Expense amount seems too large")

        return data