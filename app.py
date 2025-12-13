from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculator():
    results = None

    if request.method == 'POST':
        area = float(request.form['area'])
        material = request.form['material']

        # -------------------------------------------------------
        # BLOCKWORK
        # -------------------------------------------------------
        if material == 'blockwork':
            block_size = 0.08
            waste_percentage = 0.01
            mortar_thickness = 0.010
            mix_ratio = 4
            mortar_volume_constant = (0.4 + 0.4 + 0.2 + 0.2) * mortar_thickness

            total_area_with_waste = area * (1 + waste_percentage)
            number_of_blocks = total_area_with_waste / block_size

            mortar_volume_per_block = mortar_volume_constant * number_of_blocks
            total_mortar_volume = mortar_volume_per_block * 1.45

            cement_volume = total_mortar_volume / mix_ratio
            sand_volume = (mix_ratio - 1) * cement_volume

            results = ( 
            "BLOCKWORK:<br>"
                f"Number of blocks: {round(number_of_blocks)}<br>" 
                f"Amount of cement (m³): {round(cement_volume, 4)}<br>" 
                f"Quantity of sand (m³): {round(sand_volume, 4)}"
            )

        # -------------------------------------------------------
        # CONCRETE
        # -------------------------------------------------------
        elif material == 'concrete':
            waste_percentage = 0.45
            mix_ratio = 10

            total_volume_with_waste = area * (1 + waste_percentage)

            cement_volume = (1 / mix_ratio) * total_volume_with_waste
            total_bags_cement = cement_volume * 4

            sand_volume = (3 / mix_ratio) * total_volume_with_waste
            total_bags_sand = sand_volume * 0.440

            coarse_aggregates_volume = (6 / mix_ratio) * total_volume_with_waste
            total_bags_coarse_aggregates = coarse_aggregates_volume * 0.870

            results = (
            "CONCRETE:<br>"
                f"Total Bags of Cement: {round(total_bags_cement, 2)}<br>"
                f"Total Bags/Amount of Sand: {round(total_bags_sand, 2)}<br>"
                f"Total Coarse Aggregates Volume (m³): {round(coarse_aggregates_volume, 4)}"
            )

        # -------------------------------------------------------
        # PLASTERING
        # -------------------------------------------------------
        elif material == 'plastering':
            mortar_thickness = 0.01
            waste_percentage = 0.45

            total_plaster_volume = area * mortar_thickness * (1 + waste_percentage)

            cement_volume = (1/4) * total_plaster_volume
            total_bags_cement = cement_volume / 0.004

            sand_volume = (3/4) * total_plaster_volume
            total_bags_sand = sand_volume / 0.011

            results = (
            "PLASTERING:<br>"
                f"Total Bags of Cement: {round(total_bags_cement, 2)}<br>"
                f"Total Bags/Amount of Sand: {round(total_bags_sand, 2)}"
            )

        else:
            results = "Invalid material selected."

    return render_template('index.html', results=results)

if __name__ == '__main__':
    app.run(port=8000)
