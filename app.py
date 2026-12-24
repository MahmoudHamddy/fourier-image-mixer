from flask import Flask, render_template, request
import image_processing as ip

app = Flask(__name__)


@app.route("/")
def index():
    return render_template('index.html')


@app.route('/crop_image1', methods=['POST'])
def crop_image1():
    output = request.get_json()

    # [left, top, width, height] of box 1, the same for box 2, choice 1, choice 2, outside
    cropping_indices = [int(round(output[pic][key])) for pic in ('pic1', 'pic2') for key in ('left', 'top', 'width', 'height')]
    cropping_indices += [int(output['pic1_choice']), int(output['pic2_choice']), int(output['outside'])]

    ip.ImageProcessing(cropping_indices).process_2images()
    return output


@app.route('/save_image', methods=['POST'])
def save_image():
    output = request.get_json()
    image = ip.Image(path='static/images/samples/' + output['pic'])
    image.save('static/images/inputs/input_image' + str(output['index']) + '.png')
    return output


if __name__ == "__main__":
    app.run(debug=True, threaded=True)
