from flask import Flask,render_template,request,jsonify
from inference.generate import PersonalAssistant
from inference.util import md_to_html
app = Flask(__name__)
assistant = PersonalAssistant()

@app.route("/")
def hello_world():
    return render_template('index.html')

@app.route('/generate',methods=['POST'])
def generate():
    data = request.get_json()
    result = assistant.generate(data['query'])
    html = md_to_html(result)
    output = {"html":html}
    return jsonify(output)

@app.route('/summarize',methods=['POST'])
def summarize():
    data = request.get_json()
    result = assistant.summarize_email(data['email'])
    html = md_to_html(result)
    output = {"summary":html}
    return jsonify(output)
if __name__ == "__main__":
    app.run(debug=True) # For development