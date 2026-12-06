from django.core.management.base import BaseCommand
import uvicorn
class Command(BaseCommand) :
    help = "run the Django application with uvicorn"
    def handle(self , *args , **options):
        uvicorn.run("Asysnc_server_2.asgi:application" , host = "127.0.0.1" , port=8000 , reload = True) 