import cv2
import numpy as np


class Image:
    def __init__(self, image=None, path=None):
        self.image = image  # image read by cv2
        self.image_path = path
        if path is not None: self.read()

    def read(self):
        self.image = cv2.imread(self.image_path)

    def save(self, save_path):
        cv2.imwrite(save_path, self.image)

    def gray_scale(self):
        self.image = cv2.cvtColor(self.image, cv2.COLOR_RGB2GRAY)

    def resize(self, height=500, width=500):
        self.image = cv2.resize(self.image, (width, height))

    def get_fourier(self):
        # shifted so the low frequencies are in the middle
        return np.fft.fftshift(np.fft.fft2(self.image))


class ImageProcessing:
    def __init__(self, cropping_indices):
        self.cropping_indices = cropping_indices

    def read_images(self):
        img1 = Image(path='static/images/inputs/input_image0.png')
        img2 = Image(path='static/images/inputs/input_image1.png')
        for img in (img1, img2):
            img.gray_scale()
            img.resize()
        return img1, img2

    def process_2images(self):
        img1, img2 = self.read_images()
        img1_fourier = img1.get_fourier()
        img2_fourier = img2.get_fourier()

        # choice == 0 magnitude, choice == 1 phase
        if self.cropping_indices[8] == 0 and self.cropping_indices[9] == 1:
            fourier1, fourier2 = self.cropping_fourier(np.abs(img1_fourier), np.exp(1j*np.angle(img2_fourier)))
        elif self.cropping_indices[8] == 1 and self.cropping_indices[9] == 0:
            fourier1, fourier2 = self.cropping_fourier(np.exp(1j*np.angle(img1_fourier)), np.abs(img2_fourier))

        combined = np.multiply(fourier1, fourier2)
        img_combined = np.real(np.fft.ifft2(np.fft.ifftshift(combined)))
        Image(image=img_combined).save('static/images/outputs/output_image1.png')
        return img_combined

    def cropping_fourier(self, F_img1, F_img2):
        # the boxes are drawn on a 500x300 canvas but the spectrum is 500x500
        left1, top1, width1, height1, left2, top2, width2, height2 = self.cropping_indices[:8]
        top1, height1, top2, height2 = [int(v*500/300) for v in (top1, height1, top2, height2)]
        box1 = np.s_[top1:top1+height1, left1:left1+width1]
        box2 = np.s_[top2:top2+height2, left2:left2+width2]

        # rejected frequencies are set to 1: unit magnitude, or zero phase since exp(j0) = 1
        if self.cropping_indices[10] == 0:  # keep the inside of the box
            result1, result2 = np.ones_like(F_img1), np.ones_like(F_img2)
            result1[box1], result2[box2] = F_img1[box1], F_img2[box2]
        else:  # keep the outside of the box
            result1, result2 = F_img1.copy(), F_img2.copy()
            result1[box1], result2[box2] = 1, 1

        return result1, result2
