# Underwater Image Enhancement and Quality Assessment Platform

A full-stack web application for underwater image enhancement, objective image quality assessment, and comparative analysis of multiple enhancement algorithms.

## 🌊 Project Overview

Underwater images often suffer from poor visibility, color distortion, low contrast, and reduced image quality due to light absorption and scattering.

This project provides a web-based platform to enhance underwater images using six different image enhancement algorithms and evaluate their performance using objective image quality metrics.

Users can upload underwater images, generate enhanced outputs, compare algorithm results, and visualize quality assessment scores through graphical representations.

## 🚀 Live Demo

- **Frontend:** [View Live Website](https://906sabari.github.io/Underwater-Image-Enhancement-Quality-Assessment-Platform/)
- **Backend:** Hosted on Render
- **Source Code:** [GitHub Repository](https://github.com/906sabari/Underwater-Image-Enhancement-Quality-Assessment-Platform)

## ✨ Key Features

- Upload and process underwater images.
- Six integrated underwater image enhancement algorithms.
- Individual visualization of enhanced images.
- Original and enhanced image comparison.
- Objective image quality assessment.
- UIQM, UCIQE, and IE metric evaluation.
- Comparative performance analysis across seven underwater images.
- Graphical visualization of all three quality metrics.
- Full-stack frontend and backend integration.

## 🧪 Image Quality Assessment Metrics

The platform evaluates image quality using three metrics:

| Metric | Description |
|---|---|
| UIQM | Underwater Image Quality Measure |
| UCIQE | Underwater Colour Image Quality Evaluation |
| IE | Image Entropy (confirm implementation) |

These metrics help assess different aspects of underwater image quality and compare enhancement results.

## ⚙️ Technology Stack

**Frontend**
- React.js
- CSS
- JavaScript

**Backend**
- Python
- Flask
- OpenCV
- NumPy

**Version Control**
- Git
- GitHub

**Deployment**
- GitHub Pages – Frontend hosting
- Render – Backend hosting

## 🏗️ System Architecture

```text
              User
               |
               v
       React.js Frontend
               |
          Image Upload
               |
               v
         Flask Backend
               |
               v
    Image Enhancement Engine
               |
      Six Enhancement Algorithms
               |
               v
      Quality Assessment Engine
               |
       UIQM | UCIQE | IE
               |
               v
       Comparative Analysis
               |
               v
       Graphical Visualization
               |
               v
       Results to Frontend
```

## 📊 Performance Comparison

The platform supports comparative analysis across seven underwater images.

- Evaluates enhancement outputs using three quality metrics.
- Compares the performance of different enhancement algorithms.
- Displays metric-wise graphical visualizations.
- Helps identify differences in image enhancement performance.

## 💻 Local Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/906sabari/Underwater-Image-Enhancement-Quality-Assessment-Platform.git

cd Underwater-Image-Enhancement-Quality-Assessment-Platform
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the Flask application:

```bash
python app.py
```

### 3. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the React development server:

```bash
npm start
```

*Note: Adjust the frontend startup command according to your project's package.json scripts.*

## 📸 Application Screenshots

Add your application screenshots here:

## 📸 Application Screenshots

### 1. Home Page
![Home Page](https://github.com/906sabari/Underwater-Image-Enhancement-Quality-Assessment-Platform/blob/main/Application%20Screenshots/1.png?raw=true)

### 2. Image Upload
![Image Upload](https://github.com/906sabari/Underwater-Image-Enhancement-Quality-Assessment-Platform/blob/main/Application%20Screenshots/2.png?raw=true)

### 3. Algorithm Comparison
![Algorithm Comparison](https://github.com/906sabari/Underwater-Image-Enhancement-Quality-Assessment-Platform/blob/main/Application%20Screenshots/3.png?raw=true)

### 4. Quality Assessment
![Quality Assessment](https://github.com/906sabari/Underwater-Image-Enhancement-Quality-Assessment-Platform/blob/main/Application%20Screenshots/4.png?raw=true)

### 5. Performance Graphs
![Performance Graphs](https://github.com/906sabari/Underwater-Image-Enhancement-Quality-Assessment-Platform/blob/main/Application%20Screenshots/5.png?raw=true)

## ☁️ Deployment

The application is deployed using separate hosting platforms:

- **Frontend:** GitHub Pages
- **Backend:** Render

The React frontend communicates with the Flask backend through API requests to perform image processing and quality assessment.

## 🎯 Project Objectives

- Improve underwater image visibility and quality.
- Compare multiple image enhancement techniques.
- Evaluate enhancement performance using objective metrics.
- Provide an accessible web-based image processing platform.

## 🔮 Future Enhancements

- Integration of deep learning-based enhancement models.
- Support for batch image processing.
- Additional image quality assessment metrics.
- Advanced performance analytics and reporting.

## 👨‍💻 Author

**Sabareesan S.**

[GitHub Profile](https://github.com/906sabari)

---

*Developed as a full-stack computer vision and image processing project.*
