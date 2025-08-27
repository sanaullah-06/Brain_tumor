# 🧠 Brain Tumor Detection Application

A robust Python application for detecting and visualizing brain tumors in MRI scans using advanced computer vision algorithms and machine learning.

## ✨ Features

- **Tumor Detection**: AI-powered brain tumor detection using pre-trained neural networks
- **Tumor Visualization**: Advanced watershed segmentation for precise tumor region highlighting
- **User-Friendly GUI**: Intuitive Tkinter-based interface
- **Image Processing**: Robust image handling with multiple format support
- **Error Recovery**: Comprehensive error handling and fallback mechanisms
- **Real-time Processing**: Live image processing and visualization

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/sanaullah_06/Brain-Tumor-Detection.git
cd Brain-Tumor-Detection
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
# Install required packages
pip install -r requirements.txt
```

### Step 4: Download Model File

The application requires a pre-trained model file. Place `brain_tumor_detector.h5` in the project root directory.

## 📦 Dependencies

The following packages are automatically installed:

- **numpy** (≥1.24.0): Numerical computing and array operations
- **opencv-python** (≥4.5.0): Computer vision and image processing
- **Pillow** (≥8.0.0): Image handling and manipulation
- **tensorflow** (≥2.8.0): Machine learning framework for tumor detection
- **imutils** (≥0.5.4): Image processing utilities

## 🎯 Usage

### Starting the Application

```bash
# Make sure virtual environment is activated
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Run the application
python gui.py
```

### Using the Application

1. **Launch**: The application window will open with the main interface
2. **Browse Image**: Click "Browse" to select an MRI scan image
   - Supported formats: JPG, PNG, JPEG
3. **Choose Mode**:
   - **Detect Tumor**: AI-powered tumor detection with confidence score
   - **View Tumor Region**: Advanced visualization of tumor regions
4. **Process**: Click "View" button to process the image
5. **Results**: View the processed image with tumor highlighting

### Tumor Detection Mode

- Select "Detect Tumor" radio button
- Click "View" to analyze the image
- Results show "Tumor Detected" (red) or "No Tumor" (green)
- Confidence score indicates detection reliability

### Tumor Visualization Mode

- Select "View Tumor Region" radio button
- Click "View" to start visualization pipeline
- **Step 1**: Noise removal and image preprocessing
- **Step 2**: Watershed segmentation and tumor highlighting
- **Output**: Image with red boundaries and blue tumor regions

## 🔧 Technical Details

### Architecture

- **GUI Layer**: Tkinter-based user interface (`gui.py`)
- **Frame Management**: Multi-window interface system (`frames.py`)
- **Image Processing**: Computer vision algorithms (`displayTumor.py`)
- **AI Model**: TensorFlow-based tumor detection (`predictTumor.py`)

### Image Processing Pipeline

1. **Image Loading**: PIL/OpenCV image format conversion
2. **Preprocessing**: Grayscale conversion and adaptive thresholding
3. **Noise Removal**: Morphological operations (opening/closing)
4. **Segmentation**: Watershed algorithm for region detection
5. **Visualization**: Color-coded tumor region highlighting

### Error Handling

- Comprehensive try-catch blocks in all critical methods
- Fallback mechanisms for failed operations
- User-friendly error messages and logging
- Graceful degradation when features fail

## 🐛 Troubleshooting

### Common Issues

**Application crashes on startup:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate
# Check Python version (3.8+ required)
python --version
```

**Import errors:**
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**Model file missing:**
- Ensure `brain_tumor_detector.h5` is in the project directory
- Check file permissions and accessibility

**Image display issues:**
- Verify image format compatibility (JPG, PNG, JPEG)
- Check image file integrity
- Ensure sufficient system memory

**Performance issues:**
- Close other applications to free memory
- Use smaller image files for testing
- Check system resources

### Debug Mode

Enable detailed logging by running:
```bash
python -u gui.py 2>&1 | tee app.log
```

## 📁 Project Structure

```
Brain-Tumor-Detection/
├── gui.py                 # Main GUI application
├── frames.py              # Multi-window frame management
├── displayTumor.py        # Tumor visualization algorithms
├── predictTumor.py        # AI model integration
├── requirements.txt       # Python dependencies
├── brain_tumor_detector.h5 # Pre-trained model (not included)
├── README.md              # This file
└── venv/                  # Virtual environment (created during setup)
```

## 🔬 Advanced Features

### Custom Image Processing

The application supports custom image processing pipelines:
- Modify `displayTumor.py` for different segmentation algorithms
- Adjust threshold parameters in `removeNoise()` method
- Customize watershed parameters in `displayTumor()` method

### Model Integration

Integrate custom models by modifying `predictTumor.py`:
- Replace model file path
- Adjust input preprocessing
- Modify output interpretation

### GUI Customization

Customize the interface in `gui.py`:
- Modify window dimensions and layout
- Add new controls and features
- Customize color schemes and fonts

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Original repository contributors
- OpenCV community for computer vision algorithms
- TensorFlow team for machine learning framework
- PIL/Pillow developers for image processing capabilities

## 📞 Support

For issues and questions:
- Create an issue on GitHub
- Check the troubleshooting section above
- Review console output for error messages

## 🔄 Updates

To update the application:
```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

---

**Note**: This application is for educational and research purposes. Always consult medical professionals for actual medical diagnosis and treatment decisions.