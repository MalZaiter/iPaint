# Hand Recognition & Painting - Project Workflow

## 📋 Project Overview
**Goal**: Real-time hand gesture recognition and painting using OpenCV and computer vision techniques.

**Team Structure**: 4 people, each responsible for one subtask from each stage.

---

## 👥 Team Assignment Matrix

| Person | Stage 1 | Stage 2 | Stage 3 | Stage 4 |
|--------|---------|---------|---------|---------|
| **Person 1** | 1A | 2A | 3A | 4A |
| **Person 2** | 1B | 2B | 3B | 4B |
| **Person 3** | 1C | 2C | 3C | 4C |
| **Person 4** | 1D | 2D | 3D | 4D |

---

## 🏗️ Development Phases

### **Phase 0: Setup & Environment** (Everyone - 1 day)
- [ ] Clone repository
- [ ] Install dependencies: OpenCV, NumPy, etc.
- [ ] Create base project structure
- [ ] Setup main.py entry point
- [ ] Test camera access on all systems

**Output**: Working development environment ready for all stages

---

## **Phase 1: Preprocessing** (Parallel - 2-3 days)

### 1A: Camera & Frame Capture (Person 1)
```
Deliverable: capture.py
- Setup OpenCV webcam
- Frame reading loop
- FPS handling & timing
```

### 1B: Frame Standardization (Person 2)
```
Deliverable: standardize.py
- Resize frames to 640x480
- Mirror/flip for intuitive view
- Normalize dimensions
```

### 1C: Color Processing (Person 3)
```
Deliverable: color_convert.py
- BGR → HSV conversion
- BGR → Grayscale conversion
- Compare outputs visually
```

### 1D: Noise Reduction & ROI (Person 4)
```
Deliverable: roi_processing.py
- Gaussian blur (kernel 5x5 or 7x7)
- Define ROI region (center crop)
- Optimize for hand area only
```

**Integration**: Create `preprocessing.py` that chains all 4 modules
**Testing**: Verify frames are clean and ready for segmentation

---

## **Phase 2: Hand Segmentation** (Parallel - 3-4 days)

### 2A: Skin Color Detection (Person 1)
```
Deliverable: skin_detection.py
- Define HSV thresholds for skin tone
- Create binary mask from thresholds
- Handle different lighting conditions
```

### 2B: Mask Refinement (Person 2)
```
Deliverable: mask_refinement.py
- Threshold tuning/optimization
- Remove background noise
- Improve mask quality
```

### 2C: Morphological Processing (Person 3)
```
Deliverable: morphology.py
- Erosion to remove small noise
- Dilation to fill holes
- Opening/Closing for smoothing
```

### 2D: Robustness Handling (Person 4)
```
Deliverable: robustness.py
- Handle lighting variations
- Dynamic threshold adjustment
- Frame-to-frame tracking (optional)
```

**Integration**: Create `segmentation.py` that chains all 4 modules
**Testing**: Verify clean hand mask extraction under various conditions

---

## **Phase 3: Feature Extraction** (Parallel - 2-3 days)

### 3A: Contour Detection (Person 1)
```
Deliverable: contours.py
- Find contours from segmented mask
- Select largest contour (hand)
- Filter by area threshold
```

### 3B: Shape Analysis (Person 2)
```
Deliverable: shape_analysis.py
- Calculate area
- Calculate perimeter
- Get bounding box
- Compute aspect ratio
```

### 3C: Convex Hull (Person 3)
```
Deliverable: convex_hull.py
- Compute convex hull
- Draw hull on frame
- Calculate hull area
```

### 3D: Convexity Defects & Fingers (Person 4)
```
Deliverable: defects_fingers.py
- Detect convexity defects
- Count fingers
- Calculate defect angles & depths
- Compute area ratio (hand vs hull)
```

**Integration**: Create `feature_extraction.py` that chains all 4 modules
**Testing**: Verify accurate feature measurements for different gestures

---

## **Phase 4: Classification & UI** (Sequential - 3-4 days)

### 4A: Feature Structuring (Person 1)
```
Deliverable: feature_dict.py
features = {
    'area': float,
    'perimeter': float,
    'defects': int,
    'fingers': int,
    'hull_area': float,
    'aspect_ratio': float,
    'area_ratio': float
}
```

### 4B: Rule-Based Classification (Person 2)
```
Deliverable: classifier.py
Gesture mapping:
- 0 fingers → FIST
- 1 finger → POINT
- 2 fingers → PEACE/SCISSORS
- 5 fingers → OPEN_HAND
- Add thresholds & confidence scores
```

### 4C: Visualization (Person 3)
```
Deliverable: visualizer.py
Draw on frame:
- Contours (green)
- Convex hull (blue)
- Finger points (red circles)
- Defect points (yellow)
- Gesture label (white text)
- FPS counter
```

### 4D: Smoothing & UX Polish (Person 4)
```
Deliverable: smoothing.py
- Kalman filter for prediction stability
- Gesture debouncing (2-3 frame confirmation)
- Avoid flickering
- Text positioning & colors
- Drawing mode toggle
```

**Integration**: Create `classification.py` that chains all 4 modules
**Testing**: Full end-to-end gesture recognition

---

## **Phase 5: Painting Feature** (Sequential - 2-3 days)

### Integration Tasks:
- [ ] Define drawing canvas (numpy array or pygame)
- [ ] Map finger position to brush strokes
- [ ] Implement brush settings (color, size, opacity)
- [ ] Add gesture-based controls:
  - FIST = erase
  - OPEN_HAND = clear canvas
  - POINT = draw
  - PEACE = change color

**Deliverable**: `painting.py` with full UI

---

## 📊 Dependency Graph

```
Phase 1 (Preprocessing)
    ↓
Phase 2 (Segmentation) 
    ↓
Phase 3 (Feature Extraction)
    ↓
Phase 4 (Classification)
    ↓
Phase 5 (Painting)
```

---

## 🎯 Daily Standup Template

**Each person reports:**
1. ✅ What I completed yesterday
2. 🔄 What I'm working on today
3. 🚧 Blockers/issues

---

## 📁 Project Structure (Recommended)

```
iPaint/
├── main.py                 # Entry point
├── config.py              # Configuration (thresholds, sizes, etc.)
├── requirements.txt       # Dependencies
│
├── preprocessing/
│   ├── __init__.py
│   ├── capture.py        # 1A
│   ├── standardize.py    # 1B
│   ├── color_convert.py  # 1C
│   ├── roi_processing.py # 1D
│   └── pipeline.py       # Integration
│
├── segmentation/
│   ├── __init__.py
│   ├── skin_detection.py      # 2A
│   ├── mask_refinement.py     # 2B
│   ├── morphology.py          # 2C
│   ├── robustness.py          # 2D
│   └── pipeline.py            # Integration
│
├── features/
│   ├── __init__.py
│   ├── contours.py            # 3A
│   ├── shape_analysis.py      # 3B
│   ├── convex_hull.py         # 3C
│   ├── defects_fingers.py     # 3D
│   └── pipeline.py            # Integration
│
├── classification/
│   ├── __init__.py
│   ├── feature_dict.py        # 4A
│   ├── classifier.py          # 4B
│   ├── visualizer.py          # 4C
│   ├── smoothing.py           # 4D
│   └── pipeline.py            # Integration
│
├── painting/
│   ├── __init__.py
│   ├── canvas.py
│   ├── brush.py
│   └── ui.py
│
└── tests/
    ├── test_preprocessing.py
    ├── test_segmentation.py
    ├── test_features.py
    └── test_classification.py
```

---

## 🚀 Development Best Practices

### Code Standards:
- ✅ Use functions, not scripts
- ✅ Document parameters and return values
- ✅ Add type hints
- ✅ Use constants from `config.py`

### Testing:
- ✅ Each module should be testable independently
- ✅ Use sample images/frames for testing
- ✅ Log intermediate results for debugging

### Git Workflow:
- Create branches: `feature/1A-capture`, `feature/2B-refinement`, etc.
- Merge to main when phase complete
- Tag releases: `v1.0-preprocessing`, `v2.0-segmentation`, etc.

---

## ⏱️ Timeline Estimate

| Phase | Duration | Status |
|-------|----------|--------|
| Setup | 1 day | ⏳ |
| Preprocessing | 2-3 days | ⏳ |
| Segmentation | 3-4 days | ⏳ |
| Feature Extraction | 2-3 days | ⏳ |
| Classification | 3-4 days | ⏳ |
| Painting Feature | 2-3 days | ⏳ |
| **Total** | **13-18 days** | - |

---

## 🎓 Learning Outcomes

Each person will master:
- 📷 Full computer vision pipeline
- 🤝 Real-time video processing
- 🧮 Image segmentation techniques
- 🔍 Feature extraction methods
- 🤖 Classification & gesture recognition
- 🎨 Interactive UI/UX

---

## 📝 Notes

- **Parallel Work**: All subtasks within a phase can be done in parallel
- **Integration Points**: At the end of each phase, integrate all 4 modules
- **Testing**: Test with different lighting, hand sizes, backgrounds
- **Performance**: Aim for 30+ FPS on standard hardware
- **Optional Enhancements**: ML models, hand tracking, multi-hand support

---

**Good luck! 🚀**
