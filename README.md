# Fourier Image Mixer

A small Flask web app that takes two images and builds a new one from the Fourier **magnitude** of one and the **phase** of the other. It shows which of the two carries more of what we recognise in a picture.

This was a task in our BSc Digital Signal Processing course.

![The app](docs/images/app.png)

## What it shows

Each image is converted to grayscale, resized to 500x500 and transformed with a 2D FFT. The mixed image is

```
output = real( IFFT( |F1| * exp(j * angle(F2)) ) )
```

or the other way around, depending on the radio buttons.

![Magnitude and phase swapped between two images](docs/images/magnitude_vs_phase.png)

The result looks like the image that gave the **phase**. The magnitude says how strong each frequency is, but the phase says where the edges line up, so the shapes follow it.

### Using only part of the spectrum

The box on each picture selects which frequencies to use. It is drawn over the photo, but it is applied to the shifted spectrum, so the centre of the box area means low frequencies and the borders mean high frequencies.

Frequencies that are not selected are replaced by 1 in the magnitude and by 0 in the phase. "Outside of the box" keeps everything except the box.

![Effect of the box size](docs/images/region_selection.png)

Here image 1 (the musician) gives the magnitude and image 2 (the meadow) gives the phase, with the same box on both. A small box in the centre gives a blurred version of the scene, and a bigger box brings the details back. Removing the centre leaves only faint edges.

## Run it

```bash
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000. The page loads jQuery from a CDN, so it needs an internet connection.

1. Click **Choose file** to change a picture. The app looks the file up by name in `static/images/samples/`, so copy your own images there first.
2. Pick magnitude or phase for one image. The other one switches automatically.
3. Move or resize the boxes, or tick **Outside of the box**. The output updates after each change.

## Files

```
app.py                  Flask routes
image_processing.py     Image class (read, resize, FFT) and ImageProcessing class (crop, mix, inverse FFT)
templates/index.html    the page
static/js/index.js      cropper boxes, radio buttons, requests to the server
static/css/style.css
static/vendor/cropperjs CropperJS 1.5.13, edited to use a fixed 500x300 canvas
static/images/samples   example pictures
```

## Limitations

- Images are stretched to 500x500, so the aspect ratio is not kept during processing.
- The layout uses fixed positions and is meant for a wide desktop window.
- There is one shared output file, so it works for one user at a time.

## Credits

Team project. The original repository is [mariamMohammed0/DSP_TASK4_mergingImages](https://github.com/mariamMohammed0/DSP_TASK4_mergingImages); this is a cleaned-up copy. The cropping boxes use [CropperJS](https://github.com/fengyuanchen/cropperjs) (MIT). Sample pictures are from Pixabay (IDs 623362, 7415572, 5035370).
