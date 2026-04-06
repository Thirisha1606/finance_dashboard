from rest_framework import viewsets
from .models import FinancialRecord
from .serializers import RecordSerializer
from users.permissions import IsAdmin, IsAnalyst
from rest_framework.permissions import AllowAny
from django_filters.rest_framework import DjangoFilterBackend
class RecordViewSet(viewsets.ModelViewSet):

    queryset = FinancialRecord.objects.all()
    serializer_class = RecordSerializer

    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['type','category','date']

    def get_permissions(self):

        if self.request.method in ['POST','PUT','DELETE']:
            return [IsAdmin()]

        return [IsAnalyst()]