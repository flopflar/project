from django.db import models

class Games(models.Model):
    img = models.ImageField(upload_to='games/')
    img2 = models.ImageField(upload_to='games/')
    img3 = models.ImageField(upload_to='games/')
    img4 = models.ImageField(upload_to='games/')
    img5 = models.ImageField(upload_to='games/')
    name = models.CharField(max_length=200)
    title = models.CharField(max_length=300)
    description = models.TextField()

    def _str_(self):
        return self.name

class News(models.Model):
    img = models.ImageField(upload_to='games/')
    title = models.CharField(max_length=300)
    description = models.TextField()

    def _str_(self):
        return self.title
# Create your models here.()
