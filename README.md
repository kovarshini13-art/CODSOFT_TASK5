# Face Detection System
This project is a real-time face detection system built using **OpenCV** and a pre-trained **Haar Cascade classifier**. It detects human faces from a webcam feed and highlights them with bounding boxes.

## Features

* Real-time face detection using webcam
* Uses pre-trained Haar Cascade model
* Draws rectangles around detected faces
* Labels detected faces
* Displays number of faces detected

## How It Works

* The webcam captures live video frames
* Each frame is converted to grayscale
* The Haar Cascade classifier detects faces
* Rectangles are drawn around detected faces

## Project Structure

face_detection/
- main.py       # Main program
- README.md     # Documentation
## How to Run

1. Install required library:
pip install opencv-python
2. Run the program:
python main.py

## Output

* Webcam window opens
* Faces are detected in real-time
* Blue rectangles appear around faces
* Face count is displayed

## Technologies Used

* Python
* OpenCV
* Haar Cascade Classifier

## Future Improvements

* Face recognition (identify individuals)
* Detect faces from images/video files
* Improve accuracy using deep learning models

## Acknowledgement

This project was developed as part of the **CodSoft Artificial Intelligence Internship**, focusing on computer vision concepts.

## Author

**Kovarshini R V**
