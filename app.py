from flask import Flask 
app=Flask(__name__)

class user():
    def __init__(self,user_name,email,password,is_admin,phone,age):
        self.user_name=user_name
        self.email=email
        self.password=password
        self.is_admin=is_admin
        self.phone=phone
        self.age=age
    
class book():
    def __init__(self,title,author,star,image_name):
        self.title=title
        self.author=author
        self.star=star
        self.image_name=image_name
