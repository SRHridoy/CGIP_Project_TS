"""
Computer Graphics and Digital Image Processing Application
A comprehensive Streamlit app showcasing advanced image processing and computer graphics techniques
"""

import streamlit as st
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import matplotlib.pyplot as plt
from io import BytesIO
import base64

# Page configuration
st.set_page_config(
    page_title="Image Processing & Graphics Studio",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        padding: 10px;
        border-radius: 5px;
    }
    .stSelectbox {
        margin-bottom: 20px;
    }
    h1 {
        color: #2E86AB;
        text-align: center;
    }
    h2 {
        color: #A23B72;
    }
    </style>
    """, unsafe_allow_html=True)

# Title
st.title("🎨 Computer Graphics & Digital Image Processing Studio")
st.markdown("### Advanced Image Processing and Graphics Application")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("📁 Upload Image")
    uploaded_file = st.file_uploader("Choose an image...", type=['jpg', 'jpeg', 'png', 'bmp'])
    
    st.markdown("---")
    st.header("🎯 Select Operation")
    
    operation_category = st.selectbox(
        "Category",
        ["Image Filters", "Geometric Transformations", "Color Processing", 
         "Edge Detection", "Morphological Operations", "Histogram Operations",
         "Advanced Effects", "Computer Graphics", "Image Analysis"]
    )

# Helper functions
def pil_to_cv2(pil_image):
    """Convert PIL Image to OpenCV format"""
    return cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)

def cv2_to_pil(cv2_image):
    """Convert OpenCV image to PIL format"""
    return Image.fromarray(cv2.cvtColor(cv2_image, cv2.COLOR_BGR2RGB))

def download_button(img, filename="processed_image.png"):
    """Create a download button for processed image"""
    buffered = BytesIO()
    img.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    href = f'<a href="data:file/png;base64,{img_str}" download="{filename}">📥 Download Processed Image</a>'
    st.markdown(href, unsafe_allow_html=True)

# Main processing logic
if uploaded_file is not None:
    # Load image
    image = Image.open(uploaded_file)
    img_cv2 = pil_to_cv2(image)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📷 Original Image")
        st.image(image, use_container_width=True)
    
    with col2:
        st.subheader("✨ Processed Image")
        
        # IMAGE FILTERS
        if operation_category == "Image Filters":
            filter_type = st.sidebar.selectbox(
                "Select Filter",
                ["Gaussian Blur", "Median Blur", "Bilateral Filter", "Sharpen", 
                 "Emboss", "Sepia", "Vintage", "Cool", "Warm"]
            )
            
            if filter_type == "Gaussian Blur":
                kernel_size = st.sidebar.slider("Kernel Size", 1, 31, 5, step=2)
                blurred = cv2.GaussianBlur(img_cv2, (kernel_size, kernel_size), 0)
                result = cv2_to_pil(blurred)
                
            elif filter_type == "Median Blur":
                kernel_size = st.sidebar.slider("Kernel Size", 1, 31, 5, step=2)
                blurred = cv2.medianBlur(img_cv2, kernel_size)
                result = cv2_to_pil(blurred)
                
            elif filter_type == "Bilateral Filter":
                d = st.sidebar.slider("Diameter", 1, 15, 9)
                sigma_color = st.sidebar.slider("Sigma Color", 10, 150, 75)
                sigma_space = st.sidebar.slider("Sigma Space", 10, 150, 75)
                filtered = cv2.bilateralFilter(img_cv2, d, sigma_color, sigma_space)
                result = cv2_to_pil(filtered)
                
            elif filter_type == "Sharpen":
                kernel = np.array([[-1,-1,-1], [-1,9,-1], [-1,-1,-1]])
                sharpened = cv2.filter2D(img_cv2, -1, kernel)
                result = cv2_to_pil(sharpened)
                
            elif filter_type == "Emboss":
                kernel = np.array([[-2,-1,0], [-1,1,1], [0,1,2]])
                embossed = cv2.filter2D(img_cv2, -1, kernel)
                embossed = cv2.cvtColor(embossed, cv2.COLOR_BGR2GRAY)
                result = Image.fromarray(embossed)
                
            elif filter_type == "Sepia":
                sepia_filter = np.array([[0.272, 0.534, 0.131],
                                        [0.349, 0.686, 0.168],
                                        [0.393, 0.769, 0.189]])
                sepia_img = cv2.transform(img_cv2, sepia_filter)
                sepia_img = np.clip(sepia_img, 0, 255).astype(np.uint8)
                result = cv2_to_pil(sepia_img)
                
            elif filter_type == "Vintage":
                sepia_filter = np.array([[0.393, 0.769, 0.189],
                                        [0.349, 0.686, 0.168],
                                        [0.272, 0.534, 0.131]])
                vintage = cv2.transform(img_cv2, sepia_filter)
                vintage = np.clip(vintage, 0, 255).astype(np.uint8)
                vintage = cv2.GaussianBlur(vintage, (3, 3), 0)
                result = cv2_to_pil(vintage)
                
            elif filter_type == "Cool":
                cool_img = img_cv2.copy().astype(np.float32)
                cool_img[:,:,0] = np.clip(cool_img[:,:,0] * 1.2, 0, 255)  # Increase blue
                cool_img[:,:,2] = np.clip(cool_img[:,:,2] * 0.8, 0, 255)  # Decrease red
                result = cv2_to_pil(cool_img.astype(np.uint8))
                
            elif filter_type == "Warm":
                warm_img = img_cv2.copy().astype(np.float32)
                warm_img[:,:,2] = np.clip(warm_img[:,:,2] * 1.2, 0, 255)  # Increase red
                warm_img[:,:,0] = np.clip(warm_img[:,:,0] * 0.8, 0, 255)  # Decrease blue
                result = cv2_to_pil(warm_img.astype(np.uint8))
            
            st.image(result, use_container_width=True)
            download_button(result, f"{filter_type.lower().replace(' ', '_')}.png")
        
        # GEOMETRIC TRANSFORMATIONS
        elif operation_category == "Geometric Transformations":
            transform_type = st.sidebar.selectbox(
                "Select Transformation",
                ["Rotate", "Scale", "Flip Horizontal", "Flip Vertical", 
                 "Perspective Transform", "Affine Transform", "Shear"]
            )
            
            if transform_type == "Rotate":
                angle = st.sidebar.slider("Rotation Angle", -180, 180, 45)
                result = image.rotate(angle, expand=True)
                
            elif transform_type == "Scale":
                scale_factor = st.sidebar.slider("Scale Factor", 0.1, 3.0, 1.0, 0.1)
                new_size = (int(image.width * scale_factor), int(image.height * scale_factor))
                result = image.resize(new_size, Image.LANCZOS)
                
            elif transform_type == "Flip Horizontal":
                result = image.transpose(Image.FLIP_LEFT_RIGHT)
                
            elif transform_type == "Flip Vertical":
                result = image.transpose(Image.FLIP_TOP_BOTTOM)
                
            elif transform_type == "Perspective Transform":
                h, w = img_cv2.shape[:2]
                pts1 = np.float32([[0, 0], [w, 0], [0, h], [w, h]])
                offset = st.sidebar.slider("Perspective Offset", 0, 200, 50)
                pts2 = np.float32([[offset, 0], [w-offset, offset], [0, h], [w, h-offset]])
                matrix = cv2.getPerspectiveTransform(pts1, pts2)
                transformed = cv2.warpPerspective(img_cv2, matrix, (w, h))
                result = cv2_to_pil(transformed)
                
            elif transform_type == "Affine Transform":
                h, w = img_cv2.shape[:2]
                pts1 = np.float32([[50, 50], [w-50, 50], [50, h-50]])
                offset = st.sidebar.slider("Affine Offset", 0, 100, 30)
                pts2 = np.float32([[50+offset, 50], [w-50-offset, 50+offset], [50, h-50]])
                matrix = cv2.getAffineTransform(pts1, pts2)
                transformed = cv2.warpAffine(img_cv2, matrix, (w, h))
                result = cv2_to_pil(transformed)
                
            elif transform_type == "Shear":
                h, w = img_cv2.shape[:2]
                shear_factor = st.sidebar.slider("Shear Factor", -1.0, 1.0, 0.5, 0.1)
                matrix = np.float32([[1, shear_factor, 0], [0, 1, 0]])
                sheared = cv2.warpAffine(img_cv2, matrix, (w + int(h * abs(shear_factor)), h))
                result = cv2_to_pil(sheared)
            
            st.image(result, use_container_width=True)
            download_button(result, f"{transform_type.lower().replace(' ', '_')}.png")
        
        # COLOR PROCESSING
        elif operation_category == "Color Processing":
            color_op = st.sidebar.selectbox(
                "Select Operation",
                ["Grayscale", "HSV", "LAB", "YCrCb", "Brightness", "Contrast", 
                 "Saturation", "Hue Shift", "Color Balance", "Posterize"]
            )
            
            if color_op == "Grayscale":
                gray = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2GRAY)
                result = Image.fromarray(gray)
                
            elif color_op == "HSV":
                hsv = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2HSV)
                result = Image.fromarray(hsv)
                
            elif color_op == "LAB":
                lab = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2LAB)
                result = Image.fromarray(lab)
                
            elif color_op == "YCrCb":
                ycrcb = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2YCrCb)
                result = Image.fromarray(ycrcb)
                
            elif color_op == "Brightness":
                factor = st.sidebar.slider("Brightness Factor", 0.1, 3.0, 1.0, 0.1)
                enhancer = ImageEnhance.Brightness(image)
                result = enhancer.enhance(factor)
                
            elif color_op == "Contrast":
                factor = st.sidebar.slider("Contrast Factor", 0.1, 3.0, 1.0, 0.1)
                enhancer = ImageEnhance.Contrast(image)
                result = enhancer.enhance(factor)
                
            elif color_op == "Saturation":
                factor = st.sidebar.slider("Saturation Factor", 0.0, 3.0, 1.0, 0.1)
                enhancer = ImageEnhance.Color(image)
                result = enhancer.enhance(factor)
                
            elif color_op == "Hue Shift":
                shift = st.sidebar.slider("Hue Shift", -180, 180, 0)
                hsv = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2HSV).astype(np.float32)
                hsv[:,:,0] = (hsv[:,:,0] + shift) % 180
                shifted = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
                result = cv2_to_pil(shifted)
                
            elif color_op == "Color Balance":
                r_factor = st.sidebar.slider("Red", 0.5, 1.5, 1.0, 0.1)
                g_factor = st.sidebar.slider("Green", 0.5, 1.5, 1.0, 0.1)
                b_factor = st.sidebar.slider("Blue", 0.5, 1.5, 1.0, 0.1)
                balanced = img_cv2.copy().astype(np.float32)
                balanced[:,:,2] *= r_factor
                balanced[:,:,1] *= g_factor
                balanced[:,:,0] *= b_factor
                balanced = np.clip(balanced, 0, 255).astype(np.uint8)
                result = cv2_to_pil(balanced)
                
            elif color_op == "Posterize":
                levels = st.sidebar.slider("Color Levels", 2, 8, 4)
                posterized = np.floor(img_cv2 / (256 / levels)) * (256 / levels)
                result = cv2_to_pil(posterized.astype(np.uint8))
            
            st.image(result, use_container_width=True)
            download_button(result, f"{color_op.lower().replace(' ', '_')}.png")
        
        # EDGE DETECTION
        elif operation_category == "Edge Detection":
            edge_method = st.sidebar.selectbox(
                "Select Method",
                ["Canny", "Sobel", "Laplacian", "Prewitt", "Scharr"]
            )
            
            gray = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2GRAY)
            
            if edge_method == "Canny":
                threshold1 = st.sidebar.slider("Threshold 1", 0, 255, 100)
                threshold2 = st.sidebar.slider("Threshold 2", 0, 255, 200)
                edges = cv2.Canny(gray, threshold1, threshold2)
                result = Image.fromarray(edges)
                
            elif edge_method == "Sobel":
                ksize = st.sidebar.slider("Kernel Size", 1, 7, 3, step=2)
                sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=ksize)
                sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=ksize)
                sobel = np.sqrt(sobelx**2 + sobely**2)
                sobel = np.uint8(np.clip(sobel, 0, 255))
                result = Image.fromarray(sobel)
                
            elif edge_method == "Laplacian":
                ksize = st.sidebar.slider("Kernel Size", 1, 7, 3, step=2)
                laplacian = cv2.Laplacian(gray, cv2.CV_64F, ksize=ksize)
                laplacian = np.uint8(np.clip(np.abs(laplacian), 0, 255))
                result = Image.fromarray(laplacian)
                
            elif edge_method == "Prewitt":
                kernelx = np.array([[1, 0, -1], [1, 0, -1], [1, 0, -1]])
                kernely = np.array([[1, 1, 1], [0, 0, 0], [-1, -1, -1]])
                prewittx = cv2.filter2D(gray, -1, kernelx)
                prewitty = cv2.filter2D(gray, -1, kernely)
                prewitt = np.sqrt(prewittx**2 + prewitty**2)
                result = Image.fromarray(np.uint8(prewitt))
                
            elif edge_method == "Scharr":
                scharrx = cv2.Scharr(gray, cv2.CV_64F, 1, 0)
                scharry = cv2.Scharr(gray, cv2.CV_64F, 0, 1)
                scharr = np.sqrt(scharrx**2 + scharry**2)
                scharr = np.uint8(np.clip(scharr, 0, 255))
                result = Image.fromarray(scharr)
            
            st.image(result, use_container_width=True)
            download_button(result, f"{edge_method.lower()}_edges.png")
        
        # MORPHOLOGICAL OPERATIONS
        elif operation_category == "Morphological Operations":
            morph_op = st.sidebar.selectbox(
                "Select Operation",
                ["Erosion", "Dilation", "Opening", "Closing", "Gradient", 
                 "Top Hat", "Black Hat"]
            )
            
            kernel_size = st.sidebar.slider("Kernel Size", 1, 21, 5, step=2)
            iterations = st.sidebar.slider("Iterations", 1, 10, 1)
            kernel = np.ones((kernel_size, kernel_size), np.uint8)
            
            if morph_op == "Erosion":
                eroded = cv2.erode(img_cv2, kernel, iterations=iterations)
                result = cv2_to_pil(eroded)
                
            elif morph_op == "Dilation":
                dilated = cv2.dilate(img_cv2, kernel, iterations=iterations)
                result = cv2_to_pil(dilated)
                
            elif morph_op == "Opening":
                opening = cv2.morphologyEx(img_cv2, cv2.MORPH_OPEN, kernel)
                result = cv2_to_pil(opening)
                
            elif morph_op == "Closing":
                closing = cv2.morphologyEx(img_cv2, cv2.MORPH_CLOSE, kernel)
                result = cv2_to_pil(closing)
                
            elif morph_op == "Gradient":
                gradient = cv2.morphologyEx(img_cv2, cv2.MORPH_GRADIENT, kernel)
                result = cv2_to_pil(gradient)
                
            elif morph_op == "Top Hat":
                tophat = cv2.morphologyEx(img_cv2, cv2.MORPH_TOPHAT, kernel)
                result = cv2_to_pil(tophat)
                
            elif morph_op == "Black Hat":
                blackhat = cv2.morphologyEx(img_cv2, cv2.MORPH_BLACKHAT, kernel)
                result = cv2_to_pil(blackhat)
            
            st.image(result, use_container_width=True)
            download_button(result, f"{morph_op.lower().replace(' ', '_')}.png")
        
        # HISTOGRAM OPERATIONS
        elif operation_category == "Histogram Operations":
            hist_op = st.sidebar.selectbox(
                "Select Operation",
                ["Histogram Equalization", "CLAHE", "Adaptive Histogram", "Show Histogram"]
            )
            
            if hist_op == "Histogram Equalization":
                gray = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2GRAY)
                equalized = cv2.equalizeHist(gray)
                result = Image.fromarray(equalized)
                st.image(result, use_container_width=True)
                download_button(result, "histogram_equalized.png")
                
            elif hist_op == "CLAHE":
                clip_limit = st.sidebar.slider("Clip Limit", 1.0, 10.0, 2.0, 0.5)
                tile_size = st.sidebar.slider("Tile Grid Size", 2, 16, 8)
                gray = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2GRAY)
                clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=(tile_size, tile_size))
                cl1 = clahe.apply(gray)
                result = Image.fromarray(cl1)
                st.image(result, use_container_width=True)
                download_button(result, "clahe.png")
                
            elif hist_op == "Adaptive Histogram":
                ycrcb = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2YCrCb)
                ycrcb[:,:,0] = cv2.equalizeHist(ycrcb[:,:,0])
                result_cv2 = cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2BGR)
                result = cv2_to_pil(result_cv2)
                st.image(result, use_container_width=True)
                download_button(result, "adaptive_hist.png")
                
            elif hist_op == "Show Histogram":
                fig, axes = plt.subplots(1, 3, figsize=(15, 5))
                colors = ('b', 'g', 'r')
                for i, color in enumerate(colors):
                    hist = cv2.calcHist([img_cv2], [i], None, [256], [0, 256])
                    axes[i].plot(hist, color=color)
                    axes[i].set_title(f'{color.upper()} Channel')
                    axes[i].set_xlim([0, 256])
                plt.tight_layout()
                st.pyplot(fig)
        
        # ADVANCED EFFECTS
        elif operation_category == "Advanced Effects":
            effect = st.sidebar.selectbox(
                "Select Effect",
                ["Cartoonize", "Pencil Sketch", "Oil Painting", "HDR", 
                 "Vignette", "Pixelate", "Mosaic", "Noise"]
            )
            
            if effect == "Cartoonize":
                gray = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2GRAY)
                gray = cv2.medianBlur(gray, 5)
                edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, 
                                             cv2.THRESH_BINARY, 9, 9)
                color = cv2.bilateralFilter(img_cv2, 9, 300, 300)
                cartoon = cv2.bitwise_and(color, color, mask=edges)
                result = cv2_to_pil(cartoon)
                
            elif effect == "Pencil Sketch":
                gray = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2GRAY)
                inv = 255 - gray
                blur = cv2.GaussianBlur(inv, (21, 21), 0)
                sketch = cv2.divide(gray, 255 - blur, scale=256)
                result = Image.fromarray(sketch)
                
            elif effect == "Oil Painting":
                size = st.sidebar.slider("Size", 1, 10, 7)
                dynRatio = st.sidebar.slider("Dynamic Ratio", 1, 10, 1)
                oil = cv2.xphoto.oilPainting(img_cv2, size, dynRatio)
                result = cv2_to_pil(oil)
                
            elif effect == "HDR":
                hdr = cv2.detailEnhance(img_cv2, sigma_s=12, sigma_r=0.15)
                result = cv2_to_pil(hdr)
                
            elif effect == "Vignette":
                rows, cols = img_cv2.shape[:2]
                kernel_x = cv2.getGaussianKernel(cols, cols/2)
                kernel_y = cv2.getGaussianKernel(rows, rows/2)
                kernel = kernel_y * kernel_x.T
                mask = kernel / kernel.max()
                vignette = img_cv2.copy().astype(np.float32)
                for i in range(3):
                    vignette[:,:,i] = vignette[:,:,i] * mask
                result = cv2_to_pil(vignette.astype(np.uint8))
                
            elif effect == "Pixelate":
                pixel_size = st.sidebar.slider("Pixel Size", 5, 50, 15)
                h, w = img_cv2.shape[:2]
                temp = cv2.resize(img_cv2, (w // pixel_size, h // pixel_size), 
                                 interpolation=cv2.INTER_LINEAR)
                pixelated = cv2.resize(temp, (w, h), interpolation=cv2.INTER_NEAREST)
                result = cv2_to_pil(pixelated)
                
            elif effect == "Mosaic":
                tile_size = st.sidebar.slider("Tile Size", 10, 100, 30)
                h, w = img_cv2.shape[:2]
                mosaic = img_cv2.copy()
                for i in range(0, h, tile_size):
                    for j in range(0, w, tile_size):
                        tile = mosaic[i:i+tile_size, j:j+tile_size]
                        color = tile.mean(axis=(0, 1)).astype(np.uint8)
                        mosaic[i:i+tile_size, j:j+tile_size] = color
                result = cv2_to_pil(mosaic)
                
            elif effect == "Noise":
                noise_type = st.sidebar.selectbox("Noise Type", ["Gaussian", "Salt & Pepper"])
                if noise_type == "Gaussian":
                    mean = 0
                    sigma = st.sidebar.slider("Sigma", 0, 50, 25)
                    gauss = np.random.normal(mean, sigma, img_cv2.shape).astype(np.uint8)
                    noisy = cv2.add(img_cv2, gauss)
                    result = cv2_to_pil(noisy)
                else:
                    prob = st.sidebar.slider("Probability", 0.0, 0.1, 0.05, 0.01)
                    noisy = img_cv2.copy()
                    salt = np.random.random(img_cv2.shape[:2]) < prob/2
                    pepper = np.random.random(img_cv2.shape[:2]) < prob/2
                    noisy[salt] = 255
                    noisy[pepper] = 0
                    result = cv2_to_pil(noisy)
            
            st.image(result, use_container_width=True)
            download_button(result, f"{effect.lower().replace(' ', '_')}.png")
        
        # COMPUTER GRAPHICS
        elif operation_category == "Computer Graphics":
            graphics_op = st.sidebar.selectbox(
                "Select Operation",
                ["Draw Shapes", "Text Overlay", "Gradient", "Pattern", "Blend Images"]
            )
            
            if graphics_op == "Draw Shapes":
                shape = st.sidebar.selectbox("Shape", ["Rectangle", "Circle", "Line", "Polygon"])
                result_img = image.copy()
                draw = ImageDraw.Draw(result_img)
                thickness = st.sidebar.slider("Thickness", 1, 20, 5)
                color = st.sidebar.color_picker("Color", "#FF0000")
                color_rgb = tuple(int(color[i:i+2], 16) for i in (1, 3, 5))
                
                if shape == "Rectangle":
                    x1 = st.sidebar.slider("X1", 0, result_img.width, 50)
                    y1 = st.sidebar.slider("Y1", 0, result_img.height, 50)
                    x2 = st.sidebar.slider("X2", 0, result_img.width, 200)
                    y2 = st.sidebar.slider("Y2", 0, result_img.height, 200)
                    draw.rectangle([x1, y1, x2, y2], outline=color_rgb, width=thickness)
                    
                elif shape == "Circle":
                    x = st.sidebar.slider("Center X", 0, result_img.width, result_img.width//2)
                    y = st.sidebar.slider("Center Y", 0, result_img.height, result_img.height//2)
                    radius = st.sidebar.slider("Radius", 10, 300, 100)
                    draw.ellipse([x-radius, y-radius, x+radius, y+radius], 
                                outline=color_rgb, width=thickness)
                    
                elif shape == "Line":
                    x1 = st.sidebar.slider("X1", 0, result_img.width, 50)
                    y1 = st.sidebar.slider("Y1", 0, result_img.height, 50)
                    x2 = st.sidebar.slider("X2", 0, result_img.width, 200)
                    y2 = st.sidebar.slider("Y2", 0, result_img.height, 200)
                    draw.line([x1, y1, x2, y2], fill=color_rgb, width=thickness)
                    
                elif shape == "Polygon":
                    points = [(100, 100), (200, 50), (250, 150), (150, 200)]
                    draw.polygon(points, outline=color_rgb, width=thickness)
                
                result = result_img
                
            elif graphics_op == "Text Overlay":
                text = st.sidebar.text_input("Enter Text", "Hello, World!")
                size = st.sidebar.slider("Font Size", 10, 200, 50)
                color = st.sidebar.color_picker("Text Color", "#FFFFFF")
                color_rgb = tuple(int(color[i:i+2], 16) for i in (1, 3, 5))
                x = st.sidebar.slider("X Position", 0, image.width, 50)
                y = st.sidebar.slider("Y Position", 0, image.height, 50)
                
                result_img = image.copy()
                draw = ImageDraw.Draw(result_img)
                try:
                    font = ImageFont.truetype("arial.ttf", size)
                except:
                    font = ImageFont.load_default()
                draw.text((x, y), text, fill=color_rgb, font=font)
                result = result_img
                
            elif graphics_op == "Gradient":
                gradient_type = st.sidebar.selectbox("Type", ["Linear", "Radial"])
                color1 = st.sidebar.color_picker("Color 1", "#FF0000")
                color2 = st.sidebar.color_picker("Color 2", "#0000FF")
                c1 = tuple(int(color1[i:i+2], 16) for i in (1, 3, 5))
                c2 = tuple(int(color2[i:i+2], 16) for i in (1, 3, 5))
                
                w, h = image.size
                if gradient_type == "Linear":
                    gradient = Image.new('RGB', (w, h))
                    for y in range(h):
                        r = int(c1[0] + (c2[0] - c1[0]) * y / h)
                        g = int(c1[1] + (c2[1] - c1[1]) * y / h)
                        b = int(c1[2] + (c2[2] - c1[2]) * y / h)
                        for x in range(w):
                            gradient.putpixel((x, y), (r, g, b))
                else:  # Radial
                    gradient = Image.new('RGB', (w, h))
                    center_x, center_y = w // 2, h // 2
                    max_dist = np.sqrt(center_x**2 + center_y**2)
                    for y in range(h):
                        for x in range(w):
                            dist = np.sqrt((x - center_x)**2 + (y - center_y)**2)
                            ratio = dist / max_dist
                            r = int(c1[0] + (c2[0] - c1[0]) * ratio)
                            g = int(c1[1] + (c2[1] - c1[1]) * ratio)
                            b = int(c1[2] + (c2[2] - c1[2]) * ratio)
                            gradient.putpixel((x, y), (r, g, b))
                
                alpha = st.sidebar.slider("Blend Amount", 0.0, 1.0, 0.5, 0.1)
                result = Image.blend(image, gradient, alpha)
                
            elif graphics_op == "Pattern":
                pattern_type = st.sidebar.selectbox("Pattern", ["Checkerboard", "Stripes", "Dots"])
                w, h = image.size
                pattern = Image.new('RGB', (w, h), color='white')
                draw = ImageDraw.Draw(pattern)
                
                if pattern_type == "Checkerboard":
                    square_size = st.sidebar.slider("Square Size", 10, 100, 30)
                    for i in range(0, h, square_size):
                        for j in range(0, w, square_size):
                            if (i // square_size + j // square_size) % 2:
                                draw.rectangle([j, i, j+square_size, i+square_size], fill='black')
                                
                elif pattern_type == "Stripes":
                    stripe_width = st.sidebar.slider("Stripe Width", 5, 50, 20)
                    for i in range(0, w, stripe_width * 2):
                        draw.rectangle([i, 0, i+stripe_width, h], fill='black')
                        
                elif pattern_type == "Dots":
                    dot_radius = st.sidebar.slider("Dot Radius", 2, 20, 10)
                    spacing = st.sidebar.slider("Spacing", 20, 100, 40)
                    for i in range(0, h, spacing):
                        for j in range(0, w, spacing):
                            draw.ellipse([j-dot_radius, i-dot_radius, 
                                        j+dot_radius, i+dot_radius], fill='black')
                
                alpha = st.sidebar.slider("Blend Amount", 0.0, 1.0, 0.3, 0.1)
                result = Image.blend(image, pattern, alpha)
                
            elif graphics_op == "Blend Images":
                st.sidebar.info("Upload a second image to blend")
                second_image = st.sidebar.file_uploader("Second Image", type=['jpg', 'jpeg', 'png'])
                if second_image:
                    img2 = Image.open(second_image).resize(image.size)
                    alpha = st.sidebar.slider("Blend Ratio", 0.0, 1.0, 0.5, 0.1)
                    result = Image.blend(image, img2, alpha)
                else:
                    result = image
            
            st.image(result, use_container_width=True)
            download_button(result, f"{graphics_op.lower().replace(' ', '_')}.png")
        
        # IMAGE ANALYSIS
        elif operation_category == "Image Analysis":
            analysis_type = st.sidebar.selectbox(
                "Select Analysis",
                ["Image Properties", "Color Analysis", "Contour Detection", "Face Detection"]
            )
            
            if analysis_type == "Image Properties":
                st.write("### Image Properties")
                st.write(f"**Format:** {image.format}")
                st.write(f"**Size:** {image.size}")
                st.write(f"**Width:** {image.width} px")
                st.write(f"**Height:** {image.height} px")
                st.write(f"**Mode:** {image.mode}")
                st.write(f"**Aspect Ratio:** {image.width/image.height:.2f}")
                st.image(image, use_container_width=True)
                
            elif analysis_type == "Color Analysis":
                st.write("### Dominant Colors")
                img_array = np.array(image)
                pixels = img_array.reshape(-1, 3)
                unique_colors, counts = np.unique(pixels, axis=0, return_counts=True)
                sorted_indices = np.argsort(counts)[::-1]
                top_colors = unique_colors[sorted_indices[:5]]
                
                fig, ax = plt.subplots(1, 1, figsize=(10, 2))
                for i, color in enumerate(top_colors):
                    ax.add_patch(plt.Rectangle((i, 0), 1, 1, 
                                              color=color/255))
                ax.set_xlim(0, 5)
                ax.set_ylim(0, 1)
                ax.axis('off')
                st.pyplot(fig)
                st.image(image, use_container_width=True)
                
            elif analysis_type == "Contour Detection":
                threshold = st.sidebar.slider("Threshold", 0, 255, 127)
                gray = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2GRAY)
                _, binary = cv2.threshold(gray, threshold, 255, cv2.THRESH_BINARY)
                contours, _ = cv2.findContours(binary, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
                result_img = img_cv2.copy()
                cv2.drawContours(result_img, contours, -1, (0, 255, 0), 2)
                result = cv2_to_pil(result_img)
                st.write(f"**Number of contours detected:** {len(contours)}")
                st.image(result, use_container_width=True)
                
            elif analysis_type == "Face Detection":
                try:
                    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 
                                                         'haarcascade_frontalface_default.xml')
                    gray = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2GRAY)
                    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
                    result_img = img_cv2.copy()
                    for (x, y, w, h) in faces:
                        cv2.rectangle(result_img, (x, y), (x+w, y+h), (255, 0, 0), 2)
                    result = cv2_to_pil(result_img)
                    st.write(f"**Number of faces detected:** {len(faces)}")
                    st.image(result, use_container_width=True)
                except Exception as e:
                    st.error(f"Face detection error: {e}")
                    st.image(image, use_container_width=True)

else:
    # Welcome screen with instructions
    st.markdown("""
    ## 👋 Welcome to the Image Processing Studio!
    
    ### 📚 Features:
    
    #### 🎨 Image Filters
    - Gaussian, Median, and Bilateral filtering
    - Sharpen, Emboss effects
    - Sepia, Vintage, Cool, and Warm filters
    
    #### 🔄 Geometric Transformations
    - Rotation, Scaling, Flipping
    - Perspective and Affine transformations
    - Shear transformations
    
    #### 🌈 Color Processing
    - Multiple color space conversions (HSV, LAB, YCrCb)
    - Brightness, Contrast, Saturation adjustments
    - Hue shifting and color balance
    
    #### 📐 Edge Detection
    - Canny, Sobel, Laplacian methods
    - Prewitt and Scharr operators
    
    #### 🔬 Morphological Operations
    - Erosion, Dilation, Opening, Closing
    - Morphological gradients
    - Top Hat and Black Hat operations
    
    #### 📊 Histogram Operations
    - Histogram equalization
    - CLAHE (Contrast Limited Adaptive Histogram Equalization)
    - Histogram visualization
    
    #### ✨ Advanced Effects
    - Cartoonize and Pencil Sketch
    - Oil Painting and HDR
    - Vignette, Pixelate, Mosaic effects
    
    #### 🎯 Computer Graphics
    - Draw shapes (rectangles, circles, lines, polygons)
    - Text overlay with customization
    - Gradient and pattern generation
    - Image blending
    
    #### 🔍 Image Analysis
    - Detailed image properties
    - Color analysis and dominant colors
    - Contour and face detection
    
    ### 🚀 Getting Started:
    1. Upload an image using the sidebar
    2. Select a category from the dropdown
    3. Choose specific operations and adjust parameters
    4. Download your processed image!
    
    ---
    **Developed for Computer Graphics & Digital Image Processing**
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p>💡 Computer Graphics & Digital Image Processing Project</p>
    <p>Built with Streamlit, OpenCV, and PIL</p>
</div>
""", unsafe_allow_html=True)
