from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    is_prcticeadmin = models.BooleanField(default=False)
    
    def __str__(self):
        return self.username
    
class Organization(models.Model):
    name=models.CharField(max_length=150)
    user=models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='organization_users')
    region=models.CharField(max_length=200)
    created_at =models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Practice(models.Model):
    name =models.CharField(max_length=150)
    user =models.ForeignKey(CustomUser, on_delete=models.CASCADE,related_name='practice_users')
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='practices')
    practice_code =models.CharField
    created_at =models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Patient(models.Model):
    name =models.CharField(max_length=150,blank=True,null=True)
    father_name = models.CharField(max_length=150,blank=True,null=True)
    practice=models.ForeignKey(Practice, on_delete=models.CASCADE, related_name='practice_patients')
    organization=models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='organizations_users')
    address =models.TextField(blank=True,null=True)
    phone = models.CharField(max_length=100,blank=True,null=True)
    desease=models.CharField(max_length=150,blank=True, null=True)
    created_at =models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name
class Procedure(models.Model):
    patient_name=models.ForeignKey(Patient,on_delete=models.CASCADE, related_name='procedure_patients')
    desease_name=models.CharField(max_length=150,blank=True,null=True)
    blood_test = models.CharField(max_length=150,blank=True,null=True)
    x_ray=models.CharField(max_length=150,blank=True,null=True)
    consultation =models.CharField(max_length=150,blank=True,null=True)
    surgery = models.CharField(max_length=200,blank=True,null=True)
    created_at =models.DateTimeField(auto_now_add=True)
    total_amount =models.DecimalField(max_digits=30,decimal_places=2)

    def __str__(self):
        return self.desease_name
    
class Claim(models.Model):
    STATUS_CHOICE=(('pending','pending'),('successfull','succefull'),('apply','apply'))
    claim_code=models.CharField(max_length=150)
    procedure=models.ForeignKey(Procedure,on_delete=models.CASCADE,related_name='procedure_claims')
    patient=models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='claims_patients')
    choice=models.CharField(max_length=150,choices=STATUS_CHOICE,default='-')
    applyed_at =models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.claim_code
    

class Payment(models.Model):
    procedure=models.ForeignKey(Procedure,on_delete=models.CASCADE,related_name='payment_procedures')
    created_at = models.DateTimeField(auto_now_add=True)


    


    



    
    
     

# Create your models here.
