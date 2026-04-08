from django.db import models

from django.contrib.auth.models import User


class Scheme(models.Model):

    dicount = models.IntegerField()
      
      
    def __str__(self):

        return str(self.dicount)
    
class Brochure(models.Model):
    
    Brochure_img  = models.ImageField(upload_to='Brochure', null = True , blank = True)

    title = models.CharField(max_length=100 , null = True , blank = True)

    def __str__(self):
        return str(self.title)

class Department(models.Model):
    DEPARTMENT_CHOICES = [
        ('software', 'Software'),
        ('multimedia', 'Multimedia'),
        ('accounting', 'Accounting'),
    ]
    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES)

    def __str__(self):
        return self.get_department_display()

class Courses(models.Model):

    course_name = models.CharField(max_length=100) 
    
    Syllabus = models.TextField()

    Duration = models.CharField(max_length=100)

    fees = models.IntegerField()

    miseellaneus_charge = models.IntegerField()

    Total_fees =  models.IntegerField(null = True , blank = True )

    Discount_fee = models.ForeignKey(Scheme,on_delete=models.CASCADE,null=True)

    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)

    Internship = models.BooleanField(default=False)

    Exam = models.CharField(max_length=100,null=True,blank=True)

    career_path = models.TextField(null=True,blank=True)

    target_audience = models.CharField(max_length=100,null=True,blank=True)

    Status_choice = [
        ('Active','Active'),
        ('Inactive','Inactive')
    ]

    Status = models.CharField(max_length=100, choices=Status_choice,default='Active')

    Certificate_Information = models.TextField(null=True)

    brochure_object = models.ForeignKey(Brochure,on_delete=models.CASCADE)

    def __str__(self):
    
        return str(self.course_name)


class Certificate(models.Model):

    title = models.CharField(max_length=100)

    certificate_img  = models.ImageField(upload_to="certificate",null = True , blank = True )

    description = models.TextField()

    def __str__(self):
    
        return str(self.title)

    

