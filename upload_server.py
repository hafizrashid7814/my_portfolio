from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename
import os
from datetime import datetime

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "docs/projects_data"
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # 10MB max

ALLOWED_EXTENSIONS = {"pdf", "jpg", "jpeg", "png"}
PROJECT_FOLDERS = {
    "1": "1-dareen-mall",
    "2": "2-boq-estimation",
    "3": "3-general-projects"
}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/", methods=["GET"])
def home():
    return """
    <html>
    <head>
        <title>Portfolio File Upload</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { font-family: 'Roboto', sans-serif; background: #f5f5f5; }
            .container { max-width: 600px; margin: 40px auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #37474f; margin-bottom: 10px; }
            .subtitle { color: #90a4ae; margin-bottom: 30px; }
            .form-group { margin-bottom: 20px; }
            label { display: block; color: #455a64; margin-bottom: 8px; font-weight: 500; }
            select, input[type="text"], input[type="file"] { 
                width: 100%; padding: 10px; border: 1px solid #ccc; border-radius: 4px; font-size: 14px;
            }
            select:focus, input:focus { outline: none; border-color: #00bcd4; box-shadow: 0 0 5px rgba(0,188,212,0.3); }
            button { width: 100%; padding: 12px; background: #00bcd4; color: white; border: none; border-radius: 4px; font-size: 16px; cursor: pointer; font-weight: 500; }
            button:hover { background: #0097a7; }
            .status { padding: 15px; border-radius: 4px; margin-top: 20px; display: none; }
            .success { background: #c8e6c9; color: #2e7d32; }
            .error { background: #ffcdd2; color: #c62828; }
            small { color: #999; display: block; margin-top: 5px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>📁 Portfolio File Upload</h1>
            <p class="subtitle">Upload your project drawings, PDFs, and images</p>
            
            <form id="uploadForm">
                <div class="form-group">
                    <label for="project">Select Project:</label>
                    <select id="project" name="project" required>
                        <option value="">-- Choose Project --</option>
                        <option value="1">01 - Dareen Mall BHPC Retail Fit-Out</option>
                        <option value="2">02 - MEP BOQ & Cost Estimation</option>
                        <option value="3">03 - General MEP Portfolio</option>
                    </select>
                </div>

                <div class="form-group">
                    <label for="fileType">File Category:</label>
                    <select id="fileType" name="fileType" required>
                        <option value="">-- Select Category --</option>
                        <option value="hvac">HVAC Drawing/Design</option>
                        <option value="electrical">Electrical & Lighting</option>
                        <option value="plumbing">Plumbing & Fire Safety</option>
                        <option value="image">Project Photos/Images</option>
                        <option value="pdf">PDF Document</option>
                    </select>
                </div>

                <div class="form-group">
                    <label for="file">Upload File:</label>
                    <input type="file" id="file" name="file" accept=".pdf,.jpg,.jpeg,.png" required>
                    <small>Allowed: PDF, JPG, PNG (Max 10MB)</small>
                </div>

                <div class="form-group">
                    <label for="fileName">File Name/Description:</label>
                    <input type="text" id="fileName" name="fileName" placeholder="e.g., HVAC-Layout-Final-v2" required>
                </div>

                <button type="submit">📤 Upload File</button>
            </form>

            <div id="status" class="status"></div>
        </div>

        <script>
            document.getElementById("uploadForm").addEventListener("submit", async (e) => {
                e.preventDefault();
                
                const formData = new FormData();
                formData.append("project", document.getElementById("project").value);
                formData.append("fileType", document.getElementById("fileType").value);
                formData.append("file", document.getElementById("file").files[0]);
                formData.append("fileName", document.getElementById("fileName").value);
                
                try {
                    const response = await fetch("/upload", {
                        method: "POST",
                        body: formData
                    });
                    
                    const data = await response.json();
                    const statusDiv = document.getElementById("status");
                    
                    if (response.ok) {
                        statusDiv.className = "status success";
                        statusDiv.textContent = "✓ " + data.message;
                        document.getElementById("uploadForm").reset();
                    } else {
                        statusDiv.className = "status error";
                        statusDiv.textContent = "✗ " + data.error;
                    }
                    statusDiv.style.display = "block";
                } catch (error) {
                    document.getElementById("status").className = "status error";
                    document.getElementById("status").textContent = "✗ Upload failed: " + error.message;
                    document.getElementById("status").style.display = "block";
                }
            });
        </script>
    </body>
    </html>
    """

@app.route("/upload", methods=["POST"])
def upload_file():
    try:
        project = request.form.get("project")
        file_type = request.form.get("fileType")
        file_name = request.form.get("fileName")
        
        if not project or project not in PROJECT_FOLDERS:
            return jsonify({"error": "Invalid project selected"}), 400
        
        if "file" not in request.files:
            return jsonify({"error": "No file selected"}), 400
        
        file = request.files["file"]
        if file.filename == "":
            return jsonify({"error": "No file selected"}), 400
        
        if not allowed_file(file.filename):
            return jsonify({"error": "File type not allowed. Use PDF, JPG, or PNG"}), 400
        
        # Create filename with timestamp
        ext = file.filename.rsplit(".", 1)[1].lower()
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_name = f"{file_name}_{timestamp}.{ext}"
        safe_name = secure_filename(safe_name)
        
        # Ensure folder exists
        project_folder = os.path.join(app.config["UPLOAD_FOLDER"], PROJECT_FOLDERS[project])
        os.makedirs(project_folder, exist_ok=True)
        
        # Save file
        file_path = os.path.join(project_folder, safe_name)
        file.save(file_path)
        
        return jsonify({
            "message": f"File uploaded successfully! ({safe_name})",
            "file_path": f"/projects_data/{PROJECT_FOLDERS[project]}/{safe_name}"
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/files/<path:path>", methods=["GET"])
def serve_file(path):
    """Serve uploaded files"""
    try:
        return send_from_directory("docs/projects_data", path)
    except:
        return jsonify({"error": "File not found"}), 404

if __name__ == "__main__":
    app.run(debug=True, port=5000, host="0.0.0.0")
