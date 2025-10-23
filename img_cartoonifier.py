import cv2
import numpy as np

# === Step 1: Read Image ===
# Replace 'your_image.jpg' with the path to your own image
img = cv2.imread("C:\XboxGames\pythonVS\.venv\color.jpg")

# Check if the image loaded properly
if img is None:
    print("Error: Could not load image. Check the file path.")
    exit()

# Resize image for consistency
img = cv2.resize(img, (600, 600))

# === Step 2: Convert to Grayscale ===
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# === Step 3: Apply Median Blur ===
gray_blur = cv2.medianBlur(gray, 5)

# === Step 4: Detect Edges ===
edges = cv2.adaptiveThreshold(
    gray_blur, 255,
    cv2.ADAPTIVE_THRESH_MEAN_C,
    cv2.THRESH_BINARY,
    blockSize=9,
    C=9
)

# === Step 5: Apply Bilateral Filter for Color Smoothing ===
color = cv2.bilateralFilter(img, d=9, sigmaColor=300, sigmaSpace=300)

# === Step 6: Combine Edges and Color ===
cartoon = cv2.bitwise_and(color, color, mask=edges)

# === Step 7: Display the Results ===
cv2.imshow("Original Image", img)
cv2.imshow("Cartoonified Image", cartoon)

# Wait for a key press and close windows
cv2.waitKey(0)
cv2.destroyAllWindows()

# === Step 8: Save the Cartoon Image ===
cv2.imwrite("cartoon_output.jpg", cartoon)
print("Cartoon image saved as 'cartoon_output.jpg'")
