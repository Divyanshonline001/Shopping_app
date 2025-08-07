from django.shortcuts import render

# Create your views here.
from . serializers import BlogSerializer
from . models import Blogs
from rest_framework import viewsets

class BlogViewSet(viewsets.ModelViewSet):
    queryset=Blogs.objects.all()
    serializer_class=BlogSerializer
