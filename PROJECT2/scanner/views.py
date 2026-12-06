from django.shortcuts import render
from .models import QRCode
import qrcode
from django.core.files.storage import FileSystemStorage
from io import BytesIO
from django.core.files.base import ContentFile
from django.conf import settings
from pathlib import Path
# from pyzbar.pyzbar import decode
# from PIL import Image


# Create your views here.
def generate_qr(req) :
    qr_image_url = None
    if req.method == 'POST' :
        mobile_number = req.POST.get('mobile_number')
        data = req.POST.get('qr_data')
        if not mobile_number or len(mobile_number) != 10 or not mobile_number.isdigit() :
            return render(req , 'scanner/generate.html' , {'error' : 'Mobile Number is not valid'})
        # generate QR code
        qr_content = f"{data}|{mobile_number}"
        qr = qrcode.make(qr_content)
        qr_image_io  = BytesIO() # creates Byte Io streams
        qr.save(qr_image_io , format='PNG')
        qr_image_io.seek(0) # reset the position of the streame
        # define the locattions of the qr code images
        qr_storage_paths = settings.MEDIA_ROOT / 'qr_codes'
        fs = FileSystemStorage(location=qr_storage_paths , base_url='/media/qr_codes/')
        filename = f"{data}_{mobile_number}.png"
        qr_image_content = ContentFile(qr_image_io.read() , name = filename)
        file_path = fs.save(filename , qr_image_content)
        qr_image_url = fs.url(file_path)
        # save qr code data and mobile number into the database
        QRCode.objects.create(data = data , mobile_number = mobile_number)

    return render(req , 'scanner/generate.html' , {'qr_image_url' : qr_image_url})
def scan_qr(req) :
    # result = None
    # if req.method == 'POST' and req.FILES.get('qr_image') :
    #     mobile_number = req.POST.get('mobile_number')
    #     qr_image = req.FILES['qr_image']
    #     # validate mobile number 
    #     if not mobile_number or len(mobile_number) != 10 or not mobile_number.isdigit() :
    #         return render(req , 'scanner/scan.html' , {'error' : 'Mobile Number is not valid'})
    #     # save the uploaded image
    #     fs = FileSystemStorage()
    #     filename = fs.save(qr_image.name , qr_image)
    #     image_path = Path(fs.location) / filename
    #     try :
    #         # open the image and decode it 
    #         image = Image.open(image_path)
    #         decoded_objects = decode(image)
    #         if decoded_objects :
    #             # get data from 1st decoded objects
    #             qr_content = decoded_objects[0].data.decode('utf-8').strip()
    #             qr_data , qr_mobile_number = qr_content.split('|')
    #              # check if the data is available in the qrCode model with respecttive mobile number
    #             qr_entry = QRCode.objects.filter(data = qr_data , mobile_number = qr_mobile_number).first()            
    #             if qr_entry and qr_mobile_number==mobile_number :
    #                 result = 'Scan Success'
    #                 # delete the specific qr code enttry form the database
    #                 qr_entry.delete()
    #                 # delete the QR code image as well
    #                 qr_image_path = settings.MEDIA_ROOT / 'qr_codes' / f"{qr_data}_{qr_mobile_number}.png"
    #                 if qr_image_path.exists() :
    #                     qr_image_path.unlink()
    #                 # delete the uplooaded image from the modia folder
    #                 if image_path.exists() :
    #                     image_path.unlink()
    #             else :
    #                  result = "scan failed , invalid qr or mismatch mobile number "
    #         else :
    #             result = "no QR code detected"              
    #     except Exception as e:
    #         result = f"error processing the image : {str(e)}"
    #     finally :
    #         # ensures the uploaded image is deleted
    #         if image_path.exists() :
    #             image_path.unlink()

    return render(req , 'scanner/scan.html' , {'result' : result})
