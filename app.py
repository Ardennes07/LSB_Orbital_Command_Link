from flask import Flask, render_template_string, request, jsonify, url_for
import random
import time
import datetime
import os

app = Flask(__name__)

# ==========================================
# 1. SIDEBAR / HEADER LOGO (The Original Vertical One)
# ==========================================
SIDEBAR_LOGO = r"""                     
                                                   
      @.  *@%                                     
    @  -  -@@@   @@@@.     *@@@@@.  @@@@@@@@      
   %   @@@+ @@@  @@@@.    @@@@@@@@. @@@@@@@@@     
       @    @@@@ @@@@.    @@@# @@@@ @@@@.@@@@:    
  @  @+%@@@.@@@@ @@@@.    @@@@:     @@@@ .@@@.    
  @%  +@@@@@  #+#@@@@.    @@@@@@@=  @@@@@@@@@     
  @   @@@@@@-  :@@@@@.     @@@@@@@@ @@@@@@@@@     
  @   @@@@@@+  .@@@@@.       :@@@@@ @@@@ :@@@*    
  -@  #@@@@@  +@#@@@@-:::-@@@- @@@@ @@@@  @@@@    
  @  @:@@@@:%# % @@@@@@@@ @@@@@@@@@ @@@@@@@@@*    
  .  @@@@@@@@  @ @@@@@@@@ *@@@@@@@  @@@@@@@@@     
   @ @@@@@@  :%             .*#-                  
    @@@@@@@=@%   + --@+-@  +=+% *.@+:%+ #%-**     
     :@@@@@@@                                     
         .                                        
                                    
"""

# ==========================================
# 2. CONSOLE / TERMINAL LOGO (The Wide One)
# ==========================================
CONSOLE_LOGO = r"""
       -@@@@-                                            
     %#    .@@%                                          
    @   %  .@@@@.   %@@@@=       %@@@@@@=   @@@@@@@@@%   
   %   @@@%@*@@@@   @@@@@=      @@@@@@@@@%  @@@@@@@@@@@. 
  @    @@=#   @@@@  %@@@@=     @@@@@@@@@@@  @@@@@@@@@@@@ 
 =     @*%@#:#@@@@* %@@@@=     @@@@%  @@@@+ @@@@@  @@@@@ 
 @  +@:*@@@@#:@@@@@ %@@@@=     @@@@@%.      @@@@@  @@@@@ 
 @.@  :@@@@@@*  %:@ %@@@@=     @@@@@@@@@-   @@@@@%@@@@@  
.@:   @@@@@@@@   :@:%@@@@=      @@@@@@@@@@  @@@@@@@@@@.  
.=    @@@@@@@@    :-%@@@@=       =@@@@@@@@% @@@@@@@@@@@% 
.@    @@@@@@@@    @-%@@@@=          .@@@@@@ @@@@@  @@@@@ 
 :%:  #@@@@@@@  .@@ %@@@@=.... @@@@%  @@@@@ @@@@@  @@@@@.
 % .@: @@@@@@ :@. @ %@@@@@@@@@ @@@@@+%@@@@% @@@@@@@@@@@@ 
 *  @@@@@@@@@@-  :@ %@@@@@@@@@ %@@@@@@@@@@  @@@@@@@@@@@# 
  # .@@@@@@@. @::@  @@@@@@@@@@  +@@@@@@@@   @@@@@@@@@@-  
  :- @@@@@@@  @ --                 .::                   
   =-@@@@@@@:=@=*   + #*=%*-%* @ *=%:  # :-*#*++:*-=:#@@.
     @@@@@@@@@@.     :.*=:: .-  :- ..= ..: .:-... : ..:: 
      :@@@@@@-                                           

"""

# ==========================================
# WORLD STATE (LORE)
# ==========================================
world_state = {
    "status": "CRITICAL",
    "defcon": 1,
    "horizon_lss": "NO SIGNAL",
    "anomaly": "UNSTABLE",
    "soviet_presence": "HIGH / SECTOR 4",
    "last_contact": "UTC 20:30",
    "current_view": "menu"
}

random_noise = [
    "WARNING: RADIATION SPIKE DETECTED",
    "ALERT: ENCRYPTED PACKET RECEIVED (SOURCE: RED)",
    "SYSTEM: PACKET LOSS > 40%",
    "BUOY REPORT: ICE DENSITY CRITICAL",
    "...SEISMIC TREMOR DETECTED...",
    ">>> JANUS PROTOCOL ACTIVE <<<",
    "ERROR: DECRYPTION FAILED"
]

def find_media(base_name):
    extensions = ['.mp4', '.webm', '.gif', '.png', '.jpg', '.jpeg']
    if not app.static_folder: return None
    for ext in extensions:
        path = os.path.join(app.static_folder, base_name + ext)
        if os.path.exists(path):
            media_type = 'video' if ext in ['.mp4', '.webm'] else 'image'
            return {'url': url_for('static', filename=base_name + ext), 'type': media_type}
    return None

# ==========================================
# 80s/90s RETRO UI TEMPLATE
# ==========================================
html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>LSB TACTICAL OS v7.0 // JANUS WATCH</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=VT323&family=Share+Tech+Mono&display=swap');
        
        :root {
            --phosphor-main: #33ff33;
            --phosphor-dim: #1a801a;
            --phosphor-alert: #ff3333;
            --bg-color: #051005;
            --scanline-color: rgba(0, 0, 0, 0.5);
        }

        body {
            background-color: #000;
            color: var(--phosphor-main);
            font-family: 'VT323', monospace;
            margin: 0;
            height: 100dvh;
            overflow: hidden;
            display: flex;
            justify-content: center;
            align-items: center;
            text-transform: uppercase;
        }

        #monitor {
            width: 100%;
            height: 100%;
            position: relative;
            background-color: var(--bg-color);
            overflow: hidden;
            box-shadow: inset 0 0 5rem rgba(0,0,0,0.75);
        }

        #monitor::before {
            content: " ";
            display: block;
            position: absolute;
            top: 0; left: 0; bottom: 0; right: 0;
            background: linear-gradient(rgba(18, 16, 16, 0) 50%, rgba(0, 0, 0, 0.25) 50%), linear-gradient(90deg, rgba(255, 0, 0, 0.06), rgba(0, 255, 0, 0.02), rgba(0, 0, 255, 0.06));
            background-size: 100% 2px, 3px 100%;
            z-index: 10;
            pointer-events: none;
        }

        .crt-content {
            height: 100%;
            width: 100%;
            padding: 15px;
            box-sizing: border-box;
            display: grid;
            grid-template-columns: 280px 1fr;
            grid-template-rows: auto 1fr 30px;
            gap: 15px;
            animation: textShadow 1.6s infinite;
        }

        @keyframes textShadow {
            0% { text-shadow: 0.4px 0 1px rgba(0,30,255,0.5), -0.4px 0 1px rgba(255,0,80,0.3), 0 0 3px; }
            50% { text-shadow: 2.7px 0 1px rgba(0,30,255,0.5), -2.7px 0 1px rgba(255,0,80,0.3), 0 0 3px; }
            100% { text-shadow: 0.4px 0 1px rgba(0,30,255,0.5), -0.4px 0 1px rgba(255,0,80,0.3), 0 0 3px; }
        }

        .panel {
            border: 2px solid var(--phosphor-dim);
            position: relative;
            background: rgba(0, 20, 0, 0.3);
            display: flex;
            flex-direction: column;
        }
        .panel-header {
            background: var(--phosphor-main);
            color: #000;
            padding: 2px 10px;
            font-weight: bold;
            font-size: 1.2rem;
            letter-spacing: 2px;
        }

        header {
            grid-column: 1 / -1;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 2px solid var(--phosphor-main);
            padding-bottom: 5px;
            gap: 10px;
        }
        
        .header-logo-container {
            flex-shrink: 0;
            border: 1px solid var(--phosphor-dim);
            padding: 2px;
            background: rgba(0,0,0,0.5);
        }

        .header-text {
            flex-grow: 1;
        }

        .sys-title { font-size: 2rem; letter-spacing: 5px; font-weight: bold; line-height: 1; }
        .sys-meta { font-family: 'Share Tech Mono', monospace; font-size: 1rem; text-align: right; white-space: nowrap; }

        aside {
            grid-row: 2 / 3;
            display: flex;
            flex-direction: column;
            gap: 10px;
        }
        
        .menu-container {
            padding: 10px; 
            display: flex; 
            flex-direction: column; 
            gap: 8px;
        }

        .menu-item {
            padding: 10px;
            border: 1px solid var(--phosphor-dim);
            cursor: pointer;
            transition: all 0.1s;
            font-size: 1.2rem;
            text-align: left;
            font-family: 'Share Tech Mono', monospace;
        }
        .menu-item:hover, .menu-item:active {
            background: var(--phosphor-main);
            color: #000;
            box-shadow: 0 0 15px var(--phosphor-main);
        }
        .menu-item::before { content: "> "; }

        .status-box {
            margin-top: auto;
            border: 1px solid var(--phosphor-alert);
            padding: 10px;
            color: var(--phosphor-alert);
            text-align: center;
            animation: blinkRed 2s infinite;
        }
        @keyframes blinkRed { 50% { opacity: 0.5; } }

        main {
            grid-row: 2 / 3;
            position: relative;
            overflow: hidden;
            border: 2px solid var(--phosphor-main);
            display: flex;
            flex-direction: column;
        }

        .screen { display: none; width: 100%; height: 100%; flex-direction: column; flex-grow: 1; }
        .active-screen { display: flex; }

        #output-area {
            flex-grow: 1;
            padding: 10px;
            overflow-y: auto;
            font-family: 'VT323', monospace;
            font-size: 1.0rem; 
            white-space: pre-wrap;
            line-height: 1.0;
            word-break: break-all;
        }
        #input-line {
            display: flex;
            padding: 8px;
            background: var(--phosphor-dim);
            color: #000;
            flex-shrink: 0;
        }
        #command-input {
            background: transparent;
            border: none;
            color: #000;
            font-family: 'VT323';
            font-size: 1.2rem;
            flex-grow: 1;
            outline: none;
            font-weight: bold;
            text-transform: uppercase;
            border-radius: 0; 
        }
        
        .media-container {
            flex-grow: 1;
            display: flex;
            justify-content: center;
            align-items: center;
            background: 
                linear-gradient(rgba(0, 50, 0, 0.5) 1px, transparent 1px),
                linear-gradient(90deg, rgba(0, 50, 0, 0.5) 1px, transparent 1px);
            background-size: 20px 20px;
            position: relative;
            overflow: hidden;
        }
        .media-container img, .media-container video {
            max-width: 95%;
            max-height: 95%;
            border: 1px dotted var(--phosphor-main);
            filter: sepia(1) hue-rotate(70deg) saturate(5) contrast(1.5) brightness(0.7);
        }
        .overlay-text {
            position: absolute;
            top: 10px; left: 10px;
            background: #000;
            padding: 2px 5px;
            border: 1px solid var(--phosphor-main);
            z-index: 5;
        }

        footer {
            grid-column: 1 / -1;
            border-top: 1px dashed var(--phosphor-dim);
            padding-top: 5px;
            display: flex;
            justify-content: space-between;
            font-size: 1rem;
            align-items: center;
        }

        .ascii-logo {
            font-family: 'Courier New', monospace;
            font-size: 10px;
            line-height: 8px;
            white-space: pre;
            color: var(--phosphor-main);
            text-align: center;
        }
        
        .header-ascii {
            font-size: 3px;
            line-height: 3px;
            font-weight: bold;
        }

        ::-webkit-scrollbar { width: 8px; background: #000; border-left: 1px solid var(--phosphor-dim); }
        ::-webkit-scrollbar-thumb { background: var(--phosphor-dim); }

        @media (max-width: 768px) {
            .crt-content {
                display: flex;
                flex-direction: column;
                gap: 10px;
                padding: 10px;
            }

            header {
                flex-direction: row; 
                border-bottom: 1px solid var(--phosphor-main);
                padding-bottom: 5px;
                height: auto;
            }

            .sys-title { font-size: 1.5rem; letter-spacing: 2px; }
            .sys-meta { font-size: 0.8rem; }
            
            aside .panel:nth-child(2) {
                display: none; 
            }

            aside {
                flex-direction: row;
                order: 2; 
            }
            aside .panel {
                width: 100%;
                border: none;
                background: transparent;
            }
            .panel-header { display: none; } 
            
            .menu-container {
                flex-direction: row;
                padding: 0;
                gap: 5px;
                overflow-x: auto;
            }
            .menu-item {
                font-size: 1rem;
                padding: 8px 5px;
                flex: 1;
                white-space: nowrap;
                text-align: center;
            }
            .menu-item::before { content: ""; }
            .menu-item::after { content: ""; }

            main {
                flex-grow: 1;
                min-height: 0; 
                order: 3;
            }
            
            footer {
                order: 4;
                font-size: 0.8rem;
            }
            
            .header-ascii {
                font-size: 2px;
                line-height: 2px;
            }
            
            #output-area {
                font-size: 0.7rem;
                line-height: 0.7rem;
            }
        }

        #boot-screen {
            position: absolute; top:0; left:0; width:100%; height:100%;
            background: #000; z-index: 100;
            padding: 20px;
            display: flex;
            flex-direction: column;
            justify-content: flex-start;
            font-family: 'Share Tech Mono', monospace;
            font-size: 1.2rem;
        }
        
        #error-msg {
            color: red;
            margin-top: 10px;
            font-size: 1rem;
        }
    </style>
</head>
<body>

    <div id="monitor">
        <div id="boot-screen">
            <div>LSB-BIOS v4.02 (c) 1988-2025</div>
            <div>SYSTEM CHECK... <span id="ram-check">WAIT</span></div>
            <div id="boot-log" style="margin-top: 20px;"></div>
            <div id="error-msg"></div>
        </div>

        <div class="crt-content" id="main-ui" style="opacity: 0;">
            <header>
                <div class="header-logo-container">
                    <div id="header-ascii" class="ascii-logo header-ascii"></div>
                </div>
                
                <div class="header-text">
                    <div class="sys-title">LSB // ORBITAL CMD LINK</div>
                    <div class="sys-meta">
                        <div>OP: CDR. JANE DOE</div>
                        <div>LOC: HOUSTON, TX</div>
                        <div id="clock">00:00:00</div>
                    </div>
                </div>
            </header>

            <aside>
                <div class="panel">
                    <div class="panel-header">:: EXEC ::</div>
                    <div class="menu-container">
                        <div class="menu-item" onclick="switchTab('terminal')">CONSOLE</div>
                        <div class="menu-item" onclick="switchTab('map')">RADAR</div>
                        <div class="menu-item" onclick="switchTab('ship')">FLEET</div>
                        <div class="menu-item" onclick="switchTab('anomaly')">DEFCON</div>
                    </div>
                </div>

                <div class="panel" style="flex-grow: 1;">
                     <div class="panel-header">:: SYSTEM STATUS ::</div>
                     <div style="padding: 10px; display: flex; flex-direction: column; align-items: center; justify-content: center; height: 100%;">
                        <div id="ascii-container" class="ascii-logo"></div>
                        <br>
                        <div class="status-box">
                            DEFCON 1<br>
                            HORIZON: LOST
                        </div>
                     </div>
                </div>
            </aside>

            <main>
                <div id="terminal-screen" class="screen active-screen">
                    <div class="panel-header" style="background: transparent; color: var(--phosphor-main); border-bottom: 1px solid var(--phosphor-dim);">
                        C:\\ADMIN\\CONSOLE.EXE
                    </div>
                    <div id="output-area"></div>
                    <div id="input-line">
                        <span style="margin-right: 5px;">></span>
                        <input type="text" id="command-input" autocomplete="off">
                    </div>
                </div>

                <div id="map-screen" class="screen">
                     <div class="media-container">
                        <div class="overlay-text">LIVE: SECTOR 7</div>
                        {% if map_media %}
                            {% if map_media.type == 'video' %}
                                <video src="{{ map_media.url }}" autoplay loop muted playsinline></video>
                            {% else %}
                                <img src="{{ map_media.url }}">
                            {% endif %}
                        {% else %}
                            <div style="border: 2px solid red; padding: 20px; color: red;">NO SIGNAL</div>
                        {% endif %}
                     </div>
                </div>

                <div id="ship-screen" class="screen">
                    <div class="media-container">
                        <div class="overlay-text">BLUEPRINT: MARS</div>
                        {% if ship_media %}
                            {% if ship_media.type == 'video' %}
                                <video src="{{ ship_media.url }}" autoplay loop muted playsinline></video>
                            {% else %}
                                <img src="{{ ship_media.url }}">
                            {% endif %}
                        {% else %}
                            <div style="border: 2px solid red; padding: 20px; color: red;">DB ERROR</div>
                        {% endif %}
                    </div>
                </div>

                <div id="anomaly-screen" class="screen">
                    <div class="media-container">
                        <div class="overlay-text">HAZARD WARNING</div>
                        {% if anomaly_media %}
                            {% if anomaly_media.type == 'video' %}
                                <video src="{{ anomaly_media.url }}" autoplay loop muted playsinline></video>
                            {% else %}
                                <img src="{{ anomaly_media.url }}">
                            {% endif %}
                        {% else %}
                             <div style="border: 2px solid red; padding: 20px; color: red;">OFFLINE</div>
                        {% endif %}
                    </div>
                </div>
            </main>

            <footer>
                <div>CONN: 2400BD</div>
                <div>RAM: 64KB</div>
                <div>ENC: ROT-256</div>
            </footer>
        </div>
    </div>

    <script>
        setInterval(() => {
            const now = new Date();
            const clock = document.getElementById('clock');
            if(clock) clock.innerText = now.toISOString().split('T')[1].split('.')[0] + " UTC";
        }, 1000);

        const bootLog = [
            "KERNEL LOAD...",
            "DRIVE A: OK",
            "GRAPHICS... OK",
            "JANUS NET... OK",
            "ESTABLISHED."
        ];
        
        // Fail-safe: Force boot after 5 seconds if stuck
        setTimeout(() => {
            const bootScreen = document.getElementById('boot-screen');
            if(bootScreen && bootScreen.style.display !== 'none') {
                 console.log("Force booting...");
                 bootScreen.style.display = 'none';
                 document.getElementById('main-ui').style.opacity = 1;
                 fetchLogo();
                 initTerminal();
            }
        }, 3000);

        async function runBoot() {
            try {
                const logDiv = document.getElementById('boot-log');
                const ramDiv = document.getElementById('ram-check');
                
                for(let i=0; i<=640; i+=40) {
                    if(ramDiv) ramDiv.innerText = i + "KB OK";
                    await new Promise(r => setTimeout(r, 10));
                }

                for (let line of bootLog) {
                    const p = document.createElement('div');
                    p.innerText = line;
                    if(logDiv) logDiv.appendChild(p);
                    await new Promise(r => setTimeout(r, 150));
                }
                
                await new Promise(r => setTimeout(r, 500));
                document.getElementById('boot-screen').style.display = 'none';
                document.getElementById('main-ui').style.opacity = 1;
                
                fetchLogo();
                initTerminal();
            } catch (e) {
                console.error(e);
                document.getElementById('error-msg').innerText = "BOOT ERROR: " + e.message;
            }
        }

        window.onload = runBoot;

        function switchTab(screenId) {
            document.querySelectorAll('.screen').forEach(el => el.classList.remove('active-screen'));
            document.getElementById(screenId + '-screen').classList.add('active-screen');
            if(screenId === 'terminal') {
                const input = document.getElementById('command-input');
                if(input) {
                    input.focus();
                    input.value = '';
                }
            }
            fetch('/set_view', {
                method: 'POST', 
                headers:{'Content-Type':'application/json'}, 
                body:JSON.stringify({view: screenId})
            }).catch(e => console.log("View set failed"));
        }

        function fetchLogo() {
            fetch('/get_logo')
                .then(r=>r.json())
                .then(d => {
                    const ac = document.getElementById('ascii-container');
                    const ha = document.getElementById('header-ascii');
                    if(ac) ac.innerText = d.logo;
                    if(ha) ha.innerText = d.logo;
                })
                .catch(e => console.log("Logo fetch failed"));
        }

        const output = document.getElementById('output-area');
        const input = document.getElementById('command-input');
        
        async function typeText(text, type='system') {
            const div = document.createElement('div');
            div.style.marginBottom = "10px";
            div.style.color = type === 'alert' ? 'var(--phosphor-alert)' : (type==='user' ? '#fff' : 'var(--phosphor-main)');
            if(output) output.appendChild(div);
            
            if (type === 'user') {
                div.innerText = text;
                if(output) output.scrollTop = output.scrollHeight;
                return;
            }

            if (type === 'logo') {
                const lines = text.split('\\n');
                for (let line of lines) {
                    div.textContent += line + '\\n';
                    if(output) output.scrollTop = output.scrollHeight;
                    await new Promise(r => setTimeout(r, 30));
                }
                return;
            }

            for (let i = 0; i < text.length; i++) {
                div.textContent += text[i];
                if(output) output.scrollTop = output.scrollHeight;
                await new Promise(r => setTimeout(r, 2)); 
            }
        }

        function initTerminal() {
            fetch('/process_command', {
                method:'POST', headers:{'Content-Type':'application/json'}, 
                body:JSON.stringify({command: 'logo_init'})
            })
            .then(r=>r.json())
            .then(d=>typeText(d.response, 'logo'))
            .catch(e => console.log("Term init failed"));
        }

        if(input) {
            input.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    const cmd = input.value.trim();
                    if(!cmd) return;
                    
                    if(cmd.toLowerCase() === 'clear') {
                        if(output) output.innerHTML = '';
                        input.value = '';
                        return;
                    }
                    
                    typeText("> " + cmd, 'user');
                    input.value = '';
                    
                    fetch('/process_command', {
                        method:'POST', headers:{'Content-Type':'application/json'}, 
                        body:JSON.stringify({command: cmd})
                    }).then(r=>r.json()).then(d => {
                        typeText(d.response, d.type);
                    });
                }
            });
        }
        
        const termScreen = document.getElementById('terminal-screen');
        if(termScreen) {
            termScreen.addEventListener('click', () => {
                 if(input) input.focus();
            });
        }

    </script>
</body>
</html>
"""

# ==========================================
# Flask Routes
# ==========================================
# ==========================================
# MISSING ROUTES (ここを追加)
# ==========================================

# 1. トップページ (/) のルーティング
@app.route('/')
def index():
    # 画像や動画ファイルを探す (staticフォルダがある場合)
    map_media = find_media('map')
    ship_media = find_media('ship_wire')
    anomaly_media = find_media('anomaly')
    
    # HTMLテンプレートを表示し、変数を渡す
    return render_template_string(html_template, 
                                  map_media=map_media, 
                                  ship_media=ship_media, 
                                  anomaly_media=anomaly_media)

# 2. ロゴを取得するAPI (JSの fetchLogo 対応)
@app.route('/get_logo')
def get_logo():
    # サイドバー用の縦長ロゴを返す
    return jsonify({'logo': SIDEBAR_LOGO})

# 3. 画面切り替えを保存するAPI (JSの switchTab 対応)
@app.route('/set_view', methods=['POST'])
def set_view():
    data = request.get_json()
    view_name = data.get('view')
    if view_name:
        world_state['current_view'] = view_name
    return jsonify({'status': 'ok', 'current_view': world_state['current_view']})

@app.route('/process_command', methods=['POST'])
def process_command():
    data = request.get_json()
    raw_cmd = data.get('command', '').strip()
    cmd = raw_cmd.lower()
    response_text = ""
    msg_type = "system"  # Default type

    # --- HELP ---
    if cmd in ['help', '?', 'list']:
        response_text = "CMDS: STATUS, PING [TGT], CONNECT [FREQ], SCAN [AREA], LOGS, CLEAR"

    # --- LOGO / STATUS ---
    elif cmd in ['status', 'logo', 'logo_init']:
        now = datetime.datetime.utcnow().strftime("%H:%M")
        # CONSOLE_LOGO と world_state がグローバル変数として定義されている前提です
        response_text = f"\n{CONSOLE_LOGO}\n\nSYSTEM: ONLINE\nTIME: {now} UTC\nDEFCON: {world_state['defcon']}\nHORIZON: {world_state['horizon_lss']}"
        msg_type = "logo"

    # --- PING ---
    elif cmd.startswith('ping'):
        target = cmd.replace('ping', '').strip()
        
        # HORIZON (DESTROYED)
        if target in ['horizon', 'horizon lss', 'shackleton', 'hzn']: 
            response_text = "PINGING HORIZON LSS...\n[ERROR] NO CARRIER. TARGET DESTROYED. [FATAL]\nLAST TRANSMISSION: 'THEY ARE BREACHING THE AIRLOCK!'"
            msg_type = "alert"
        
        # ARMSTRONG (DAMAGED / FIGHTING)
        elif target in ['armstrong', 'armstrong base']:
            response_text = "PINGING ARMSTRONG BASE...\n[SUCCESS] CONNECTION ESTABLISHED.\nMSG: \"THIS IS ARMSTRONG! WE ARE BUTTONED UP! SOVIET ORBITAL DROP PODS CONFIRMED! SEND SUPPORT!\""
        
        # SQUADRONS (DECIMATED)
        elif target in ['phalanx', 'sqdrn 3', 'squadron 3']:
            response_text = "PINGING SQUADRON 3 (PHALANX)...\n[WARNING] SIGNAL WEAK. 2 UNITS ACTIVE. 10 UNITS LOST/DESTROYED."
            msg_type = "alert"
        elif target in ['yankee', 'yankee sun']:
            response_text = "PINGING YANKEE SUN...\n[ERROR] NO RESPONSE. LAST KNOWN LOC: SECTOR 4 (COMBAT ZONE)."
            msg_type = "alert"
        
        # FACILITIES
        elif target in ['dorado', 'nuclear range']:
            response_text = "PINGING DORADO RANGE...\n[STATUS] FACILITY LOCKDOWN. RADIATION LEVELS NOMINAL. AUTOMATED DEFENSES ACTIVE."
        elif target in ['epsilon', 'epsilon md']:
            response_text = "PINGING EPSILON MASS DRIVER...\n[CRITICAL] SYSTEM OFFLINE. STRUCTURAL INTEGRITY COMPROMISED."
            msg_type = "alert"
        elif target in ['pulsar', 'pave pulsar']:
            response_text = "PINGING PAVE PULSAR ARRAY...\n[WARNING] SENSOR NETWORK DAMAGED. BLIND SPOTS IN SECTOR 1-3."
            msg_type = "alert"
            
        elif target == '':
            response_text = "USAGE: PING [TARGET]\nTRY: HORIZON, ARMSTRONG, PHALANX, DORADO"
        else:
            response_text = f"PINGING {target.upper()}...\n[ERROR] TARGET UNKNOWN OR OUT OF RANGE."

    # --- CONNECT ---
    elif cmd.startswith('connect'):
        target = cmd.replace('connect', '').strip()
        
        # ENEMY
        if target in ['soviet', 'ussr', 'red', 'north pole']:
            response_text = "TUNING TO SOVIET MILITARY BAND...\n[ENCRYPTED] \"...цель уничтожена... (TARGET DESTROYED)... аномалия захвачена... (ANOMALY SEIZED)...\""
            msg_type = "alert"
        
        # ANOMALY
        elif target in ['janus', 'anomaly', 'wormhole']:
            response_text = "CONNECTING TO ANOMALY TELEMETRY...\n[WARNING] DATA CORRUPTION. NON-EUCLIDEAN SIGNAL DETECTED.\n[AUDIO] *UNIDENTIFIED SCREAMING NOISE*"
            msg_type = "alert"
        
        # FRIENDLY / GENERAL
        elif target in ['lsb', 'hq', 'earth']:
            response_text = "CONNECTING TO LSB HQ (EARTH)...\n[STATUS] STANDBY. HIGH COMMAND IS ANALYZING THE SITUATION."
        elif target in ['emergency', 'sos']:
            response_text = "BROADCASTING EMERGENCY SIGNAL (OPEN CHANNEL)...\n...\nNO ACKNOWLEDGEMENT RECEIVED."
            msg_type = "alert"
        else:
            response_text = f"CONNECTING TO {target.upper()}...\n[INFO] CHANNEL SILENT / STATIC ONLY."

    # --- SCAN ---
    elif cmd.startswith('scan'):
        area = cmd.replace('scan', '').strip()
        if 'anomaly' in area or 'shackleton' in area:
             response_text = "SCANNING SHACKLETON CRATER...\n[RESULT] MASSIVE THERMAL BLOOM. ICE EJECTION DETECTED.\n[CONTACTS] MULTIPLE HOSTILES (USSR) SECURING THE CRATER RIM."
             msg_type = "alert"
        elif 'north pole' in area:
             response_text = "SCANNING NORTH POLE...\n[RESULT] HEAVY LAUNCH DETECTED. ORBITAL DEFENSE GRID ACTIVE."
        else:
             response_text = "SCANNING... NO SIGNIFICANT READINGS IN THIS SECTOR."

    # --- LOGS ---
    elif cmd == 'logs': 
        response_text = """ARCHIVE ACCESS GRANTED.
[LOG 902]  "KITTY HAWK ALTIMETER FAILED. IT'S A HOLE."
[LOG 998]  "LSB ESTABLISHED. HORIZON CONSTRUCTION BEGINS."
[LOG 1024] "JANUS IS BLEEDING ICE. IT'S BEAUTIFUL."
[LOG 2049] "SOVIET MOVEMENT AT NORTH POLE DETECTED."
[LOG 2050] "THEY ARE HERE. PHALANX IS DOWN. HORIZON IS--" (END)"""

    # --- CLEAR ---
    elif cmd == 'clear':
        response_text = ""
    
    # --- UNKNOWN ---
    else: 
        response_text = f"UNKNOWN COMMAND: '{raw_cmd}'. TYPE 'HELP' FOR LIST."
    
    return jsonify({'response': response_text, 'type': msg_type})

if __name__ == '__main__':
    app.static_folder = 'static'
    app.run(debug=True, host='0.0.0.0', port=5000)