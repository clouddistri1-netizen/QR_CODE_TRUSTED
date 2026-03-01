from flask import Flask, render_template, request, send_file
import qrcode
from io import BytesIO

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Recebe o link do formulário
        link = request.form.get('link')
        
        if not link:
            return "Por favor, insere um link válido!", 400

        # Gera o QR Code
        # box_size=10 cria uma imagem de bom tamanho (aprox 300-400px)
        qr = qrcode.QRCode(version=1, box_size=10, border=4)
        qr.add_data(link)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")

        # Guarda a imagem na memória (RAM) em vez de no disco rígido
        # Isto é mais rápido e mais privado
        img_io = BytesIO()
        img.save(img_io, 'PNG')
        img_io.seek(0)

        # Envia o ficheiro para download imediato
        return send_file(
            img_io, 
            mimetype='image/png', 
            as_attachment=True, 
            download_name='meu_qrcode.png'
        )

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)