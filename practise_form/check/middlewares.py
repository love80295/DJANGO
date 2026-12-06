class First:
    def __init__(self , get_response):
        self.get_response = get_response
    def __call__(self , request):
        print("this is before the view executed")
        response = self.get_response(request)
        print("this is after the view executed")
        return response