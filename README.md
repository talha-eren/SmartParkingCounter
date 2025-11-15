## 🇬🇧 English

### 📝 Description

Smart parking space counter project. This project automatically detects parking spaces in videos and counts/visualizes empty and occupied parking spaces.

### 📋 Features

- **Automatic Parking Space Detection**: Analyzes parking spaces in real-time on video
- **Empty/Occupied Status Display**: Shows the status of each parking space with color codes (Green: Empty, Red: Occupied)
- **Statistics**: Displays total empty parking spaces and occupancy percentage
- **Interactive Parking Space Selection**: Manually select parking spaces from the first frame

### 🎥 Video

Project demonstration video:

[https://github.com/user-attachments/assets/video-demo](https://github.com/talha-eren/SmartParkingCounter/blob/main/video.mp4)

*(Note: Update the link above after uploading the video file to GitHub)*

Alternatively, you can watch the `result.mp4` file in the project folder.

### 🛠️ Installation

#### Requirements

```bash
pip install opencv-python numpy
```

#### Files

- `parking_space_picker.py`: Tool used to select parking spaces
- `parking_space_counter.py`: Main parking counter application
- `video.mp4`: Video file to be analyzed
- `first_frame.png`: First frame used to select parking spaces
- `CarParkPos`: File that stores the coordinates of selected parking spaces

### 📖 Usage

#### 1. Selecting Parking Spaces

First, to determine the locations of parking spaces:

```bash
python parking_space_picker.py
```

- **Left click**: Add parking space
- **Right click**: Remove parking space
- Selections are automatically saved to the `CarParkPos` file

#### 2. Running the Parking Counter

After selecting parking spaces:

```bash
python parking_space_counter.py
```

The program reads and analyzes the `video.mp4` file and displays the results.

- **'q' key**: Exit the program

### 🎨 Visual Features

- **Green squares**: Empty parking spaces (transparent overlay)
- **Red squares**: Occupied parking spaces
- **Top bar**: Empty parking space count (e.g., "BOS YER: 5/10")
- **Bottom bar**: Occupancy percentage (e.g., "DOLULUK: %50")

### ⚙️ Parameters

Adjustable parameters in the `parking_space_counter.py` file:

- `width = 27`: Parking space width (pixels)
- `height = 15`: Parking space height (pixels)
- `count < 150`: Empty parking space threshold value (values below this are considered empty)

You can adjust these values according to your video resolution.

### 📝 Notes

- The video file must be named `video.mp4`
- The first frame file must be saved as `first_frame.png`
- When selecting parking spaces, make sure to include the entire parking space
- You may need to adjust the `width` and `height` parameters for different video resolutions
