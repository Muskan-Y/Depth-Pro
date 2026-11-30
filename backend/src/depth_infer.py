import depth_pro
from PIL import Image

model, transform = depth_pro.create_model_and_transforms()
model.eval()

def run_depth(image_path: str):
    image, _, f_px = depth_pro.load_rgb(image_path)
    input_tensor = transform(image)
    pred = model.infer(input_tensor, f_px=f_px)
    return pred["depth"], pred["focallength_px"]
