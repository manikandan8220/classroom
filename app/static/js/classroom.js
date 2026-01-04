let localStream;
let mediaRecorder;
let recordedChunks = [];
let micOn = true;
let camOn = true;

/* ===== TIMER ===== */
let timerInterval;
let seconds = 0;

/* ===== CAMERA AUTO START ===== */
async function startCamera(){
    localStream = await navigator.mediaDevices.getUserMedia({
        video:true,
        audio:true
    });
    document.getElementById("localVideo").srcObject = localStream;
}
startCamera();

/* ===== MIC ===== */
function toggleMic(){
    micOn = !micOn;
    localStream.getAudioTracks()[0].enabled = micOn;
    document.getElementById("micIcon").innerText = micOn ? "mic" : "mic_off";
}

/* ===== CAMERA ===== */
function toggleCamera(){
    camOn = !camOn;
    localStream.getVideoTracks()[0].enabled = camOn;
    document.getElementById("camIcon").innerText = camOn ? "videocam" : "videocam_off";
}

/* ===== SCREEN SHARE ===== */
async function shareScreen(){
    const screenStream = await navigator.mediaDevices.getDisplayMedia({video:true});
    document.getElementById("localVideo").srcObject = screenStream;

    screenStream.getVideoTracks()[0].onended = () => {
        document.getElementById("localVideo").srcObject = localStream;
    };
}

/* ===== RECORDING ===== */
function toggleRecording(){
    if(!mediaRecorder){
        mediaRecorder = new MediaRecorder(localStream);
        mediaRecorder.ondataavailable = e => recordedChunks.push(e.data);
        mediaRecorder.onstop = saveRecording;
        mediaRecorder.start();

        startTimer();
        document.getElementById("recordIcon").style.color = "red";
    }else{
        mediaRecorder.stop();
        mediaRecorder = null;
        stopTimer();
        document.getElementById("recordIcon").style.color = "white";
    }
}

function saveRecording(){
    const blob = new Blob(recordedChunks,{type:"video/webm"});
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "class-recording.webm";
    a.click();
    recordedChunks = [];
}

/* ===== TIMER FUNCTIONS ===== */
function startTimer(){
    seconds = 0;
    timerInterval = setInterval(()=>{
        seconds++;
        let min = String(Math.floor(seconds/60)).padStart(2,"0");
        let sec = String(seconds%60).padStart(2,"0");
        document.getElementById("recordTimer").innerText = `⏺ ${min}:${sec}`;
    },1000);
}

function stopTimer(){
    clearInterval(timerInterval);
    document.getElementById("recordTimer").innerText = "⏺ 00:00";
}

/* ===== LEAVE ===== */
function leaveClass(){
    localStream.getTracks().forEach(t => t.stop());
    window.location.href="/dashboard";
}

/* ===== CHAT ===== */
function sendMessage(){
    const msg = document.getElementById("msg");
    if(!msg.value.trim()) return;

    const chat = document.getElementById("chatMessages");
    const p = document.createElement("p");
    p.innerHTML = `<b>You:</b> ${msg.value}`;
    chat.appendChild(p);

    msg.value="";
    chat.scrollTop = chat.scrollHeight;
}

/* ===== FILE SHARE ===== */
function shareFile(){
    const fileInput = document.getElementById("fileInput");
    const file = fileInput.files[0];
    if(!file) return;

    const chat = document.getElementById("chatMessages");
    const url = URL.createObjectURL(file);

    let html = `<b>You shared:</b> `;
    if(file.type.startsWith("image")){
        html += `<img src="${url}" style="max-width:100%;border-radius:10px;">`;
    }else{
        html += `<a href="${url}" download>${file.name}</a>`;
    }

    const p = document.createElement("p");
    p.innerHTML = html;
    chat.appendChild(p);

    fileInput.value="";
    chat.scrollTop = chat.scrollHeight;
}

/* ===== EMOJI ===== */
function toggleEmoji(){
    const panel = document.getElementById("emojiPanel");
    panel.style.display = panel.style.display === "block" ? "none" : "block";
}

document.getElementById("emojiPanel").addEventListener("click",e=>{
    if(e.target.innerText){
        document.getElementById("msg").value += e.target.innerText;
    }
});
