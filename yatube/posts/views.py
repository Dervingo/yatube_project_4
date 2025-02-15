from django.shortcuts import render
from django.http import HttpResponse


def index(requect):
    return HttpResponse('The start page')
