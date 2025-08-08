from flask import Flask,render_template,request,redirect,send_from_directory
import SqlComandos
import os

app = Flask(__name__)

UPLOAD_FOLDER = r"C:\Users\sustu\OneDrive\Pictures\Programação\Python\Login e Register\assets\uploads"

# Rotas

@app.route("/")
def Home():
    return render_template("Home.html")

@app.route("/Perfil")
def Perfil():
    return render_template("Perfil.html")

@app.route("/Login")
def Login():
    return render_template("Login.html")

@app.route("/Register")
def Register():
    return render_template("Register.html")

@app.route("/upload", methods=['POST'])
def Upload():
    if 'image' not in request.files:
        return "Nenhum arquivo encontrado!", 400

    file = request.files['image']

    if file.filename == '':
        return "Nenhum arquivo selecionado!", 400

    if file:
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

    print("Arquivo Enviado com Sucesso")
    return "",205

@app.route("/Registrar",methods=["POST","GET"])
def Registrar():
    data = request.get_json();

    SqlComandos.Add(
        data["name"],
        data["cpf"],
        data["img"],
        data["senha"],
        data["gmail"],
        data["telefone"]
    );
    
    return render_template("Login.html")


@app.route('/files/<path:filename>')
def PlayMusic(filename):
    return send_from_directory(UPLOAD_FOLDER +  "\\",filename)

@app.route("/Select",methods=["GET"])
def mostrar():
    return SqlComandos.select_all()
if __name__ == "__main__":
    app.run(debug=True,port=7437)