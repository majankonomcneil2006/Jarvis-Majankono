from django.db import models
class Conversation(models.Model):
    title=models.CharField(max_length=160,blank=True,default="New conversation")
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    def __str__(self): return self.title
class Message(models.Model):
    ROLE_CHOICES=[("user","User"),("assistant","Assistant")]
    conversation=models.ForeignKey(Conversation,related_name="messages",on_delete=models.CASCADE)
    role=models.CharField(max_length=12,choices=ROLE_CHOICES)
    content=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=["created_at"]
