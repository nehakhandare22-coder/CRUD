from django.db import models
class Emp(models.Model):
    name=models.CharField(max_length=15)
    sal=models.IntegerField()
    detail=models.TextField()
    def __str__(self):
        return self.name+' '+ str(self.sal) + ' '+ self.detail
class student(models.Model):
    name=models.CharField(max_length=15)
    branch=models.CharField(max_length=6)
    year=models.IntegerField()
    def __str__(self):
        return self.name+' '+ self.branch + ' '+ str(self.year)

class vendor(models.Model):
    name=models.CharField(max_length=20)
    contact=models.IntegerField()
    def __str__(self):
        return self.name
class customer(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField()
    vendor=models.ForeignKey(vendor,on_delete=models.CASCADE)
    def __str__(self):
        return self.name
