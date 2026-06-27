from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="pt">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🏆 Moneyball FM26</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Segoe UI', Tahoma, sans-serif; background: #0a0e27; color: #e0e0e0; min-height: 100vh; padding: 20px; }
        .container { max-width: 1200px; margin: 0 auto; background: #1a1f3a; border-radius: 12px; box-shadow: 0 8px 32px rgba(0,0,0,0.5); }
        .header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 40px; text-align: center; color: white; }
        .header h1 { font-size: 2.5em; margin-bottom: 10px; }
        .tabs { display: flex; border-bottom: 2px solid #2a2f4a; background: #151b2f; }
        .tab-btn { flex: 1; padding: 15px; background: none; border: none; color: #b0b0b0; cursor: pointer; font-size: 0.95em; font-weight: 500; border-bottom: 3px solid transparent; }
        .tab-btn:hover { color: #fff; }
        .tab-btn.active { color: #667eea; border-bottom-color: #667eea; }
        .tab-content { display: none; padding: 30px; }
        .tab-content.active { display: block; }
        .upload-area { border: 2px dashed #667eea; border-radius: 8px; padding: 40px; text-align: center; cursor: pointer; background: rgba(102,126,234,0.05); }
        .upload-area:hover { border-color: #764ba2; background: rgba(102,126,234,0.1); }
        .btn { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border: none; padding: 12px 30px; border-radius: 6px; cursor: pointer; font-weight: 600; margin-top: 20px; }
        .btn:hover { transform: translateY(-2px); }
        .result { background: #252d45; padding: 20px; margin-top: 20px; border-radius: 6px; border-left: 4px solid #667eea; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏆 MONEYBALL FM26</h1>
            <p>Sistema Inteligente de Análise para Football Manager</p>
        </div>
        
        <div class="tabs">
            <button class="tab-btn active" onclick="switchTab('upload')">📁 UPLOAD</button>
            <button class="tab-btn" onclick="switchTab('analyse')">📊 ANÁLISE</button>
            <button class="tab-btn" onclick="switchTab('scout')">🏆 SCOUT</button>
        </div>
        
        <div id="upload" class="tab-content active">
            <h2>Upload de Dados</h2>
            <div class="upload-area" onclick="document.getElementById('fileInput').click()">
                <p>📁 Arraste ou clique para carregar ficheiro</p>
                <small>CSV, PNG, JPG</small>
            </div>
            <input type="file" id="fileInput" style="display:none;" onchange="handleUpload(event)">
            <button class="btn" onclick="processFile()">PROCESSAR</button>
            <div id="uploadResult"></div>
        </div>
        
        <div id="analyse" class="tab-content">
            <h2>Análise Moneyball</h2>
            <div class="result">✅ Dashboard Pronto! Upload ficheiro CSV para análise.</div>
        </div>
        
        <div id="scout" class="tab-content">
            <h2>Scout Search</h2>
            <button class="btn" onclick="loadScouts()">PESQUISAR SCOUTS</button>
            <div id="scoutResult"></div>
        </div>
    </div>
    
    <script>
        function switchTab(tab) {
            document.querySelectorAll('.tab-content').forEach(e => e.classList.remove('active'));
            document.querySelectorAll('.tab-btn').forEach(e => e.classList.remove('active'));
            document.getElementById(tab).classList.add('active');
            event.target.classList.add('active');
        }
        function handleUpload(e) {
            const file = e.target.files[0];
            document.getElementById('uploadResult').innerHTML = `<div class="result">✅ ${file.name} carregado com sucesso!</div>`;
        }
        function processFile() {
            document.getElementById('uploadResult').innerHTML = `<div class="result">⏳ A processar ficheiro...</div>`;
        }
        function loadScouts() {
            document.getElementById('scoutResult').innerHTML = `
                <div class="result">
                    <strong>🏆 Nelson Bazetch</strong><br>
                    Posição: ST | Goals/90: 0.90 | Valor: €24M
                </div>
                <div class="result">
                    <strong>🏆 Tora Leah</strong><br>
                    Posição: ST | Goals/90: 0.76 | Valor: €8M
                </div>
                <div class="result">
                    <strong>🏆 Mohamed Sylla</strong><br>
                    Posição: CB | Pass%: 82% | Valor: €5M
                </div>
            `;
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML)

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
