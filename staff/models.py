from django.db import models

class Employee(models.Model):
    tab_number = models.CharField('Табельный номер', max_length=10, unique=True)
    full_name = models.CharField('ФИО', max_length=200)
    email = models.EmailField('Email')
    phone = models.CharField('Телефон', max_length=20)
    position = models.CharField('Должность', max_length=100)

    def __str__(self):
        return self.full_name
