from flask import Flask, render_template, request
import math

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/recommend', methods=['GET', 'POST'])
def recommend():

    if request.method == 'POST':

        # Farmer information
        farmer_name = request.form.get('farmer_name', '').strip()
        village = request.form.get('village', '').strip()
        district = request.form.get('district', '').strip()

        soil_type = request.form.get('soil_type', '')
        season = request.form.get('season', '')
        water = request.form.get('water', '')
        land_unit = request.form.get('land_unit', '')

        # Validate farmer details
        if not farmer_name or not village or not district:
            return render_template(
                'recommend.html',
                error="Please enter farmer name, village and district."
            )

        # Validate dropdown values
        valid_soils = [
            'Red Soil', 'Black Soil', 'Alluvial Soil',
            'Clay Soil', 'Sandy Soil', 'Loamy Soil'
        ]

        valid_seasons = [
            'Rainy Season',
            'Winter Season',
            'Summer Season'
        ]

        valid_water = ['Low', 'Medium', 'High']
        valid_units = ['Acres', 'Hectares']

        if soil_type not in valid_soils:
            return render_template(
                'recommend.html',
                error="Please select a valid soil type."
            )

        if season not in valid_seasons:
            return render_template(
                'recommend.html',
                error="Please select a valid farming season."
            )

        if water not in valid_water:
            return render_template(
                'recommend.html',
                error="Please select water availability."
            )

        if land_unit not in valid_units:
            return render_template(
                'recommend.html',
                error="Please select a land measurement."
            )

        # Validate land size
        try:
            land_size = float(request.form.get('land_size', ''))

            if not math.isfinite(land_size) or land_size <= 0:
                raise ValueError

        except (ValueError, TypeError):
            return render_template(
                'recommend.html',
                error="Please enter a valid land size."
            )

        # GPS information
        latitude = request.form.get('latitude', '').strip()
        longitude = request.form.get('longitude', '').strip()

        gps_status = "Location not GPS verified"

        if latitude or longitude:

            try:
                lat = float(latitude)
                lon = float(longitude)

                if (
                    not math.isfinite(lat)
                    or not math.isfinite(lon)
                    or not -90 <= lat <= 90
                    or not -180 <= lon <= 180
                ):
                    raise ValueError

                gps_status = "GPS coordinates captured"

            except (ValueError, TypeError):

                return render_template(
                    'recommend.html',
                    error="Invalid GPS coordinates. Please detect location again."
                )

        # Crop recommendation database
        crops = {

            'Red Soil': {
                'Rainy Season': 'Groundnut, Maize and Millets',
                'Winter Season': 'Chickpea and Wheat',
                'Summer Season': 'Watermelon and Vegetables'
            },

            'Black Soil': {
                'Rainy Season': 'Cotton, Soybean and Sorghum',
                'Winter Season': 'Wheat and Chickpea',
                'Summer Season': 'Suitable short-duration vegetables'
            },

            'Alluvial Soil': {
                'Rainy Season': 'Rice and Maize',
                'Winter Season': 'Wheat and Mustard',
                'Summer Season': 'Watermelon and Cucumber'
            },

            'Clay Soil': {
                'Rainy Season': 'Rice and Jute',
                'Winter Season': 'Wheat and Chickpea',
                'Summer Season': 'Suitable seasonal vegetables'
            },

            'Sandy Soil': {
                'Rainy Season': 'Pearl Millet and Groundnut',
                'Winter Season': 'Mustard and Chickpea',
                'Summer Season': 'Watermelon and Cucumber'
            },

            'Loamy Soil': {
                'Rainy Season': 'Rice, Maize and Soybean',
                'Winter Season': 'Wheat and Vegetables',
                'Summer Season': 'Cucumber and Watermelon'
            }
        }

        recommendation = crops[soil_type][season]

        # Farming advice
        advice = (
            f"For {water.lower()} water availability, "
            "check irrigation requirements before planting. "
            "Consider local rainfall, soil testing and "
            "regional agricultural advice."
        )

        return render_template(
            'recommend.html',
            farmer_name=farmer_name,
            village=village,
            district=district,
            land_size=land_size,
            land_unit=land_unit,
            soil_type=soil_type,
            season=season,
            water=water,
            gps_status=gps_status,
            latitude=latitude,
            longitude=longitude,
            recommendation=recommendation,
            advice=advice
        )

    return render_template('recommend.html')


@app.route('/pesticide')
def pesticide():
    return render_template('pesticide.html')


@app.route('/organic')
def organic():
    return render_template('organic.html')


@app.route('/soil')
def soil():
    return render_template('soil.html')


if __name__ == '__main__':
    app.run(debug=True)