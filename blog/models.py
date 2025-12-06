from django.db import models


class Posts(models.Model):
    sno=models.AutoField(primary_key=True)
    username=models.CharField(max_length=50)
    title=models.CharField(max_length=300)
    desc=models.TextField()
    date=models.DateField()

    
class blogcomment(models.Model):
    id=models.AutoField(primary_key=True)
    blognumber=models.IntegerField()
    username=models.CharField(max_length=50)
    user_comment=models.TextField()


class blogreplies(models.Model):
    id=models.AutoField(primary_key=True)
    comment_number=models.IntegerField(default=0)
    blognumber=models.IntegerField()
    username=models.CharField(max_length=50)
    user_comment=models.TextField()
