from flask import Flask,render_template,request,redirect,url_for,session
from CRUDS import search ,data_comper,get_user ,login__ ,creat_user,post_book_in_db,get_data
from app import app ,book
import os

@app.route("/",methods=["POST","GET"])
def home():
    print(session)
    tata= data_comper()
    bests=tata[0]
    news=tata[1]
    talabs=tata[2]
    return render_template("index.html",bests=bests,talabs=talabs,news=news)
@app.route("/add_book",methods=["POST","GET"])
def add_book():
    message=""
    if not session.get("loged_in"):
        return "you are not logged in"
    if not session.get("is_admin"):
        return "<h1>you are not admin</h1>"
    if request.method=="POST":
        title=request.form["title"]
        author=request.form["author"]
        star=request.form["star"]
        image=request.files["file"]
        star=float(star)
        result =post_book_in_db(title,author,star,image)
        if result == True:
            message="book added successfuly"
        else:
            message="error book not added"
    return render_template("add_book.html",message=message)
@app.route("/logout")
def logout():
    message__="لقد قمة بتسجيل الخروج للتو "
    session.clear()
    print(session)
    return redirect(url_for("login", message__=message__))
@app.route("/profile",methods=["POST","GET"])
def profile():
    message=""
    users=get_user()
    if "user_name" in session:
        user_name=session["user_name"]
        for user in users :
            if user["user_name"]==user_name:
                email=user["email"]
                is_admin=user["is_admin"]
                phone=user["phone"]
                age=user["age"]
                user_data=[user_name,email,is_admin,phone,age]
                return render_template("profile.html",user_data=user_data)
    else:
        message="you are not logged in"
        return redirect(url_for("login",message=message))
    return render_template("profile.html")

@app.route("/login",methods=["GET","POST"])
def login():
    message=""
    if request.method=="POST" :
        user_name=request.form.get("user_name")
        password=request.form.get("password")
        users=get_user()
        configue=login__(users,user_name,password)
        if configue != True:
            message="no loged in "
        else:
            return redirect(url_for("home" or "profile"))
    return render_template("login.html",message=message)
    
@app.route('/creat_acont',methods=["POST","GET"])
def creat_acont():
    message=""
    if request.method=="POST":
        user_name=request.form.get("user_name")
        password=request.form.get("password")
        email=request.form.get("email")
        age=request.form.get("age")
        phone=request.form.get("phone")
        is_admin=False
        new_user=creat_user(user_name,password,email,is_admin,phone,age)
        if new_user ==True:
            return redirect(url_for("login"))
        else:
            message="user name is used "
    return render_template("creat.html",message=message)

@app.route('/info',methods=["POST","GET"])
def info():
    id = request.form.get("id")
    if id == "" or id is None:
        return "pise id "
    id = int(id)
    books=get_data()
    for b in books:
        if b["id"] == id:
            book=b
            print(book)
            return render_template("info.html",book=book)
        else:
            b="not found"
    return b

if __name__ == "__main__":
    app.run(port=5000, host="0.0.0.0" ,debug=True)