# Created on 24/10/2022
# Author: Constanza von Marees
#Student id: s3777909

from flask import Flask, render_template, request, url_for
# from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import key_config as keys
import boto3


app = Flask(__name__)

dynamodb = boto3.resource('dynamodb',
                    aws_access_key_id=keys.ACCESS_KEY_ID,
                    aws_secret_access_key=keys.ACCESS_SECRET_KEY,
                    aws_session_token=keys.AWS_SESSION_TOKEN)

from boto3.dynamodb.conditions import Key, Attr
# need to remove, only for reference
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
# db = SQLAlchemy(app)

# class Todo(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     content = db.Column(db.String(200), nullable=False)
#     completed = db.Column(db.DateTime, default=datetime.utcnow)
    
#     def __repr__(self) -> str:
#         return super().__repr__() 
#
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/signup', methods=['post'])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        
        table = dynamodb.Table('users')
        
        table.put_item(
                Item={
        'name': name,
        'email': email,
        'password': password
            }
        )
        msg = "Registration Complete. Please Login to your account !"
    
        return render_template('login.html',msg = msg)
    return render_template('index.html')


@app.route('/login',methods = ['post'])
def login():
    if request.method=='POST':
        
        email = request.form['email']
        password = request.form['password']
        
        table = dynamodb.Table('users')
        response = table.query(
                KeyConditionExpression=Key('email').eq(email)
        )
        items = response['Items']
        name = items[0]['name']
        print(items[0]['password'])
        if password == items[0]['password']:
            
            return render_template("home.html",name = name)
    return render_template("login.html")

@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/logout')
def logout():
    #save user info in db before logging out? 
    return render_template('index.html')

if __name__ == "__main__":
    app.run(debug = True)
    
    