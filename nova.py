<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NOVA: Gelecek Senaryosu Analizi</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    <style>
        :root { --bg: #0b141d; --side: #161b22; --accent: #7d5fff; --text: #e6edf3; }
        body, html { margin: 0; padding: 0; height: 100%; font-family: 'Segoe UI', sans-serif; background: var(--bg); color: var(--text); overflow: hidden; }
        .app-container { display: flex; height: 100vh; }
        .sidebar { width: 260px; background: var(--side); border-right: 1px solid #30363d; display: flex; flex-direction: column; padding: 20px; flex-shrink: 0; }
        .sidebar h2 { font-size: 1.1rem; color: var(--accent); margin-bottom: 20px; }
        .history-item { padding: 10px; background: #21262d; border-radius: 6px; font-size: 0.8rem; margin-bottom: 8px; border-left: 3px solid var(--accent); }
        .main-content { flex: 1; display: flex; flex-direction: column; position: relative; }
        
        /* GÖRSELDEKİ ONBOARDING TASARIMI */
        #onboarding { position: absolute; inset: 0; background: var(--bg); z-index: 10; display: flex; justify-content: center; align-items: center; overflow-y: auto; padding: 20px; }
        .setup-card { background: #1c2128; padding: 40px; border-radius: 20px; width: 100%; max-width: 600px; text-align: center; box-shadow: 0 10px 40px rgba(0,0,0,0.5); }
        h1 { font-size: 2.5rem; letter-spacing: 5px; margin-bottom: 5px; }
        .subtitle { opacity: 0.6; margin-bottom: 30px; }
        .label { color: var(--accent); font-weight: bold; font-size: 0.8rem; margin-top: 20px; display: block; text-transform: uppercase; }
        textarea, input { width: 100%; background: #0d1117; border: 1px solid #30363d; color: white; padding: 15px; border-radius: 10px; margin-top: 10px; }
        
        /* SENARYO BUTONLARI */
        .scenario-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin-top: 15px; }
        .sc-btn { background: #21262d; border: 1px solid #30363d; color: white; padding: 20px; border-radius: 12px; cursor: pointer; transition: 0.3s; }
        .sc-btn:hover { border-color: var(--accent); background: #2d333b; }
        .sc-btn i { font-size: 1.5rem; color: var(--accent); margin-bottom: 10px; display: block; }
        .sc-btn span { display: block; font-weight: bold; }
        .sc-btn small { opacity: 0.6; font-size: 0.7rem; }

        .chat-container { flex: 1; padding: 30px; overflow-y: auto; display: flex; flex-direction: column; gap: 15px; }
        .msg { max-width: 75%; padding: 15px; border-radius: 15px; font-size: 0.95rem; line-height: 1.5; }
        .msg.user { align-self: flex-end; background: var(--accent); color: white; border-bottom-right-radius: 2px; }
        .msg.nova { align-self: flex-start; background: #30363d; color: white; border-bottom-left-radius: 2px; }
        
        .input-box { padding: 20px; background: var(--side); display: flex; gap: 15px; align-items: center; border-top: 1px solid #30363d; }
        .action-btn { background: none; border: none; color: var(--accent); font-size: 1.5rem; cursor: pointer; }
        .hidden { display: none !important; }
    </style>
</head>
<body>

<div class="app-container">
    <aside class="sidebar">
        <h2><i class="fas fa-history"></i> NOVA GEÇMİŞ</h2>
        <div id="historyList"></div>
    </aside>

    <main class="main-content">
        <div id="onboarding">
            <div class="setup-card">
                <h1>NOVA</h1>
                <p class="subtitle">Gelecek Senaryosu Analizi</p>
                
                <span class="label">HAYATINDAKİ BÜYÜK KARAR NEDİR?</span>
                <textarea id="userDecision" placeholder="Örn: İşimden istifa edip kendi şirketimi kurmalı mıyım?"></textarea>

                <span class="label">HANGİ GELECEK VERSİYONUNLA KONUŞMAK İSTERSİN?</span>
                <div class="scenario-grid">
                    <button class="sc-btn" onclick="startNova('Best Case', 'En mutlu ve başarılı sen')">
                        <i class="fas fa-sparkles"></i>
                        <span>Best Case</span>
                        <small>En mutlu ve başarılı sen</small>
                    </button>
                    <button class="sc-btn" onclick="startNova('Worst Case', 'Pişman ve zorlanan sen')">
                        <i class="fas fa-cloud-showers-heavy"></i>
                        <span>Worst Case</span>
                        <small>Pişman ve zorlanan sen</small>
                    </button>
                    <button class="sc-btn" style="grid-column: span 2;" onclick="startNova('Most Likely', 'Gerçekçi ve dengeli sen')">
                        <i class="fas fa-balance-scale"></i>
                        <span>Most Likely</span>
                        <small>Gerçekçi ve dengeli sen</small>
                    </button>
                </div>
            </div>
        </div>

        <div class="chat-container" id="chatBox"></div>
        <div class="input-box">
            <button class="action-btn" id="micBtn"><i class="fas fa-microphone"></i></button>
            <input type="text" id="userInput" placeholder="Nova'ya bir şeyler sor...">
            <button class="action-btn" onclick="sendMessage()"><i class="fas fa-paper-plane"></i></button>
        </div>
    </main>
</div>

<script>
    let currentScenario = "";

    function startNova(sc, desc) {
        const decision = document.getElementById('userDecision').value;
        if(!decision) return alert("Lütfen kararını yaz!");

        currentScenario = sc;
        document.getElementById('onboarding').classList.add('hidden');
        
        const item = document.createElement('div');
        item.className = 'history-item';
        item.innerHTML = `<strong>${sc}</strong><br><small>${decision}</small>`;
        document.getElementById('historyList').prepend(item);

        addMsg("nova", `Selam! Ben senin '${decision}' kararın sonrası oluşan ${sc} (${desc}) geleceğinden geliyorum. Neyi bilmek istersin?`);
    }

    async function sendMessage() {
        const input = document.getElementById('userInput');
        const text = input.value.trim();
        if(!text) return;
        addMsg("user", text);
        input.value = "";

        try {
            const response = await fetch('http://127.0.0.1:8000/ask', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ prompt: `[Senaryo: ${currentScenario}] Kullanıcı mesajı: ${text}` })
            });
            const data = await response.json();
            addMsg("nova", data.reply);
        } catch (e) {
            addMsg("nova", "Bağlantı Hatası: Lütfen CMD üzerinden app.py sunucusunu çalıştır.");
        }
    }

    function addMsg(sender, text) {
        const box = document.getElementById('chatBox');
        const div = document.createElement('div');
        div.className = `msg ${sender}`;
        div.innerText = text;
        box.appendChild(div);
        box.scrollTop = box.scrollHeight;
    }

    const micBtn = document.getElementById('micBtn');
    if ('webkitSpeechRecognition' in window) {
        const rec = new webkitSpeechRecognition();
        rec.lang = 'tr-TR';
        micBtn.onclick = () => { rec.start(); micBtn.style.color = 'red'; };
        rec.onresult = (e) => {
            document.getElementById('userInput').value = e.results[0][0].transcript;
            micBtn.style.color = '#7d5fff';
            sendMessage();
        };
    }
</script>
</body>
</html>