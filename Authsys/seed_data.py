from faker import Faker
import os 
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE","Authsys.settings")
django.setup()


from main.models import Catagory # this does not work because we say to python find the folder api we does not say that where to find
# so we need to tell python find the file in the given path if it does not specify then it on find the in libs and site-packeges 

fake=Faker()

instance_catagories=[]
catagories=['food',"Travel","Lifestyle","Health&Fitness","Finance","Technology","Parenting","Education"]

for data in catagories:
    catagory=Catagory(
        name=data
    )
    instance_catagories.append(catagory)

Catagory.objects.bulk_create(instance_catagories)

