from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>🏥 Medical Check Assistant</h2>
    <form action="/result" method="post">
        Patient Name:<br>
        <input type="text" name="name"><br><br>
        
        Age:<br>
        <input type="number" name="age"><br><br>
        
        Symptoms:<br>
        <input type="text" name="symptoms"><br><br>
        
        <input type="submit" value="Check">
    </form>
    """

@app.route("/result", methods=["POST"])
def result():
    name = request.form["name"]
    age = request.form["age"]
    symptoms = request.form["symptoms"].lower()

    if "fever" in symptoms:
        advice = "Possible infection. Stay hydrated and consult doctor."
    elif "cough" in symptoms:
        advice = "Possible cold or flu. Monitor for 2-3 days."
    elif "headache" in symptoms:
        advice = "May be stress-related. Rest recommended."
    else:
        advice = "Please consult a healthcare professional."

    return f"""
    <h2>🩺 Diagnosis Result</h2>
    <p><b>Name:</b> {name}</p>
    <p><b>Age:</b> {age}</p>
    <p><b>Symptoms:</b> {symptoms}</p>
    <p><b>Advice:</b> {advice}</p>
    <br>
    <a href="/">Go Back</a>
    """

if __name__ == "__main__":
    app.run()
