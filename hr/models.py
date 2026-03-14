
from django . db import models
from django . contrib . auth . models import User

class Department(models.Model):

    name=models.CharField(max_length=100,unique=True,
                          help_text="Full department name, e.g. 'Engineering' or 'Finance'.")
    code = models.CharField(max_length=10,unique=True,
                            help_text="Short Uppercase code used in reports, e.g. 'ENG' or 'FIN'.")
    description=models.TextField(
                                 blank=True,
                                 null=True,
                                 help_text="Optional description of the department's responsibilities.")

    manager= models.ForeignKey(
        'Employee',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='managed_departments',
        help_text="The employee who leads this department."
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering =['name']
        verbose_name='Department'
        verbose_name_plural='Departments'

    def __str__(self):
        return f"{self.code} {self.name}"

    @property
    def headcount(self):
        return self.employees.filter(status="ACTIVE").count()



class Position(models.Model):

    LEVEL_CHOICES = (
        'JUNIOR'
    )