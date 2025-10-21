# Mumbai Real Estate ROI Forecaster.AI

This project is a web-based application that uses machine learning to forecast the Return on Investment (ROI) for real estate properties in the Mumbai Metropolitan Region.

Users can input their investment budget, a target locality, and an investment time horizon. The application then recommends top properties that fit the budget and provides a detailed ROI forecast for each, breaking down the return into capital gains (from resale) and rental income.

## Features

-   **Dual-Model Forecasting:** Uses two distinct Gradient Boosting models to independently predict future resale value and future rental income.
-   **Comprehensive ROI Calculation:** Combines predicted capital gain and total rental income to provide a true ROI percentage.
-   **Future-Factor Driven:** Predictions are influenced by simulated future-growth factors like planned metro proximity and new infrastructure scores.
-   **Extensive Location Coverage:** Includes over 50 localities across Mumbai, Navi Mumbai, and surrounding areas.
-   **Interactive UI:** A sleek, single-page dashboard built with Flask and Tailwind CSS.

## Technology Stack

-   **Backend:** Python, Flask
-   **Machine Learning:** Scikit-learn, Pandas, NumPy
-   **Frontend:** HTML, Tailwind CSS, Vanilla JavaScript
-   **Server:** Gunicorn (for production)

---

## How to Run This Project Locally

Follow these steps to set up and run the application on your machine.

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd <repository-folder-name>
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

Install all the required Python libraries from the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### 4. Generate the Master Dataset

The application uses a simulated dataset. Run the following script to create it. This script simulates fetching data from a real estate API.

```bash
python fetch_and_create_dataset.py
```
This will create the `mumbai_properties_master_dataset.csv` file, which is required for the next step.

### 5. Train the Machine Learning Models

Now, run the main training script. This will read the dataset, train both the purchase price and rental price forecasting models, and save them to the `model/` directory.

```bash
python main.py
```

### 6. Run the Flask Application

You can now start the web server.

```bash
flask run
```
Or, for development mode:
```bash
python app.py
```

The application will be available at **`http://127.0.0.1:5000`**.