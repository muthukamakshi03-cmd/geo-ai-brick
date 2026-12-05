# GEO-AI BRICK – Simple Sustainable Geopolymer Brick Dashboard

A starter Streamlit project with six sections:
1. Home
2. Mix Design
3. Strength Prediction (placeholder; no model included)
4. Mix Comparison
5. Carbon & Cost (user-entered factors; preliminary estimate only)
6. Experimental Results

## Prerequisites
- Windows 10/11, macOS, or Linux
- Python 3.11 or later
- Internet connection for the first package installation
- Optional: Visual Studio Code

## Windows setup
1. Extract this ZIP file.
2. Open the extracted `GEO_AI_BRICK` folder in VS Code.
3. Open Terminal > New Terminal.
4. Run:

```cmd
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m streamlit run app.py
```

5. Open the URL shown in the terminal, normally http://localhost:8501.
6. Stop the app with Ctrl+C in the terminal.

If PowerShell blocks activation, use Command Prompt, or run:
`python -m pip install -r requirements.txt` and then `python -m streamlit run app.py`
without activating the environment.

## Data
- Mix designs are kept in Streamlit session state and can be downloaded as CSV.
- Manually entered experimental results are saved to `data/experimental_results.csv`.
- CSV upload is preview-only in this starter version; it does not overwrite saved results.

## Important research limitations
- This package does not contain an experimental dataset or a trained AI model.
- Strength Prediction is intentionally inactive. Do not interpret it as a strength estimator.
- Carbon and cost values depend on factors and prices entered by the user. This is not a complete life-cycle assessment.
- Verify mix design, laboratory methods, standards, material properties, and safety procedures with qualified academic supervisors before relying on findings.
