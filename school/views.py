from rest_framework import viewsets
from .models import School
from .serializer import SchoolSerializer

# Create your views here.
class SchoolViewset(viewsets.ModelViewSet):
    queryset= School.objects.all()
    serializer_class = SchoolSerializer
