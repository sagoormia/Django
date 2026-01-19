from django.db import models
from django.utils import timezone
import random

class User(models.Model):
    username = models.CharField(max_length=50,unique=True,null=False)
    name = models.CharField(max_length=100,null=False)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=50)
    create_at = models.DateTimeField(auto_now_add=True) 
    def __str__(self):
        return self.name +" "+self.email

    
class Meet(models.Model):
    title = models.CharField(max_length=100)
    join_link = models.CharField(max_length=20)
    host_id = models.ForeignKey(User,on_delete=models.CASCADE,related_name='user')
    create_time = models.DateTimeField(auto_now_add=True)
    
    def save(self,*args,**kwargs):
        if not self.join_link:
            key_token = [chr(i) for i in range(65,91)] + [str(i) for i in range(9)]+[chr(i) for i in range(98,123)]
            key =""
            for i in range(15):
               key+=random.choice(key_token)
            self.join_link=key
        super().save(*args, **kwargs)
        
class MeetParticipant(models.Model):
    meet_id = models.ForeignKey(Meet,on_delete=models.CASCADE,related_name = 'host_meet')
    user_id = models.ForeignKey(User,on_delete=models.CASCADE,related_name= "join_user")
    expire_time = models.IntegerField(default=30)
    create_at = models.DateTimeField(auto_now_add=True)
    
class Message(models.Model):
    content = models.TextField()
    user_id = models.ForeignKey(User,on_delete=models.CASCADE,related_name= "message_user")
    meet_id = models.ForeignKey(Meet,on_delete=models.CASCADE,related_name = 'message_meet')
    create_at = models.DateTimeField(auto_now_add=True)