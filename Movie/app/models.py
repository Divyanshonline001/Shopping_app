from django.db import models

# Create your models here.

class Blogs(models.Model):    ##STEP 2
    movie_name=models.CharField(max_length=200)
    content=models.CharField(max_length=200)
    director=models.CharField(max_length=200)
    author=models.CharField(max_length=200)
    date=models.DateTimeField(auto_created=True)