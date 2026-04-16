from rest_framework import viewsets
from .models import Note
from .serializers import NoteSerializer
from .pagination import NotePagination
from django_filters.rest_framework import DjangoFilterBackend
from .filters import NoteFilter

# Create your views here.
class NoteViewSet(viewsets.ModelViewSet):
    queryset = Note.objects.all().order_by('created_at')
    #serialization
    serializer_class = NoteSerializer
    #pagination
    pagination_class = NotePagination
    #filteration
    filter_backends = [DjangoFilterBackend]
    #filterset_fields = ['title','content']
    filterset_class = NoteFilter