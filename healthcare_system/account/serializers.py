from rest_framework import serializers
from account.models import CustomUser,Organization,Practice,Patient,Procedure,Claim,Payment


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model =CustomUser
        fields='_all_'


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=CustomUser
        fields ='_all_'

class OrganizationSerializer(serializers.ModelSerializer):
    class Meta:
        model=Organization
        fields='_all_'

class PracticeSerializer(serializers.ModelSerializer):
    class Meta:
        model=Practice
        fields='_all_'

class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model=Patient
        fields='_all_'

class ProcedureSerializer(serializers.ModelSerializer):
    class Meta:
        model=Procedure
        fields='_all_'

class ClaimSerializers(serializers.ModelSerializer):
    class Meta:
        model=Claim
        fields='_all_'
        
class PaymentSerializers(serializers.ModelSerializer):
    class Meta:
        model=Payment
        fields='_all_'