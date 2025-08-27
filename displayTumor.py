import numpy as np
import cv2 as cv


class DisplayTumor:
    def __init__(self):
        self.curImg = None
        self.Img = None
        self.thresh = None
        self.kernel = None
        self.ret = None
        self.originalImg = None

    def readImage(self, img):
        """Read and prepare image for processing"""
        try:
            # Convert PIL image to numpy array if needed
            if hasattr(img, 'convert'):
                img = np.array(img.convert('RGB'))
            
            # Ensure image is in BGR format for OpenCV
            if len(img.shape) == 3 and img.shape[2] == 3:
                # Convert RGB to BGR if needed
                if img.dtype == np.uint8:
                    img = cv.cvtColor(img, cv.COLOR_RGB2BGR)
            
            self.originalImg = img.copy()
            self.Img = img.copy()
            self.curImg = img.copy()
            
            # Convert to grayscale for thresholding
            if len(img.shape) == 3:
                gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
            else:
                gray = img.copy()
            
            # Apply adaptive thresholding for better results
            self.thresh = cv.adaptiveThreshold(gray, 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                            cv.THRESH_BINARY_INV, 11, 2)
            
            print("Image loaded successfully")
            
        except Exception as e:
            print(f"Error in readImage: {e}")
            # Fallback to simple thresholding
            if len(img.shape) == 3:
                gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
            else:
                gray = img.copy()
            self.ret, self.thresh = cv.threshold(gray, 0, 255, cv.THRESH_BINARY_INV + cv.THRESH_OTSU)

    def getImage(self):
        """Return current processed image"""
        if self.curImg is None:
            return self.originalImg if self.originalImg is not None else np.zeros((100, 100, 3), dtype=np.uint8)
        return self.curImg

    def removeNoise(self):
        """Remove noise from the thresholded image"""
        try:
            if self.thresh is None:
                print("No threshold image available, creating one...")
                if self.curImg is not None:
                    if len(self.curImg.shape) == 3:
                        gray = cv.cvtColor(self.curImg, cv.COLOR_BGR2GRAY)
                    else:
                        gray = self.curImg.copy()
                    self.thresh = cv.adaptiveThreshold(gray, 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                                    cv.THRESH_BINARY_INV, 11, 2)
                else:
                    print("No image available for processing")
                    return
            
            # Create kernel for morphological operations
            self.kernel = np.ones((3, 3), np.uint8)
            
            # Remove noise using morphological opening
            opening = cv.morphologyEx(self.thresh, cv.MORPH_OPEN, self.kernel, iterations=2)
            
            # Fill holes using morphological closing
            closing = cv.morphologyEx(opening, cv.MORPH_CLOSE, self.kernel, iterations=2)
            
            # Update current image
            self.curImg = closing
            
            print("Noise removal completed successfully")
            
        except Exception as e:
            print(f"Error in removeNoise: {e}")
            # Fallback: use original threshold
            self.curImg = self.thresh if self.thresh is not None else self.originalImg

    def displayTumor(self):
        """Display tumor regions using watershed segmentation"""
        try:
            if self.curImg is None:
                print("No processed image available")
                return
            
            # Ensure we have a binary image
            if len(self.curImg.shape) == 3:
                # Convert to grayscale if it's a color image
                gray = cv.cvtColor(self.curImg, cv.COLOR_BGR2GRAY)
            else:
                gray = self.curImg.copy()
            
            # Ensure binary format
            _, binary = cv.threshold(gray, 127, 255, cv.THRESH_BINARY)
            
            # Ensure kernel is initialized
            if self.kernel is None:
                self.kernel = np.ones((3, 3), np.uint8)
            
            # Sure background area
            sure_bg = cv.dilate(binary, self.kernel, iterations=3)
            
            # Finding sure foreground area
            dist_transform = cv.distanceTransform(binary, cv.DIST_L2, 5)
            
            # Normalize distance transform
            cv.normalize(dist_transform, dist_transform, 0, 1.0, cv.NORM_MINMAX)
            
            # Threshold to get sure foreground
            _, sure_fg = cv.threshold(dist_transform, 0.7, 255, 0)
            sure_fg = np.uint8(sure_fg)
            
            # Find unknown region
            unknown = cv.subtract(sure_bg, sure_fg)
            
            # Marker labelling
            ret, markers = cv.connectedComponents(sure_fg)
            
            # Add one to all labels so that sure background is not 0, but 1
            markers = markers + 1
            
            # Now mark the region of unknown with zero
            markers[unknown == 255] = 0
            
            # Apply watershed
            markers = cv.watershed(self.originalImg, markers)
            
            # Create output image
            output_img = self.originalImg.copy()
            
            # Mark watershed boundaries in red
            output_img[markers == -1] = [0, 0, 255]  # Red color for boundaries
            
            # Mark tumor regions in blue
            tumor_mask = (markers > 1).astype(np.uint8) * 255
            output_img[tumor_mask > 0] = [255, 0, 0]  # Blue color for tumor regions
            
            # Update current image
            self.curImg = output_img
            
            print("Tumor visualization completed successfully")
            
        except Exception as e:
            print(f"Error in displayTumor: {e}")
            # Fallback: return original image with simple highlighting
            if self.originalImg is not None:
                self.curImg = self.originalImg.copy()
                # Add a simple border
                cv.rectangle(self.curImg, (10, 10), (self.curImg.shape[1]-10, self.curImg.shape[0]-10), (0, 255, 0), 2)