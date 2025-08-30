from app import app ,user,book
from flask import request ,render_template,session
import requests,json,os,time,random
from dotenv import load_dotenv
from datetime import timedelta
# get variable
load_dotenv()
app.secret_key=os.getenv("secret_key")
app.permanent_session_lifetime =timedelta(days=30)
url=os.getenv("url")
url_book=os.getenv("url_book")
key=os.getenv("key")
storage_url=os.getenv("storage_url")
anon_key=os.getenv("anon_key")
headres={
    "apikey": key,
    "Authorization": f"Bearer {key}",
    "Content-Type": "application/json",
    "Prefer": "return=representation"
}
#star functions
def get_user():
    response=requests.get(url,headers=headres)
    users=response.json()
    return users

def get_data():
    response=requests.get(url_book,headers=headres)
    books=response.json()
    return books


def login__(users,user_name,password):
    for user in users :
        if user_name == user["user_name"] and password==user["password"]:
            session.clear()
            session.permanent= True
            session["is_admin"]=user['is_admin']
            session["loged_in"]=True
            session["user_name"]=user_name
            return True
    return False

def creat_user(user_name,password,email,is_admin,phone,age):
    users=get_user()
    for put_user in users :
        if user_name == put_user["user_name"]:
            return False
    declare=user(user_name,email,password,is_admin,phone,age)
    new_user={
        "user_name":declare.user_name,
        "email":declare.email,
        "password":declare.password,
        "is_admin":declare.is_admin,
        "phone":declare.phone,
        "age":declare.age
    }
    response=requests.post(url,headers =headres,data=json.dumps(new_user))
    if response.status_code == 201 or response.status_code == 200:
        return True

def post_book_in_db(title,author,star,image):
    try:
        image_name=storage(image)
        if image_name == False:
            return False
        declare=book(title,author,star,image_name)
        new_book={
            "title":declare.title,
            "author":declare.author,
            "star":declare.star,
            "image":declare.image_name
        }
        response=requests.post(url_book,headers =headres,data=json.dumps(new_book))
        if response.status_code == 201:
            return True
        else:
            return False
    except Exception as e:
        print(e)
        return False
    
def storage(image):
    rand=int(time.time())
    image_name = str(rand)+"_"+image.filename
    content_type = image.mimetype
    image_bytes = image.read()
    url = f"{storage_url}/storage/v1/object/book/{image_name}"
    headers = {
        "Authorization": f"Bearer {anon_key}",
        "apikey":anon_key,                     
        "Content-Type": content_type
    }
    response = requests.post(url, headers=headers, data=image_bytes)
    if response.status_code in (200, 201):
        print("Image uploaded successfully.")
        return f"https://cslhsjcvbaokmhzznfjd.supabase.co/storage/v1/object/public/book/{image_name}"
    else:
        return False

def data_comper():
    data =get_data()
    bests=[]
    news=[]
    talabs=[]
    light =len(data)
    if light < 10 :
        news= data[ - int(light) ::]
        news=news[::-1]
    else :
        news=data[-10::]
    for book in data :
        if float (book["star"]) >= 3.5:
            bests.append(book)
    talabs=random.choices(data,k=4)
    result =[bests, news,talabs]
    return result
    
@app.route("/search",methods=["POST","GET"])
def search():
    data =get_data()
    if request.method=="POST":
        results=[]
        mot_search = request.form.get("search")
        if not mot_search or mot_search ==" ":
            mot_search="nul"
        print(mot_search)
        for eq in data :
            if mot_search in eq['title'] :
                results.append(eq)
    return render_template('htmx/search.html',results=results)