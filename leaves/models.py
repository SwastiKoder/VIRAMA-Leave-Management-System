from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Leave(models.Model):
    user = models.ForeignKey(User , on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    reason = models.TextField()
    status = models.CharField(max_length=20 , default = 'Pending')
    applied_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.status}"

