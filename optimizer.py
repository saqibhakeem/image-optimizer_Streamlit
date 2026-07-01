from PIL import Image
from PIL import ImageFilter
from PIL import ImageEnhance
from PIL import ImageOps


def crop_image(image,start_x, start_y, end_x, end_y):
    """
    Crop the image to the specified coordinates.

    :param image: PIL Image object
    :param start_x: Starting x-coordinate for cropping
    :param start_y: Starting y-coordinate for cropping
    :param end_x: Ending x-coordinate for cropping
    :param end_y: Ending y-coordinate for cropping
    :return: Cropped PIL Image object
    """
    return image.crop((start_x, start_y, end_x, end_y))

def resize_image(image, width, height):
    """
    Resize the image to the specified width and height.

    :param image: PIL Image object
    :param width: Desired width for resizing
    :param height: Desired height for resizing
    :return: Resized PIL Image object
    """
    return image.resize((width, height))
def apply_filter(image, filter_type):
    """
    Apply a specified filter to the image.

    :param image: PIL Image object
    :param filter_type: Type of filter to apply (e.g., 'BLUR', 'CONTOUR', 'DETAIL', etc.)
    :return: Filtered PIL Image object
    """
    filters = {
        'BLUR': ImageFilter.BLUR,
        'CONTOUR': ImageFilter.CONTOUR,
        'DETAIL': ImageFilter.DETAIL,
        'EDGE_ENHANCE': ImageFilter.EDGE_ENHANCE,
        'EMBOSS': ImageFilter.EMBOSS,
        'SHARPEN': ImageFilter.SHARPEN,
        'SMOOTH': ImageFilter.SMOOTH
    }
    
    if filter_type in filters:
        return image.filter(filters[filter_type])
    else:
        raise ValueError(f"Unsupported filter type: {filter_type}")

def enhance_image(image, enhancement_type, factor):
    """
    Enhance the image using a specified enhancement type and factor.

    :param image: PIL Image object
    :param enhancement_type: Type of enhancement ('BRIGHTNESS', 'CONTRAST', 'COLOR', 'SHARPNESS')
    :param factor: Enhancement factor (1.0 means no change, less than 1.0 decreases, greater than 1.0 increases)
    :return: Enhanced PIL Image object
    """
    enhancers = {
        'BRIGHTNESS': ImageEnhance.Brightness,
        'CONTRAST': ImageEnhance.Contrast,
        'COLOR': ImageEnhance.Color,
        'SHARPNESS': ImageEnhance.Sharpness
    }
    
    if enhancement_type in enhancers:
        enhancer = enhancers[enhancement_type](image)
        return enhancer.enhance(factor)
    else:
        raise ValueError(f"Unsupported enhancement type: {enhancement_type}")
    
def invert_colors(image):
    """
    Invert the colors of the image.

    :param image: PIL Image object
    :return: Color-inverted PIL Image object
    """
    return ImageOps.invert(image)

def convert_to_grayscale(image):
    """
    Convert the image to grayscale.

    :param image: PIL Image object
    :return: Grayscale PIL Image object
    """
    return image.convert('L')

def rotate_image(image, angle):
    """
    Rotate the image by a specified angle.

    :param image: PIL Image object
    :param angle: Angle in degrees to rotate the image (counter-clockwise)
    :return: Rotated PIL Image object
    """
    return image.rotate(angle, expand=True)

def flip_image(image, direction):
    """
    Flip the image in the specified direction.

    :param image: PIL Image object
    :param direction: Direction to flip ('HORIZONTAL' or 'VERTICAL')
    :return: Flipped PIL Image object
    """
    if direction == 'HORIZONTAL':
        return image.transpose(Image.FLIP_LEFT_RIGHT)
    elif direction == 'VERTICAL':
        return image.transpose(Image.FLIP_TOP_BOTTOM)
    else:
        raise ValueError(f"Unsupported flip direction: {direction}")

def save_image(image, path, format=None):
    """
    Save the image to the specified path.

    :param image: PIL Image object
    :param path: File path to save the image
    :param format: Optional format to save the image (e.g., 'JPEG', 'PNG'). If None, format is inferred from the file extension.
    """
    image.save(path, format=format)

def load_image(path):
    """
    Load an image from the specified path.

    :param path: File path to load the image from
    :return: Loaded PIL Image object
    """
    return Image.open(path)

def optimize(image):
    #image = crop_image(image, 0, 0, image.width // 2, image.height // 2)
    image = apply_filter(image, 'SHARPEN')

    return image

im = load_image("input.png")
opt_im = optimize(im)
save_image(opt_im, "output.png")

