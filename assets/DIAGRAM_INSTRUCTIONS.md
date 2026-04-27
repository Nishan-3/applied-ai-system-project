# System Architecture Diagram Instructions

## Creating the Visual Diagram

Since free Mermaid.js accounts have chart limits, here's how to create your architecture diagram:

### Option 1: Mermaid Live Editor (Recommended)
1. Go to https://mermaid.live/
2. Copy the contents of `architecture_diagram.mmd`
3. Paste into the editor
4. Click "Download PNG" or "Download SVG"
5. Save as `system_architecture.png` in the `assets/` folder

### Option 2: Using Draw.io
1. Go to https://app.diagrams.net/
2. Create a new diagram
3. Recreate the flow shown in `architecture_diagram.mmd`
4. Export as PNG
5. Save as `system_architecture.png` in the `assets/` folder

### Option 3: Command Line (if you have Node.js)
```bash
npm install -g @mermaid-js/mermaid-cli
mmdc -i assets/architecture_diagram.mmd -o assets/system_architecture.png
```

## Architecture Overview

The system follows this flow:

1. **Input Processing**: User query → Guardrails check
2. **RAG System**: Retrieve relevant documents from knowledge base
3. **AI Core**: Generate response with context
4. **Validation**: Score confidence and validate safety
5. **Logging**: Record interaction for monitoring

## Key Components

- **Guardrails**: Pre and post-processing safety checks
- **Document Retriever**: Finds relevant study materials
- **RAG Context Builder**: Combines retrieved documents
- **AI Response Generator**: Creates contextual responses
- **Confidence Scorer**: Evaluates response reliability
- **Logger**: Tracks all interactions for analysis
