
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

    LEVEL_CHOICES =[
        ('JUNIOR','Junior'),
        ('SENIOR','Senior'),
        ('MID','Mid-level'),
        ('LEAD','Lead/ Principal'),
        ('MANAGER','Manager'),
        ('DIRECTOR','Director'),
      ]

    title=models.CharField(max_length=100,unique=True,
                           help_text="Official job title, e.g. 'Senior Software Engineer'.'")
    department=models.ForeignKey(
        'Department',
        on_delete=models.CASCADE,
        related_name='positions',
            help_text="The department this position belongs to."
    )
    level=models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES,
        help_text="Seniority level of this position."
    )
    min_salary=models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Minimum  gross Monthly salary for this position."
    )
    max_salary=models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Maximum gross monthly salary for this position."
    )
    description=models.TextField(
        blank=True,
        null=True,
        help_text= "Detailed description of duties and expectations of this position."
    )
    is_active=models.BooleanField(
        default=True,
        help_text="Inactive positions are archived but not deleted."
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering =['department','level','title']
        verbose_name='Position'
        verbose_name_plural='Positions'

    def __str__(self):
        return f"{self.title} ({self.level}){self.department.code}"

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.min_salary > self.max_salary:
            raise ValidationError("Minimum salary cannot be greater than maximum salary.")

class Employee(models.Model):

    GENDER_CHOICES =[
        ('MALE','Male'),
        ('FEMALE','Female'),
        ('OTHER','Other'),
        ('PREFER_NOT_TO_SAY','Prefer not to say'),

    ]

    EMPLOYMENT_CHOICES =[
        ('FULL_TIME','Full time'),
        ('PART_TIME','Part time'),
        ('CONTRACT','Contract'),
        ('INTERN','Intern'),
    ]

    STATUS_CHOICES =[
        ('ACTIVE','Active'),
        ('ON_LEAVE','On leave'),
        ('SUSPENDED','Suspended'),
        ('TERMINATED','Terminated'),
    ]

# identity

    user=models.OneToOneField(
        'User',
        on_delete=models.CASCADE,
        related_name='employee_profile',
        help_text="Linked Django authentication user account."
    )

    employee_id=models.CharField(
        max_length=20,
        unique=True,
        help_text="Human-readable ID shown on badges, e.g.'EMP-2024-001'."
    )
    first_name = models.CharField(
        max_length=100,
        help_text="Employee's legal first name."
    )
    last_name=models.CharField(
        max_length=100,
        help_text="Employee's legal surname."
    )
    email=models.EmailField(
        unique=True,
        help_text="Corporate email address used for all notifications."

    )
    phone_number=models.CharField(
        max_length=20,
        blank=True,
        help_text="Primary contact phone number.(International format recommended).",
        null=True
    )
    date_of_birth=models.DateField(
        null=True,
        blank=True,
        help_text="Used for age verification and HR compliance."
    )
    gender=models.CharField(
        max_length=20,
        choices=GENDER_CHOICES,
        blank=True,
        help_text="Employee's self-identified gender."
    )
    national_id=models.CharField(
        max_length=30,
        unique=True,
        blank=True,
        help_text="National ID card or passport number for payroll compliance."

    )
    address=models.TextField(
        blank=True,
        null=True,
        help_text="Full residentional address."
    )
    profile_photo=models.ImageField(
        upload_to='employees/photos/',
        blank=True,
        null=True,
        help_text="Staff profile photo (JPEG or PNG,max 2 MB).",
    )
    #EMPLOYMENT Details
    department=models.ForeignKey(
       'Department',
       on_delete=models.SET_NULL,
       null=True,
       blank=True,
       related_name='employees',
       help_text="The department this employee "
                 "currently belongs to."
   )
    position=models.ForeignKey(
        'Position',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='employees',
        help_text="Current job role/title within the company"
    )
    manager=models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='directs_reports',
        help_text="The employee's direct line manager. Null for top-level staff."
    )
    hire_date=models.DateField(
        help_text="Official start date of employment ."
    )
    end_date=models.DateField(
        null=True,
        blank=True,
        help_text="Terminate date. Null if currently employed."
    )
    employement_type=models.CharField(
        max_length=20,
        choices=EMPLOYMENT_CHOICES,
        default='FULL_TIME',
        help_text="the nature of employment contract."

    )
    status=models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ACTIVE',
        help_text="Current employee Status. Used by leave and attendance."

    )
    # financial
    salary=models.DecimalField(
        max_digits=12,
        decimal_places=2,
        blank=True,
        null=True,
        help_text="Current gross monthly salary in the company's base "
    )
    bank_account=models.CharField(
        max_length=50,
        blank=True,
        null=True,
        help_text="Bank account number for salary disbursement"

    )

    # Emergency Contact
    emergency_contact_name=models.CharField(
        max_length=100,
        blank=True,
        help_text="Full name of the person"
                  " to contact in an emergency"
    )
    #Leave Balance

    leave_balance=models.PositiveIntegerField(
        default=21,
        help_text="Number of annual leave days remaining."
                " Reset to Company policy value at start of each year."

    )
    # Metadata
    created_at =models.DateTimeField(auto_now_add=True),
    updated_at =models.DateTimeField(auto_now=True),

    class Meta:
        ordering= ['last_name','first_name']
        verbose_name='Employee'
        verbose_name_plural='Employees'
        indexes=[
            models.Index(fields=['last_name','first_name']),
            models.Index(fields=['email']),
            models.Index(fields=['status']),
        ]
    def __str__(self):
        return f'{self.employee_id} {self.full_name}'
    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'
    @property
    def years_of_service(self):
        from datetime import date
        end=self.end_date or date.today()
        return end.year - self.hire_date.year

    def save(self, *args, **kwargs):
        if not self.employee_id:
            from datetime import date
            year=date.today().year
            last=Employee.objects.order_by('-id').first()
            next_num= (last.id+1) if last else 1
            self.employee_id=f"EMP-{year}-{next_num:04d}"
        super().save(*args, **kwargs)

