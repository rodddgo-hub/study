from flask import Flask, flash, request, render_template, redirect, url_for
from routes.home import home_route
from routes.client import client_route

import json
import random

app = Flask(__name__)
app.register_blueprint(home_route)
app.register_blueprint(client_route, url_prefix='/clients')
db = "C:/Users/user/Desktop/PYTHON/y1.restapi_w_flask-writinginjson/pessoas.json"

#<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
#<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>

app.run(debug=True, host='0.0.0.0')


