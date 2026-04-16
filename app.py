from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/form11', methods=['GET', 'POST'])
def form11():
    if request.method == 'POST':
        email = request.form.get('email')
        tel = request.form.get('tel')
        url = request.form.get('url')
        return f"<h2>Ma'lumotlar qabul qilindi!</h2><p>Email: {email}<br>Telefon: {tel}<br>Vebsayt: {url}</p><br><a href='/'>Orqaga</a>"
    return render_template('form11.html')

if __name__ == '__main__':
    app.run(debug=True)
