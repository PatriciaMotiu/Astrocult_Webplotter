from flask import Flask, render_template, request, url_for
import numpy as np
import os
import time

from astrocult import Declination
from astrocult import Azimuth

app = Flask(__name__)

dec_tool = Declination.Declination()
az_tool = Azimuth.Azimuth()

# Ensure the static folder exists just in case
if not os.path.exists('static'):
    os.makedirs('static')


def parse_input_data(input_string):
    if not input_string:
        return []
    clean_string = input_string.replace('\n', ',').replace('\r', '')
    return [float(x.strip()) for x in clean_string.split(',') if x.strip()]


@app.route('/', methods=['GET', 'POST'])
def index():
    message = None
    image_filename = None  # New variable to hold our image name

    if request.method == 'POST':
        try:
            plot_type = request.form.get('plot_type')
            data_raw = request.form.get('data_values')
            latitudes_raw = request.form.get('latitudes')
            bins_raw = request.form.get('bin_widths')

            data_list = parse_input_data(data_raw)
            latitudes_list = parse_input_data(latitudes_raw)

            if not data_list:
                raise ValueError("You must provide at least one Declination or Azimuth value.")
            if not latitudes_list:
                raise ValueError("You must provide at least one Latitude value.")

            single_latitude = latitudes_list[0]
            data_array = np.array(data_list, dtype=float)

            if not bins_raw.strip():
                bin_widths_array = np.full(len(data_list), 1.5, dtype=float)
            else:
                bin_list = parse_input_data(bins_raw)
                if len(bin_list) != len(data_list):
                    raise ValueError("The number of Bin Widths must match the number of Data Values.")
                bin_widths_array = np.array(bin_list, dtype=float)

            # Generate a unique filename using the current time
            image_filename = f"plot_{int(time.time())}.png"
            image_path = os.path.join('static', image_filename)

            if plot_type == 'declination':
                dec_tool.plot_decl_adaptive(
                    declinations=data_array,
                    latitude=single_latitude,
                    binwidths=bin_widths_array,
                    show=False,  # TELL IT NOT TO POP UP IN PYCHARM
                    savepath=image_path  # TELL IT WHERE TO SAVE THE IMAGE
                )
                message = "Declination plot generated successfully!"

            elif plot_type == 'azimuth':
                az_tool.plot_az_adaptive(
                    azimuths=data_array,
                    latitude=single_latitude,
                    binwidths=bin_widths_array,
                    show=False,  # TELL IT NOT TO POP UP IN PYCHARM
                    savepath=image_path  # TELL IT WHERE TO SAVE THE IMAGE
                )
                message = "Azimuth plot generated successfully!"

        except ValueError as ve:
            message = f"Input Error: {str(ve)}"
        except Exception as e:
            message = f"An error occurred while plotting: {str(e)}"

    # We now pass the image_filename to the HTML as well
    return render_template('index.html', message=message, image_filename=image_filename)


if __name__ == '__main__':
    app.run(debug=True)