from django.shortcuts import render,redirect,get_object_or_404
from account.models import CustomUser
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from rest_framework import viewsets
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAuthenticated
from .serializers import UserSerializer,OrganizationSerializer,PracticeSerializer,PatientSerializer,ProcedureSerializer,ClaimSerializers,PaymentSerializers
from account.models import CustomUser,Organization,Practice,Patient,Procedure,Claim,Payment



class PracticeViewSet(viewsets.ModelViewSet):
    queryset=Practice.objects.all()
    serializer_class = PracticeSerializer
    authentication_classes=BasicAuthentication
    permission_classes =IsAuthenticated
    def get_queryset(self):
        return super().get_queryset()
    
    
class OrganizationViewSet(viewsets.ModelViewSet):
    queryset=Organization.objects.order_by('-created_at')
    serializer_class=OrganizationSerializer
    authentication_classes=BasicAuthentication
    permission_classes =IsAuthenticated

    def get_queryset(self):
        Practice.practice_users.all()
        return super().get_queryset()
    
class UserViewSet(viewsets.ModelViewSet):
    queryset=CustomUser.objects.all()
    serializer_class=UserSerializer
    authentication_classes=BasicAuthentication
    permission_classes =IsAuthenticated
    
class PatientViewSet(viewsets.ModelViewSet):
    queryset=Patient.objects.all()
    serializer_class =PatientSerializer
    authentication_classes=BasicAuthentication
    permission_classes =IsAuthenticated

class ProcedureViewSet(viewsets.ModelViewSet):
    queryset=Procedure.objects.all()
    serializer_class =ProcedureSerializer
    authentication_classes=BasicAuthentication
    permission_classes =IsAuthenticated

class ClaimViewSet(viewsets.ModelViewSet):
    queryset=Claim.objects.all()
    serializer_class = ClaimSerializers
    authentication_classes=BasicAuthentication
    permission_classes =IsAuthenticated

class PaymentViewSet(viewsets.ModelViewSet):
    queryset=Payment.objects.all()
    serializer_class =PaymentSerializers
    authentication_classes=BasicAuthentication
    permission_classes =IsAuthenticated
    
    

    







    



