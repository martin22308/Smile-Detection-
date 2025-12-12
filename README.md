# Smile Detection using OpenCV

This project uses **OpenCV** and **Haar Cascade classifiers** to detect faces and smiles in real-time using a webcam.
The script captures video, locates faces, focuses on the lower half (mouth region), and determines whether a person is smiling.

---

## Requirements
- Python 3.8+
- OpenCV for Python

Install OpenCV:
```bash
pip install opencv-python
```

---

## How to Run
Assuming your file is named `smile_detection.py`, run:

```bash
python smile_detection.py
```

- The script opens the default webcam (`index = 0`).
- Press **`q`** in the window to exit the program.

---

## Configurable Smile Detection Parameters
These parameters control smile sensitivity:

| Parameter | Meaning | Effect |
|----------|---------|--------|
| `SMILE_SCALE_FACTOR = 1.7` | Step size for scaling during detection | Larger value = less sensitive |
| `SMILE_MIN_NEIGHBORS = 22` | Minimum neighbor rectangles required | Higher value = fewer false positives |
| `SMILE_MIN_SIZE = (25, 25)` | Minimum smile bounding box size | Increase if smiles appear too small |

Adjust them depending on camera distance, lighting, and performance.

---

## How the Script Works (Step-by-Step)
1. **Load Haar cascade models** for face and smile detection.
2. **Open webcam feed** and verify it initialized correctly.
3. For each frame:
   - Convert to grayscale.
   - Apply histogram equalization to improve contrast.
   - Detect faces using `detectMultiScale`.
   - Extract the lower half of each face (mouth region).
   - Detect smiles inside that region.
   - Display either **“Smiling :)”** or **“Not Smiling”**.
4. Show the processed video in a window.
5. Exit cleanly when the user presses **`q`**.

---

## Project Structure (Suggested)
```
/smile-detection/
├─ smile_detection.py     # main script
├─ requirements.txt       # optional dependency file
├─ models/                # optional folder for custom models
└─ README.md
```

---

## Tips & Recommended Improvements
- **Lighting matters:** Haar cascades perform poorly in low or uneven lighting.
- **Fine-tune parameters:** Adjust scale factor & neighbors for better accuracy.
- **Use tracking:** Instead of detecting faces every frame, add a tracker to reduce CPU usage.
- **Upgrade to modern models:** Haar cascades are old; CNN or DNN models provide better performance.
- **Handle rotated faces:** Haar cascades work best with frontal, upright faces.

---

## Common Issues & Solutions
### 1. Webcam not opening
- Another program may be using the camera.
- Try changing index: `cv2.VideoCapture(1)`.

### 2. Smile not detected
- Lower `SMILE_MIN_NEIGHBORS`.
- Lower `SMILE_SCALE_FACTOR`.
- Improve lighting.

### 3. Too many false positives
- Increase `SMILE_MIN_NEIGHBORS`.
- Increase `SMILE_MIN_SIZE`.

---

## License 
```
MIT License
© 2025 Martin_Emad
```

---

If you want:
- A **GitHub-styled README.md file** with badges and images,
- A **shorter version**,
- Or a **more advanced version with usage examples and screenshots**,
