# CSC510 — OpenCV milestone

Load a course image, display it in an OpenCV window, and save a lossless PNG copy beside the script.

## Windows setup

Keep the project in a folder on your desktop. Download the brain or numbers image from Canvas into that folder. In PowerShell, run the following from the project directory, replacing `brain.png` with the actual filename:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install opencv-python
.\.venv\Scripts\python.exe opencv_image.py "brain.png"
```

Check the terminal for the OpenCV version and output path. Press any key in the image window to close it. Open the resulting PNG to compare it with the original. Running again replaces the previous copy.
