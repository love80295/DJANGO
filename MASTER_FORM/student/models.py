from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
def check_pin(value) :
    if len(str(value))!=6 :
        raise ValidationError('enter the 6 digit pin')
STATE_CHOICES = (
    ('Andaman and Nicobar Islands', 'Andaman and Nicobar Islands'),
    ('Andhra Pradesh', 'Andhra Pradesh'),
    ('Arunachal Pradesh', 'Arunachal Pradesh'),
    ('Assam', 'Assam'),
    ('Bihar', 'Bihar'),
    ('Chandigarh', 'Chandigarh'),
    ('Chhattisgarh', 'Chhattisgarh'),
    ('Dadra and Nagar Haveli and Daman and Diu', 'Dadra and Nagar Haveli and Daman and Diu'),
    ('Delhi', 'Delhi'),
    ('Goa', 'Goa'),
    ('Gujarat', 'Gujarat'),
    ('Haryana', 'Haryana'),
    ('Himachal Pradesh', 'Himachal Pradesh'),
    ('Jammu and Kashmir', 'Jammu and Kashmir'),
    ('Jharkhand', 'Jharkhand'),
    ('Karnataka', 'Karnataka'),
    ('Kerala', 'Kerala'),
    ('Ladakh', 'Ladakh'),
    ('Lakshadweep', 'Lakshadweep'),
    ('Madhya Pradesh', 'Madhya Pradesh'),
    ('Maharashtra', 'Maharashtra'),
    ('Manipur', 'Manipur'),
    ('Meghalaya', 'Meghalaya'),
    ('Mizoram', 'Mizoram'),
    ('Nagaland', 'Nagaland'),
    ('Odisha', 'Odisha'),
    ('Puducherry', 'Puducherry'),
    ('Punjab', 'Punjab'),
    ('Rajasthan', 'Rajasthan'),
    ('Sikkim', 'Sikkim'),
    ('Tamil Nadu', 'Tamil Nadu'),
    ('Telangana', 'Telangana'),
    ('Tripura', 'Tripura'),
    ('Uttar Pradesh', 'Uttar Pradesh'),
    ('Uttarakhand', 'Uttarakhand'),
    ('West Bengal', 'West Bengal'),
)
# Create your models here.
class Profile(models.Model) :
    name  = models.CharField(max_length=76)
    DOB = models.DateField(auto_now=False, auto_now_add=False)
    gender = models.CharField(max_length=1)
    locality  = models.CharField(max_length=75)
    city = models.CharField(max_length=100)
    pin = models.PositiveIntegerField(validators=[check_pin],help_text='enter only 6 digit code')
    state = models.CharField(choices=STATE_CHOICES , max_length=75)
    mobile = models.CharField(
        max_length=10,
        validators=[RegexValidator(regex=r'^\d{10}$')],
        help_text='enter 10 digit phone number'
    )
    email = models.EmailField()
    job_city = models.CharField(max_length=75)
    profile_image = models.ImageField(upload_to='Profileimg' , blank=True)
    my_file = models.FileField(upload_to='doc' , blank=True)


