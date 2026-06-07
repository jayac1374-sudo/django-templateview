from django.shortcuts import render

# Create your views here.
from django.views.generic import TemplateView

from django.http import HttpResponse
from app.forms import *
class RenderData(TemplateView):
    template_name='RenderData.html'

    def get_context_data(self,**kwargs):
        ECDO=super().get_context_data(**kwargs)
        ECDO['name']='chandra'
        ECDO['age']=23
        ECDO['ESFO']=TopicMF()
        return ECDO

    def post(self,request):
        SFDO=TopicMF(request.POST)
        if SFDO.is_valid():
            SFDO.save()
            return HttpResponse('Data inserted')
        
class InsertByTV(TemplateView):
    template_name='InsertByTV.html'
    def get_context_data(self, **kwargs):
        ECDO = super().get_context_data(**kwargs)
        ECDO['ETMFO']=TopicMF()
        return ECDO
    def post(self,request):
        TMFDO=TopicMF(request.POST)
        if TMFDO.is_valid():
            TMFDO.save()
            return HttpResponse('created')
        else:
            return HttpResponse('Invalid data')


