from flask import Flask, request, jsonify, render_template
import re

app = Flask(__name__)


MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---', 
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-', 
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--', 
    'Z': '--..', '1': '.----', '2': '..---', '3': '...--', 
    '4': '....-', '5': '.....', '6': '-....', '7': '--...', 
    '8': '---..', '9': '----.', '0': '-----', ',': '--..--', 
    '.': '.-.-.-', '?': '..--..', '/': '-..-.', '-': '-....-', 
    '(': '-.--.', ')': '-.--.-', ' ': '/' 
}

# Inverse Dictionary
REVERSE_DICT = {v: k for k, v in MORSE_CODE_DICT.items()}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/text-to-morse', methods=['POST'])
def text_to_morse():
    try:
        data = request.get_json()
        if not data or 'text' not in data:
            return jsonify({"error": "Missing 'text' field"}), 400
        
        plain_text = str(data['text']).upper().strip()
        
        # CHECK 
        if not plain_text:
             return jsonify({"error": "Input cannot be empty"}), 400

        
        if all(c in '.-/ ' for c in plain_text):
            return jsonify({"error": "This looks like Morse code already"}), 400

        morse_output = []
        
        for char in plain_text:
            if char in MORSE_CODE_DICT:
                morse_output.append(MORSE_CODE_DICT[char])
            elif char == ' ':
                morse_output.append('/')
            else:
                # STOP IMMEDIATELY if we find a bad character
                return jsonify({"error": "Input contains unsupported characters"}), 400

        return jsonify({
            "original": plain_text,
            "morse": ' '.join(morse_output)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/morse-to-text', methods=['POST'])
def morse_to_text():
    try:
        data = request.get_json()
        if not data or 'morse' not in data:
            return jsonify({"error": "Missing 'morse' field"}), 400
        
        morse_input = str(data['morse']).strip()

        # Code checking
        if not morse_input:
             return jsonify({"error": "Input cannot be empty"}), 400
        
        
        if re.search(r'[a-zA-Z0-9]', morse_input):
             return jsonify({"error": "This looks like Text already"}), 400

        text_output = []
        codes = morse_input.split(' ')
        
        for code in codes:
            if code in REVERSE_DICT:
                text_output.append(REVERSE_DICT[code])
            elif code == '/':
                text_output.append(' ')
            elif code == '':
                continue
            else:
                 # Incase of error
                return jsonify({"error": "Input contains unsupported characters"}), 400

        return jsonify({
            "original": morse_input,
            "text": ''.join(text_output)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)