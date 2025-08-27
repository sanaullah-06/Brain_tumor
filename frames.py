import tkinter
from PIL import ImageTk
from PIL import Image
import cv2 as cv

class Frames:
    def __init__(self, mainObj, MainWin, wWidth, wHeight, function, Object, xAxis=10, yAxis=10):
        self.xAxis = xAxis
        self.yAxis = yAxis
        self.MainWindow = MainWin
        self.MainObj = mainObj
        self.MainWindow.title("Brain Tumor Detection")
        
        # Initialize attributes
        self.winFrame = None
        self.btnClose = None
        self.btnView = None
        self.image = None
        self.method = None
        self.callingObj = None
        self.labelImg = None
        self.photo_image = None
        
        if (Object != 0):
            self.callingObj = Object

        if (function != 0):
            self.method = function

        self.winFrame = tkinter.Frame(self.MainWindow, width=wWidth, height=wHeight)
        self.winFrame['borderwidth'] = 5
        self.winFrame['relief'] = 'ridge'
        self.winFrame.place(x=xAxis, y=yAxis)

        self.btnClose = tkinter.Button(self.winFrame, text="Close", width=8,
                                      command=lambda: self.quitProgram(self.MainWindow))
        self.btnClose.place(x=1020, y=600)
        self.btnView = tkinter.Button(self.winFrame, text="View", width=8, command=lambda: self.NextWindow(self.method))
        self.btnView.place(x=900, y=600)


    def setCallObject(self, obj):
        self.callingObj = obj


    def setMethod(self, function):
        self.method = function


    def quitProgram(self, window):
        self.MainWindow.destroy()


    def getFrames(self):
        return self.winFrame


    def unhide(self):
        self.winFrame.place(x=self.xAxis, y=self.yAxis)


    def hide(self):
        self.winFrame.place_forget()


    def NextWindow(self, methodToExecute):
        listWF = list(self.MainObj.listOfWinFrame)

        if (self.method == 0 or self.callingObj == 0):
            print("Calling Method or the Object from which Method is called is 0")
            return

        if (self.method != 1):
            methodToExecute()
        if (self.callingObj == self.MainObj.DT):
            img = self.MainObj.DT.getImage()
        else:
            print("Error: No specified object for getImage() function")

        jpgImg = Image.fromarray(img)
        current = 0

        for i in range(len(listWF)):
            listWF[i].hide()
            if (listWF[i] == self):
                current = i

        if (current == len(listWF) - 1):
            listWF[current].unhide()
            listWF[current].readImage(jpgImg)
            listWF[current].displayImage()
            self.btnView['state'] = 'disable'
        else:
            listWF[current + 1].unhide()
            listWF[current + 1].readImage(jpgImg)
            listWF[current + 1].displayImage()

        print("Step " + str(current) + " Extraction complete!")


    def removeComponent(self):
        self.btnClose.destroy()
        self.btnView.destroy()


    def readImage(self, img):
        self.image = img


    def displayImage(self):
        try:
            if self.image is None:
                print("No image to display")
                return
            
            # Handle numpy arrays (OpenCV images)
            if hasattr(self.image, 'shape'):
                # Convert BGR to RGB for PIL
                if len(self.image.shape) == 3 and self.image.shape[2] == 3:
                    rgb_image = cv.cvtColor(self.image, cv.COLOR_BGR2RGB)
                    pil_image = Image.fromarray(rgb_image)
                else:
                    pil_image = Image.fromarray(self.image)
            else:
                # Handle PIL images
                pil_image = self.image
            
            # Resize image for display
            imgTk = pil_image.resize((250, 250), Image.Resampling.LANCZOS)
            imgTk = ImageTk.PhotoImage(image=imgTk)
            
            # Store reference to prevent garbage collection
            self.photo_image = imgTk
            
            # Create or update label
            if self.labelImg is None:
                self.labelImg = tkinter.Label(self.winFrame, image=imgTk)
                self.labelImg.place(x=700, y=150)
            else:
                self.labelImg.configure(image=imgTk)
                
            print("Image displayed successfully")
            
        except Exception as e:
            print(f"Error displaying image: {e}")
            # Create a simple error image
            error_img = Image.new('RGB', (250, 250), color='red')
            error_imgTk = ImageTk.PhotoImage(error_img)
            self.photo_image = error_imgTk
            
            if self.labelImg is None:
                self.labelImg = tkinter.Label(self.winFrame, image=error_imgTk)
                self.labelImg.place(x=700, y=150)
            else:
                self.labelImg.configure(image=error_imgTk)
