from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def rechner():
    ergebnis = None

    if request.method == 'POST':
        # Eingabe lesen
        zahl1 = request.form['zahl1']
        zahl2 = request.form['zahl2']
        operation = request.form['operation']

        # Eingabe verarbeiten (z. B. Umwandlung in Zahlen)
        try:
            zahl1 = float(zahl1)
            zahl2 = float(zahl2)

            # Rechenoperation ausführen
            if operation == 'add':
                ergebnis = zahl1 + zahl2
            elif operation == 'sub':
                ergebnis = zahl1 - zahl2
            elif operation == 'mul':
                ergebnis = zahl1 * zahl2
            elif operation == 'div':
                ergebnis = zahl1 / zahl2 if zahl2 != 0 else "Fehler: Division durch Null"
        except ValueError:
            ergebnis = "Ungültige Eingabe"

    return render_template('index.html', ergebnis=ergebnis)

if __name__ == '__main__':
    app.run(debug=True)
