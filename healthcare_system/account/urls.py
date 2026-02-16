from django.urls import path
from rest_framework.routers import DefaultRouter
from account.views import PracticeViewSet,OrganizationViewSet,UserViewSet,PatientViewSet,ProcedureViewSet,ClaimViewSet,PaymentViewSet

router=DefaultRouter()
router.register(r'Practice',PracticeViewSet)
router.register(r'Organization',OrganizationViewSet)
router.register(r'CustomUser',UserViewSet)
router.register(r'Patient',PatientViewSet)
router.register(r'Procedure',ProcedureViewSet)
router.register(r'Claim',ClaimViewSet)
router.register(r'Payment',PaymentViewSet)



urlpatterns = [
    path('',PracticeViewSet.as_view,name='PracticeViewSet'),
    path('organization/',OrganizationViewSet.as_view,name='organizationView'),
    path('user/',UserViewSet.as_view,name='UserView'),
    path('patient/',PatientViewSet.as_view,name='patientview'),
    path('procedure/',ProcedureViewSet.as_view,name='ProcedureView'),
    path('claim/',ClaimViewSet.as_view,name='ClaimView'),
    path('payment/',PaymentViewSet.as_view,name='PaymentView'),

]
