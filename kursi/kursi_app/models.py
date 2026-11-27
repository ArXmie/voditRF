from django.db import models
from django.core.validators import RegexValidator
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser

# Create your models here.
class MyUser(AbstractUser):
    phone = models.CharField('Номер телефона', 
        max_length=20,
        validators=[RegexValidator(r"^8\(\d{3}\)\d{3}-\d{2}-\{2}$")],
        help_text='8(XXX)XXX-XX-XX')

User = get_user_model()

class Vehicle(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Транспорт'
        verbose_name_plural = 'Транспорты'

class Payment(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Request(models.Model):
    user = models.ForeignKey(MyUser, on_delete=models.CASCADE)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, verbose_name='Транспорт')
    date = models.DateTimeField('Дата практики')
    status = models.IntegerField(choices=[(0, 'Новый'), 
        (1, 'В процессе'),
        (2, 'Завершено')], default=0)
    payment = models.ForeignKey(Payment, on_delete=models.CASCADE, verbose_name='Способ Оплаты')
    created_at = models.DateTimeField(auto_now=True)

class Commentary(models.Model):
    request = models.ForeignKey(Request, on_delete=models.CASCADE)
    user = models.ForeignKey(MyUser, on_delete=models.CASCADE)
    comment = models.TextField()