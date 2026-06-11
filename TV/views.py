from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from TV.models import *
from TV.forms import *
from django.views.generic import TemplateView


class RenderData(TemplateView):
    template_name='RenderData.html'
    def get_context_data(self, **kwargs):
        ECDO=super().get_context_data(**kwargs)
        ECDO['name']='Vinoth'
        ECDO['age']=22
        return ECDO
    
class RenderFrom(TemplateView):
    template_name='RenderFrom.html'
    def get_context_data(self, **kwargs):
        ECDO=super().get_context_data(**kwargs)
        ECDO['form']=TopicForm()
        return ECDO
    
    def post(self,request):
        form_data=TopicForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            return HttpResponse('Data is inserted')
        else:
            return HttpResponse('Data is not inserted')

