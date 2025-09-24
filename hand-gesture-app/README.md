# Hand Gesture Recognition Application

This project is a real-time hand gesture recognition application that utilizes a webcam to detect hand gestures and display a virtual skeleton over the hand. The application recognizes simple gestures such as a closed fist, open hand, thumbs up, and two fingers in a V shape. Each gesture triggers specific actions.

## Project Structure

```
hand-gesture-app
├── src
│   ├── main.py                # Entry point of the application
│   ├── gesture_recognition.py  # Contains the GestureRecognizer class
│   ├── skeleton_drawer.py      # Contains the SkeletonDrawer class
│   ├── actions.py              # Defines actions for recognized gestures
│   └── utils.py                # Utility functions for the application
├── requirements.txt            # Lists project dependencies
└── README.md                   # Documentation for the project
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd hand-gesture-app
   ```

2. **Create a virtual environment (optional but recommended):**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the required dependencies:**
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the application, execute the following command in your terminal:

```
python src/main.py
```

This will initialize the webcam, capture video frames, and process them for hand detection and gesture recognition. The video feed will be displayed in a window, and recognized gestures will trigger specific actions.

## Modifying Gesture Actions

You can modify the actions associated with each gesture by editing the `actions.py` file. This file contains a dictionary that maps recognized gestures to specific functions that define the actions to be taken.

## Dependencies

This project requires the following Python packages:

- OpenCV
- Mediapipe

Make sure to install these packages using the `requirements.txt` file provided.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.