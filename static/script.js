email_btn = document.getElementById('email-btn')
generate_btn = document.getElementById('text-btn')
query = document.getElementById('query')
email = document.getElementById('email')
gen_output = document.querySelector('.output-gen')
email_output = document.querySelector('.output-email')

outputs = document.querySelectorAll('.output')

outputs.forEach(element => {
    if (element.innerHTML==""){
        element.style.display='none'
    }

});

generate_btn.addEventListener('click',async(e)=>{
    e.preventDefault()
    try {
        gen_output.style.display='block'
        gen_output.innerHTML = "<strong>Processing...</strong>"
        response =await fetch("/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                query: query.value
            })
        })
        result = await response.json()
        html = result.html
        gen_output.innerHTML = html
    } catch (error) {
        gen_output.innerText = error.message
    }
})

email_btn.addEventListener('click',async(e)=>{
    e.preventDefault()
    email_output.style.display='block'
    email_output.innerHTML = "<strong>Processing...</strong>"
    try {
        response =await fetch("/summarize", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                email: email.value
            })
        })
        result = await response.json()
        html = result.summary
        email_output.innerHTML = html
    } catch (error) {
        email_output.innerText = error.message
    }
})