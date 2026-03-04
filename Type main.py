from flask import Flask, request, send_file
from flask_cors import CORS
import pypandoc
import os

app = Flask(__name__)
CORS(app) 

@app.route('/format', methods=['POST'])
def format_book():
    if 'file' not in request.files:
        return "No file uploaded", 400
    
    file = request.files['file']
    input_path = "input.docx"
    output_path = "formatted_book.pdf"
    
    file.save(input_path)
    
    # This converts the Word doc to a PDF
    pypandoc.convert_file(input_path, 'pdf', outputfile=output_path)
    
    return send_file(output_path, as_attachment=True)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
