from PIL import Image
import os

#Input validation
def get_valid_key():
    while True:
        try:
            key = int(input("Enter encryption key (0-255): "))
            if 0 <= key <= 255:
                return key
            print("Error: Input must only be between 0 and 255. Try again." )
        except ValueError:
            print("Error: Please enter a valid integer. Try again")

def get_valid_mode():
    while True:
        mode = input("Encrypt or Decrypt (e/d): ").lower()
        if mode in ('e', 'd'):
            return mode
        print ("Error: Please enter 'e' or 'd'. Try again.")


def process_image(image_path, key, mode='encrypt'):
    try:
        img = Image.open(image_path)
    except FileNotFoundError:
        print(f"Error: File '{image_path}' not found.")
        return
    except Exception as e:
        print(f"Error opening image: {str(e)}")
        return

    # Convert image to RGB to handle palette-based images
    if img.mode != 'RGB':
        img = img.convert('RGB')

    pixels = img.load()

    for i in range(img.width):
        for j in range(img.height):
            r, g, b = pixels[i, j]
            r = r ^ key
            g = g ^ key
            b = b ^ key
            pixels[i, j] = (r, g, b)
    
    # Save as PNG to avoid lossy compression
    base_name = os.path.splitext(image_path)[0]
    output_path = f"{'encrypted' if mode == 'encrypt' else 'decrypt'}_{base_name}.png"
    
    try:
        img.save(output_path, format='PNG')
        print(f"Success: Image saved as {output_path}")
    except Exception as e:
        print(f"Error saving image: {str(e)}")

#User Interface 
print("===Image Encryption Tool===")
image_path = input("Enter image path: ")

# Get validated key input
key = get_valid_key()

# Get validated mode input
mode = get_valid_mode()

process_image(image_path, key, 'encrypt' if mode == 'e' else 'decrypt')