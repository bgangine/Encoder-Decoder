from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///messages.db'
db = SQLAlchemy(app)

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    input_text = db.Column(db.Text, nullable=False)
    result_text = db.Column(db.Text, nullable=False)
    action = db.Column(db.String(32), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)


# Encoding Functions
def encode_binary(text):
    """Convert text to binary (8-bit per character)"""
    return ' '.join(format(ord(c), '08b') for c in text)

def encode_hex(text):
    """Convert text to hexadecimal"""
    return ' '.join(format(ord(c), '02x') for c in text)

def encode_decimal(text):
    """Convert text to decimal ASCII codes"""
    return ' '.join(str(ord(c)) for c in text)

# Decoding Functions
def decode_binary(binary_str):
    """Convert binary back to text"""
    try:
        binary_list = binary_str.strip().split()
        chars = [chr(int(b, 2)) for b in binary_list]
        return ''.join(chars)
    except ValueError:
        return "Error: Invalid binary format. Use 8-bit binary codes separated by spaces."

def decode_hex(hex_str):
    """Convert hexadecimal back to text"""
    try:
        hex_list = hex_str.strip().split()
        chars = [chr(int(h, 16)) for h in hex_list]
        return ''.join(chars)
    except ValueError:
        return "Error: Invalid hexadecimal format. Use 2-digit hex codes separated by spaces."

def decode_decimal(decimal_str):
    """Convert decimal ASCII codes back to text"""
    try:
        decimal_list = decimal_str.strip().split()
        chars = [chr(int(d)) for d in decimal_list]
        return ''.join(chars)
    except ValueError:
        return "Error: Invalid decimal format. Use ASCII decimal codes separated by spaces."

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    input_value = ""
    selected_action = "encode_binary"
    
    if request.method == "POST":
        input_value = request.form.get("message", "")
        selected_action = request.form.get("action", "encode_binary")
        
        if input_value:
            if selected_action == "encode_binary":
                result = encode_binary(input_value)
            elif selected_action == "encode_hex":
                result = encode_hex(input_value)
            elif selected_action == "encode_decimal":
                result = encode_decimal(input_value)
            elif selected_action == "decode_binary":
                result = decode_binary(input_value)
            elif selected_action == "decode_hex":
                result = decode_hex(input_value)
            elif selected_action == "decode_decimal":
                result = decode_decimal(input_value)
        else:
            result = "Please enter a message or code."
    
    return render_template("index.html", 
                         result=result, 
                         input_value=input_value,
                         selected_action=selected_action)

if __name__ == "__main__":
    app.run(debug=True, port=5001)
