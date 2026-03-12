
from django.shortcuts import render
class my_middleware(object):
    def __init__(self, get_response):
        self.get_response = get_response
        print("server start")

    def __call__(self, request):
        print("before view")
        return render(request, 'app/under.html')
    print("after view")