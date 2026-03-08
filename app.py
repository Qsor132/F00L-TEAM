import os
from flask import Flask, render_template_string

app = Flask(__name__)

# HTML Template with Rainbow ASCII Art and Pixel Design
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>F00L TEAM - OFFICIAL</title>
    <link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap" rel="stylesheet">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            background-color: #000000;
            color: #00FF00;
            font-family: 'Press Start 2P', cursive;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            overflow: hidden;
            text-align: center;
            background-image: 
                repeating-linear-gradient(
                    0deg,
                    rgba(0, 255, 0, 0.03) 0px,
                    rgba(0, 255, 0, 0.03) 1px,
                    transparent 1px,
                    transparent 2px
                );
        }

        .container {
            border: 6px solid #00FF00;
            padding: 60px 40px;
            box-shadow: 0 0 40px #00FF00, inset 0 0 40px rgba(0, 255, 0, 0.1);
            background-color: rgba(0, 0, 0, 0.8);
            max-width: 600px;
            animation: pulse 3s ease-in-out infinite;
        }

        @keyframes pulse {
            0%, 100% { box-shadow: 0 0 40px #00FF00, inset 0 0 40px rgba(0, 255, 0, 0.1); }
            50% { box-shadow: 0 0 60px #00FF00, inset 0 0 60px rgba(0, 255, 0, 0.2); }
        }

        h1 {
            font-size: 2.5rem;
            margin-bottom: 30px;
            text-shadow: 4px 4px #005500, 8px 8px #003300;
            letter-spacing: 3px;
            animation: glitch 0.3s infinite;
        }

        @keyframes glitch {
            0% { transform: translate(0); }
            25% { transform: translate(-2px, 2px); }
            50% { transform: translate(-2px, -2px); }
            75% { transform: translate(2px, 2px); }
            100% { transform: translate(0); }
        }

        p {
            font-size: 0.85rem;
            opacity: 0.9;
            line-height: 2;
            margin-bottom: 20px;
            color: #00FF00;
            text-shadow: 2px 2px #003300;
        }

        .footer {
            margin-top: 30px;
            font-size: 0.65rem;
            color: #008800;
            text-shadow: 1px 1px #003300;
            border-top: 2px solid #00FF00;
            padding-top: 20px;
        }

        .status {
            font-size: 0.7rem;
            color: #00FF00;
            margin-top: 15px;
            animation: blink 1s infinite;
        }

        @keyframes blink {
            0%, 50% { opacity: 1; }
            51%, 100% { opacity: 0.3; }
        }

        @media (max-width: 600px) {
            h1 { font-size: 1.8rem; }
            p { font-size: 0.7rem; }
            .container { padding: 30px 20px; }
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>F00L TEAM</h1>
        <p>WELCOME TO THE GREEN WORLD<br>WE ARE WATCHING YOU</p>
        <div class="footer">
            <p style="margin: 0;">STAY ANONYMOUS | STAY F00L</p>
            <div class="status">[ONLINE] - SYSTEM ACTIVE</div>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/status')
def status():
    return {"status": "F00L TEAM is ONLINE", "team": "F00L TEAM", "version": "1.0"}

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
