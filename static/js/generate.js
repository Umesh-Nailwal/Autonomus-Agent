const form = document.getElementById("message-form")
const sendButton = form.querySelector('.send-button');
const messageList = document.getElementById('message-list');
const welcomeMessage = document.querySelector('.welcome-message');
const input = document.getElementById('message-input');

function init_chat(){
form.addEventListener("submit", (event) =>{
    event.preventDefault();
    const message = input.value.trim();
    const formdata = new FormData(form)
    if (!message) return;
    // show the user messages
    const bubble = document.createElement('div');
    bubble.className = 'sent-message';
    bubble.innerHTML = `${message}`
    messageList.appendChild(bubble);
    // hide the welcome notice 
    if(!welcomeMessage.classList.contains('is-hidden')){
        welcomeMessage.classList.add('is-hidden');
    }
    input.scrollIntoView({ behavior: 'smooth', block: 'end' });
    // format the textarea of input
    input.value = '';
    input.style.height = 'auto';
    sendButton.disabled = true;
    input.focus();
    // send request to the llm
    fetch("/api/generate", {
        method: 'POST',
        body: formdata
    }).then(res => {
        
        if (!res.ok){
            throw new Error(`Server Responded with: ${res.status}-${res.body}`)
        }
        return res.json()
    } )
    .then(data=>{
        // checks for error and shows to the user
        if(data.error){
            let message = document.createElement('div')
            message.className = 'receive-message'
            message.innerHTML = `<span class="error-text">${data.message}</span>`
            messageList.append(message)
            message.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
        // checks for success and shows the message to the user
        if(data.ok){
            let message = document.createElement('div')
            message.className = 'receive-message'
            let llm_reply= marked.parse(data.message)
            message.innerHTML = `${(llm_reply)}`
            messageList.append(message) 
            message.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    })
    .catch(err=>{
        console.error(`Error: ${err}`)
    })
});
};

export {init_chat, form, sendButton, input};