
from flask import Flask, render_template, redirect, url_for,request
import random
import time
import pymysql

app = Flask(__name__)

@app.route('/')

def home():

    return redirect(url_for('index'))
 
@app.route('/index')

def index():

    
    return render_template('index/index.html')

@app.route('/game')

def game():
    name = request.args.get('name')
    password = request.args.get('password')
    if name == '' or password == '':
        return redirect(url_for('index'))
    print(name,password)
    return render_template('game/game.html')

app.run(debug=True)


