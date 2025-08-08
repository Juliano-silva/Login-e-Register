var img_card = document.getElementById("img_card")
var name_card = document.getElementById("name_card")
var gmail_card = document.getElementById("gmail_card")
var telefone_card = document.getElementById("telefone_card")
var cpf_card = document.getElementById("cpf_card")

fetch("/Select").then((response) => response.json().then((dados) => {
    for(let element of dados){
        var url = String(location.href).split("#")[1]
        if(element[0] == url){
            img_card.src = `files/${element[3]}`
            name_card.innerText = element[1]
            gmail_card.innerText = element[5]
            telefone_card.innerText = element[6]
            cpf_card.innerText = element[2]
        }        
    }}))