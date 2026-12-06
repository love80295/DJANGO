from django.shortcuts import render
from uc.models import UnderConstruction
class UnderConstructionMiddleware:
  def __init__(self, get_response):
    self.get_response = get_response
    print("one time initialization")

  def __call__(self, request):
    if request.user.is_staff :
      return self.get_response(request)
    uc_key = '123'
    if 'u' in request.GET and request.GET['u']==uc_key:
      request.session['bypass_maintainence'] = True
    if request.session.get('bypass_maintainence') :
      return self.get_response(request)
    try :
      uc = UnderConstruction.objects.first()
      if uc and uc.is_under_construction :
        return render(request , 'uc/underc.html')
    except:
      pass
    return self.get_response(request)