from flask import Flask, render_template, request

app = Flask(__name__)

# Basis mapping
bases = {"Biner": 2, "Oktal": 8, "Desimal": 10, "Heksadesimal": 16}

def convert_number(number, from_base, to_base):
    decimal_value = int(number, bases[from_base])  # konversi ke desimal dulu

    if to_base == "Biner":
        return bin(decimal_value)[2:]
    elif to_base == "Oktal":
        return oct(decimal_value)[2:]
    elif to_base == "Heksadesimal":
        return hex(decimal_value)[2:].upper()
    elif to_base == "Desimal":
        return str(decimal_value)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        try:
            number = request.form["number"].strip()
            from_base = request.form["from_base"]
            to_base = request.form["to_base"]

            result = f"Hasil ({to_base}): {convert_number(number, from_base, to_base)}"

        except ValueError:
            error = f"Input tidak valid untuk basis {from_base}."
        except Exception as e:
            error = str(e)

    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    app.run(debug=True)
