from fastapi import FastAPI, UploadFile, File
import cv2
import numpy as np
from .depth_infer import run_depth
from detector import detect_objects
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.post("/process-image")
async def process_image(file: UploadFile = File(...)):
    # Save temp file
    contents = await file.read()
    npimg = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

    img_path = "temp.jpg"
    cv2.imwrite(img_path, img)

    # Run detection
    boxes, classes = detect_objects(img_path)

    # Run depth estimation
    depth_map, f_px = run_depth(img_path)
    depth_np = depth_map.squeeze().cpu().numpy()

    # Compute depth per object
    results = []
    for i, (x1, y1, x2, y2) in enumerate(boxes):
        crop = depth_np[int(y1):int(y2), int(x1):int(x2)]
        if crop.size == 0:
            continue
        median_depth = float(np.median(crop))
        results.append({
            "object_id": int(i),
            "bbox": [float(x1), float(y1), float(x2), float(y2)],
            "depth_m": median_depth
        })

    return {"detections": results}
