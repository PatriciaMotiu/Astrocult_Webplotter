
# Astrocult Web Plotter

A lightweight, user-friendly Flask web interface for the `astrocult` Python package. This tool allows users to quickly generate Adaptive Epanechnikov Curvigrams for Declination and Azimuth data without needing to write any Python code or interact directly with the console.

## Getting Started

### Prerequisites
Make sure you have Python installed on your system. You will also need the libraries specified in the `requirements.txt` file.

### Installation
1. Clone this repository to your local machine:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/astrocult-web-plotter.git](https://github.com/YOUR_USERNAME/astrocult-web-plotter.git)
   ```
2. Navigate into the project folder:
   ```bash
   cd astrocult-web-plotter
   ```
3. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. Open your terminal or command prompt inside the project folder.
2. Start the local web server by running:
   ```bash
   python app.py
   ```
3. Open your web browser and go to: **http://127.0.0.1:5000**

*(Note: Keep the terminal window open while you are using the application. Closing the terminal will shut down the server.)*

## How to Use the Interface

The interface is designed to be straightforward. Once you load the page in your browser, follow these steps:

1. **Select Plot Type:** Choose whether you want to analyze **Declination** or **Azimuth** data using the radio buttons.
2. **Data Values (Required):** Paste your data points into the text box. You can separate the numbers with commas (e.g., `10.5, 12.1, 9.8`) or put one number on each line.
3. **Latitudes (Required):** Enter the latitude of the observer. (Note: If multiple latitudes are entered, the system currently processes the first value provided).
4. **Bin Widths (Optional):** Enter the per-sample bandwidths (in degrees). If you leave this box completely blank, the system will automatically generate a default bin width of `1.5` for every single data point you entered in step 2.
5. **Generate:** Click the **Generate Plot** button.

The application will process the mathematical distributions and render the plot. The resulting image will automatically appear directly on the webpage below the form.

## Project Structure

* `app.py`: The main Flask backend that parses user input and calls the `astrocult` functions.
* `src/astrocult/`: Contains the core mathematical and plotting logic (`Declination.py`, `Azimuth.py`, etc.).
* `templates/index.html`: The HTML frontend interface.
* `static/`: This folder is generated automatically and stores the timestamped `.png` plot images created by the application.

## Troubleshooting

* **"This site can't be reached"**: Ensure `app.py` is currently running in your terminal and that there are no error traces.
* **ModuleNotFoundError**: Ensure you have successfully run the `pip install -r requirements.txt` command in your current environment.
* **Plots aren't updating**: Try doing a "Hard Refresh" in your browser (Ctrl+F5 on Windows, Cmd+Shift+R on Mac) to clear the image cache.