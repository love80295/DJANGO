from django.shortcuts import render , HttpResponse
from django.http import JsonResponse
import httpx
import time
import asyncio
from asgiref.sync import sync_to_async , async_to_sync
# Create your views here.
# this is the synchronous view
def home(req) : 
    return HttpResponse("hello home page")

# async def home(req) :
#     return HttpResponse("hello home page")


# synchronous
# def sync_view(req) :
#     start_time = time.time()
#     responses = []
#     for _ in range(5) :
#         response = httpx.get("https://jsonplaceholder.typicode.com/posts")
#         responses.append(response.json())
#     end_time = time.time()
#     time_taken = end_time - start_time
#     return JsonResponse({
#         'status' : 'success',
#         "total_request" : 5,
#         "time_take" : f"{time_taken:.2f} seconds"
#     })
# #asynchronous 
# async def async_view(request):
#   start_time = time.time()

#   async with httpx.AsyncClient() as client:
#     tasks = [client.get("https://jsonplaceholder.typicode.com/posts") for _ in range(5)]
#     responses = await asyncio.gather(*tasks)
  
#   end_time = time.time()
#   time_taken = end_time - start_time
#   return JsonResponse({
#     'status':'success',
#     'total_request':5,
#     'time_taken': f"{time_taken:.2f} seconds"
#   })



# sync to async and Async to sync


# synchronous function

def my_sync_func(x) :
    return x*8;
async def Async_func() : # if i want to use sync function in async
    result = await sync_to_async(my_sync_func())(5)


