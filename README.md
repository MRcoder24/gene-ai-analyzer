# Gene-AI Cancer Risk Analyzer

A complete, single-file, interactive web application for organizational cancer risk analysis based on gene expression data.

## Features

1. **ML Model Integration**: Logistic Regression model implemented in JavaScript with in-browser prediction
2. **Risk Analyzer**: Interactive form to input gene expression levels and visualize risk probabilities
3. **FAQ Section**: Accordion-style questions and answers
4. **Chatbot Assistant**: AI-powered chatbot using Gemini API for answering questions about gene expression and the model

## Setup Instructions

### 1. Extract Model Coefficients

The application uses placeholder coefficients. To use the actual trained model:

1. Install required Python packages:
```bash
pip install pandas scikit-learn numpy
```

2. Run the extraction script:
```bash
python extract_coefficients.py
```

3. Copy the output coefficients and intercept into `index.html`, replacing the placeholder values:
   - Replace `MODEL_COEFFICIENTS` array
   - Replace `MODEL_INTERCEPT` value

### 2. Configure Gemini API (Optional)

The chatbot works with or without a Gemini API key. To enable AI-powered responses:

1. **Get a free API key:**
   - Visit: https://aistudio.google.com/app/apikey
   - Sign in with Google account
   - Click "Create API Key" and copy it

2. **Add it to the application:**
   - Open the Chatbot page
   - Find "Google Gemini API Configuration" section
   - Paste your API key and click "Save Key"

**Note:** Without an API key, the chatbot uses pre-defined responses. See `GEMINI_API_SETUP.md` for detailed instructions.

### 3. Run the Application

Simply open `index.html` in a web browser. No server required!

## File Structure

- `index.html` - Complete single-file web application
- `extract_coefficients.py` - Script to extract model coefficients from trained model
- `Modified_DNA_Dataset_with_Integer_Gender.csv` - Training dataset
- `1.ipynb` - Original Jupyter notebook with model training

## Technical Details

### Model Implementation

The logistic regression prediction is implemented in JavaScript:
- **Dot Product**: Calculates weighted sum of inputs and coefficients
- **Sigmoid Function**: Converts linear combination to probability
- **Prediction**: Returns probability between 0 and 100%

### Top 10 Genes

The Risk Analyzer form displays the top 10 most impactful genes based on the absolute values of the model coefficients. These are automatically calculated from the trained model.

### Technologies Used

- **Tailwind CSS**: Styling (via CDN)
- **Chart.js**: Data visualization (via CDN)
- **Gemini API**: Chatbot functionality
- **Vanilla JavaScript**: All application logic

## Important Disclaimers

⚠️ **This tool is NOT a medical diagnostic device.**

- This is an organizational tool for wellness programs, research, and education
- It is NOT intended for personal medical diagnosis, treatment, or prevention
- Always consult qualified healthcare professionals for medical advice
- Results should not be used for personal health decision-making

## License

This project is provided as-is for educational and organizational purposes.

