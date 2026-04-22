# Portfolio Upload Server Setup

## Features
✓ Upload project PDFs, drawings, and images  
✓ Organize files by project
✓ Web-based upload interface
✓ File size limit: 10MB
✓ Supported formats: PDF, JPG, PNG

## Installation

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Create folders
```bash
mkdir docs/projects_data
mkdir docs/projects_data/1-dareen-mall
mkdir docs/projects_data/2-boq-estimation
mkdir docs/projects_data/3-general-projects
```

## Running the Upload Server

### Start Flask Server (Windows)
```powershell
python upload_server.py
```

### Start Flask Server (Git Bash)
```bash
python upload_server.py
```

The server will run on:
- **Upload Interface:** http://localhost:5000
- **File Path:** http://localhost:5000/files/1-dareen-mall/filename.pdf

## Running the Portfolio Website

### In another terminal/tab, start MkDocs:
```bash
mkdocs serve
```

Portfolio will be available at:
- **Website:** http://localhost:8000

## Two-Terminal Setup

### Terminal 1 - Flask Upload Server
```powershell
cd d:\PC DATA\markdown\Portfolio\mera_portfolio
python upload_server.py
```

### Terminal 2 - MkDocs Website
```powershell
cd d:\PC DATA\markdown\Portfolio\mera_portfolio
mkdocs serve
```

## File Organization
```
docs/
├── projects.md
├── projects_data/
│   ├── 1-dareen-mall/
│   │   ├── HVAC-Layout.pdf
│   │   ├── image1.jpg
│   │   └── image2.jpg
│   ├── 2-boq-estimation/
│   │   ├── BOQ-Sample.xlsx
│   │   └── Cost-Analysis.pdf
│   └── 3-general-projects/
│       ├── Portfolio-Image-1.jpg
│       └── Portfolio-Image-2.jpg
```

## How to Use

1. Go to **http://localhost:5000**
2. Select project number
3. Choose file category (HVAC, Electrical, etc.)
4. Upload file (PDF/JPG/PNG)
5. Add description
6. Click "Upload File"

Files are automatically organized in project folders.

## Updating Project Links

After uploading files, update the project links in `docs/projects.md`:

Example:
```markdown
**Download:** [HVAC-Layout.pdf](/projects_data/1-dareen-mall/HVAC-Layout.pdf)

![HVAC Image](/projects_data/1-dareen-mall/image1.jpg)
```

## Notes
- Keep Flask server running while uploading files
- MkDocs can run independently for viewing portfolio
- Use professional file names (e.g., "HVAC-Layout-Final")
- Maximum file size: 10MB
