var nome = document.getElementById("name")
var senha = document.getElementById("senha")
var gmail = document.getElementById("gmail")
var telefone = document.getElementById("telefone")
var cpf = document.getElementById("cpf")


const form = document.getElementById('form');
const img = document.getElementById("image");

form.addEventListener("submit",function(event){
    event.preventDefault()

    if (img.files && img.files.length > 0) {
        const file_img = img.files[0]
        $.ajax({
            url:"/Registrar",
            type:"POST",
            contentType: "application/json",
            data:JSON.stringify({
                img:file_img.name,
                name:nome.value,
                senha:senha.value,
                gmail:gmail.value,
                telefone:telefone.value,
                cpf:cpf.value
            })
        })
    form.reset()
}
})