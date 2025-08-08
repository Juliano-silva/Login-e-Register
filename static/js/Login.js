function Entrar() {
    var user = document.getElementById("usuario").value
    var senha = document.getElementById("senha").value
    var senha_conf = document.getElementById("senha_conf").value
    fetch("/Select").then((response) => response.json().then((dados) => {
        for(let element of dados){
            var User_match = element[1] === user || element[5] === user
            var password_pass = element[4] === senha && element[4] === senha_conf

            // Pegar o Id e Mandar Perfil#1

            if(User_match && password_pass){
                console.log("Perfil enviado");                
                location.href = `/Perfil#${element[0]}`
                return;
            }else if(User_match && !password_pass){
                console.log("Senha Errada");
                return;
            }
        }
    }))
}