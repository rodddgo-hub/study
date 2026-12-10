from flask import Blueprint,render_template, redirect, url_for, request, jsonify
import json

client_route = Blueprint('client', __name__)

db = "C:/Users/user/Desktop/PYTHON/y1.restapi_w_flask-writinginjson/pessoas.json"
    #return render_template('index.html')

def _carregar_pessoas():
    try:
        with open(db, 'r', encoding='utf-8') as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

@client_route.route('/')
def list_clients():
    return render_template('clients.html',req_dict=_carregar_pessoas())
    
    
@client_route.route('/new', methods=['GET','POST'])
def create_clients():
    if request.method == 'POST':
        resp_email = request.form['username']
        resp_nome = request.form['nome']
        result_json = {resp_email: resp_nome}

        if not resp_email or not resp_nome:
            return jsonify(
                        {
                        "status-code": 404,
                        "message": "try to add an username or a name"
                        }
                    )

        try:
            with open(db, "r+", encoding='utf-8') as arquivo:
                json_to_dict = _carregar_pessoas()

                json_att = json_to_dict
                json_att['pessoas'].update(result_json)

                    
                arquivo.seek(0)
                arquivo.truncate() 
                    
                json.dump(json_to_dict, arquivo)
                
                cliente_dict = json_to_dict

                return jsonify(
                    {
                    "user": resp_nome,
                    "status-code": 200,
                    "message": "user was added"
                    })

        except Exception as e:
            return jsonify(
                    {
                    "status-code": 404,
                    "message": e
                    })
            
        return redirect(url_for('clients'))
    return redirect(url_for('clients',req_dict=_carregar_pessoas()))

@client_route.route('/exclude/<email>', methods=['DELETE'])
def del_clients(email):
    if request.method == 'DELETE':
        print(email)

        try:
            with open(db, "r+", encoding='utf-8') as arquivo:
                json_to_dict = _carregar_pessoas()

                json_att = json_to_dict
                json_att['pessoas'].pop(email)

                    
                arquivo.seek(0)
                arquivo.truncate() 
                    
                json.dump(json_to_dict, arquivo)
                
                cliente_dict = json_to_dict

                return jsonify(
                    {
                    "user-removed": email,
                    "status-code": 200,
                    "message": "user was removed"
                    })

        except Exception as e:
            return jsonify(
                    {
                    "status-code": 404,
                    "message": e
                    })
        

        

 