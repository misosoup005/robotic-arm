# Robotic arm

A camera-based arm tracker for an NXT robotics project. The prototype is designed to track the right hip, shoulder, elbow and wrist, calculate both angles and display the elbow angle.

The longer-term goal is to control a bottom-mounted robotic arm by moving your own arm. A separate camera faces the operator. Motor control and the physical arm are still in development.

ArmTracker inherits `detect()` from [tracker.py](src/tracker.py) and still defines its own `close()`. The hand model is present locally. The hand tracker checks for missing hands and out-of-frame points before returning landmarks 0, 4, 8 and 9 from the first hand. It ignores handedness. The grip calculation still fails because the coordinate differences are passed as separate norm arguments. The vertical fingertip difference also uses frame width. The loop runs both detectors on the same frame and passes each result to its own extractor. No grip ratio is displayed.

## Run the tracker

The unfinished duplicate `forward_kinematics()` in `src/main.py` currently causes a syntax error at line 69. Remove that block before running the tracker. The standalone simulation runs separately.

From the repository root on macOS or Linux, use Python 3.14 and a webcam. Startup requires both `models/pose_landmarker_full.task` and `models/hand_landmarker.task`. Both models are tracked in Git.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/main.py
```

Allow camera access if prompted. The app opens camera index `0`. To use another camera, change `index` in [main.py](src/main.py). Press **q** with the camera window focused to quit.

## Expected elbow readings

Keep your right shoulder, elbow and wrist visible. Move your arm parallel to the camera image so the camera can see the bend.

| Pose | Expected reading |
| --- | --- |
| Arm extended straight | About 180° |
| Forearm perpendicular to upper arm | About 90° |
| Wrist moving toward shoulder | Decreasing angle |

The reading measures the bend in the 2D image. Pointing your forearm toward the lens can change the reading even if your elbow stays at the same angle.

## How it works

1. [main.py](src/main.py) captures frames with OpenCV and timestamps them for MediaPipe video processing.
2. [arm_tracker.py](src/arm_tracker.py) tracks one person. It accepts either arm, and the camera loop selects the right one. The shoulder, elbow and wrist must be in frame with visibility scores of at least 0.7. The hip is returned without these checks.
3. The tracker scales horizontal and vertical differences by frame width and height. This preserves angles on rectangular video frames.
4. `calculate_angle` measures the angle at the middle of three landmarks. For the elbow, pass the shoulder, elbow and wrist in that order. The function clips the normalised dot product to the range −1 to 1 before applying inverse cosine.
5. The drawing loop shows “Get your body in Frame” when either group is missing, skips that group and draws circles for each detected point. It connects adjacent points within each group and labels the elbow only during the body iteration.

## Troubleshooting

- **Model file missing** — Run from the repository root and check that `models/pose_landmarker_full.task` is present.
- **Overlapping joints** — If either segment has zero length, the calculation returns `None`. The elbow label skips unavailable readings.

## 3D simulation in progress

Run `python src/simulation.py` for a repeating 360-frame base rotation. Yaw increases by 1° per frame while shoulder elevation ranges from 30° to 90° and the elbow angle ranges from 75° to 165°.

`forward_kinematics()` returns shoulder, elbow and wrist positions using a 16 cm upper arm and a 12 cm forearm. Camera integration is pending.

## Next milestones

- Display the shoulder angle at the shoulder when available.
- Check hip visibility and frame bounds before calculating shoulder elevation.
- Correct and display the grip ratio before mapping it to the gripper.
- Map tracked movements to robot joints and test the physical arm.
