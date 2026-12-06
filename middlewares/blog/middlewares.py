def my_fun_middleware(get_response) :
    print("this is only one time")

    def my_func(request) :
        print("this is before view")
        response = get_response(request)
        print("this is after the view")
        return response
    return my_func