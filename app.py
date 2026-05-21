import search_engine.extractor as extractor
import search_engine.indexer as indexer
import search_engine.search as search
from flask import Flask, render_template, request, send_from_directory
import os

app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = 'data'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Create index
ix = indexer.create_index()


# 🔥 INDEX EXISTING FILES
def index_existing_files():
    for file_name in os.listdir(app.config['UPLOAD_FOLDER']):
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], file_name)

        if file_name.endswith(".txt"):
            content = extractor.extract_txt(file_path)

        elif file_name.endswith(".pdf"):
            content = extractor.extract_pdf(file_path)

        else:
            continue

        indexer.add_document(ix, file_name, file_path, content)

    print("✅ Existing files indexed")


index_existing_files()


# HOME
@app.route('/')
def index():
    return render_template('index.html', results=[])


# UPLOAD
@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return "No file part"

    file = request.files['file']

    if file.filename == '':
        return "No file selected"

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    if file.filename.endswith(".txt"):
        content = extractor.extract_txt(filepath)

    elif file.filename.endswith(".pdf"):
        content = extractor.extract_pdf(filepath)

    else:
        return "Unsupported file type"

    indexer.add_document(ix, file.filename, filepath, content)

    return f"Uploaded and indexed: {file.filename}"


# SEARCH
@app.route('/search', methods=['GET'])
def search_route():
    query = request.args.get('q')

    if not query:
        return render_template("index.html", results=[])

    results = search.search(ix, query)

    return render_template("index.html", results=results)


# SERVE FILES
@app.route('/files/<filename>')
def get_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


if __name__ == '__main__':
    app.run(debug=True)