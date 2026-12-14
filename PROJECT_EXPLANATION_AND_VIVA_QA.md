# 🌾 AgriMitra — Complete Project Explanation & Viva Q&A Guide

> **AgriMitra** — *"Agri" (Agriculture) + "Mitra" (Friend in Hindi/Sanskrit)* — An AI-powered crop disease diagnosis system built for Indian farmers.

---

## 📋 Table of Contents

1. [Project Overview](#1-project-overview)
2. [System Architecture](#2-system-architecture)
3. [Machine Learning & Model Details](#3-machine-learning--model-details)
4. [Chatbot & Agronomy Intelligence](#4-chatbot--agronomy-intelligence)
5. [Final Speech](#5-final-speech)

---

## 1. Project Overview

### ❓ What is this project?

**AgriMitra** is an AI-Based Crop Disease Diagnosis System — a full-stack, production-ready mobile + web application that helps farmers identify crop diseases by simply uploading a photo of their plant. It uses a deep learning model (ResNet50) to classify the disease from the image, then provides treatment recommendations, risk scores, and connects the farmer with agricultural experts.

---

### ❓ What problem does it solve?

India has over **150 million farmers**, most of them small and marginal. When a disease attacks their crop, they face these critical challenges:

- **No immediate diagnosis** — the nearest agricultural officer may be kilometers away
- **Delayed treatment** — by the time a disease is identified, it has already spread
- **Language barrier** — most agricultural resources are in English; farmers speak regional languages
- **Costly mistakes** — wrong pesticide application wastes money and damages soil health
- **Information overload** — they don't know which chemical or organic treatment to use

AgriMitra solves all of this:
1. Farmer **takes a photo** → AI identifies the disease in seconds
2. **DSS Engine** computes a risk score based on weather, season, irrigation, and field conditions
3. The system gives **chemical + organic treatment options** with exact dosages
4. If unsure, the farmer can **ask a verified agricultural expert**
5. A **disease outbreak map** helps them see if neighboring farms are also affected

---

### ❓ Why did you choose this project?

Agriculture is the backbone of India's economy — contributing ~18% to GDP and employing 60%+ of the rural population. Yet crop diseases cause an estimated **₹90,000 crore loss annually** in India. With the penetration of smartphones in rural India (even among farmers), an AI-based mobile app is a practical, low-cost solution that can reach millions without needing an agronomist physically present.

We chose this project because:
- It has **real-world impact** on livelihoods
- It integrates **multiple technologies** (ML, mobile, cloud, databases)
- It is aligned with **India's Digital Agriculture Mission**
- It gave us hands-on experience with the **full ML pipeline** — from dataset to deployment

---

### ❓ What are the main features?

#### 🌾 For Farmers (Flutter Mobile App)
| Feature | Description |
|---------|-------------|
| **AI Disease Diagnosis** | Upload image → get disease name, confidence %, and severity |
| **DSS Advisory** | Risk-scored treatment plan (chemical + organic) based on season & weather |
| **Disease Outbreak Map** | Interactive map (OpenStreetMap) showing geo-tagged disease reports |
| **Ask an Expert** | Post questions with photos to verified agricultural experts |
| **Farm Management** | Track crops, growth stages, and farm tasks |
| **Market Prices** | Real-time commodity prices from Agmarknet (Govt. of India) |
| **Community Forum** | Share posts, comments; filter by category or expert-only |
| **Encyclopedia** | Browse 19 crops, 60+ diseases, and pest information (3-tab UI) |
| **Voice Narration** | Text-to-speech accessibility for low-literacy users |
| **History** | View all past diagnoses with results stored in the database |

#### 👨‍🔬 For Experts (Flutter App)
| Feature | Description |
|---------|-------------|
| **Answer Farmer Questions** | Respond to queries with expert knowledge |
| **Question Dashboard** | See open questions, trends, and your answer statistics |
| **Community Articles** | Share agricultural knowledge articles |

#### 🛠️ For Admins (Next.js Web Dashboard)
| Feature | Description |
|---------|-------------|
| **Analytics Dashboard** | Real-time metrics — users, diagnoses, questions, system health |
| **Expert Approval** | Review and approve expert applications |
| **User Management** | Suspend, activate users; manage roles |
| **Agronomy Rules CRUD** | Edit diagnostic rules, treatment constraints, seasonal patterns |
| **System Logs** | Monitor all API activity with level/source filtering |
| **Encyclopedia Management** | Add/edit crop, disease, and pest data |

---

## 2. System Architecture

### ❓ Explain the complete architecture

AgriMitra follows a **3-tier microservice-inspired architecture**:

```
┌──────────────────────────────────────────────────────────────────────┐
│                        CLIENT TIER                                   │
│  ┌─────────────────────┐        ┌────────────────────────────────┐  │
│  │   Flutter Mobile App │        │   Next.js Admin Dashboard       │  │
│  │  (iOS / Android /   │        │   (TypeScript + Tailwind CSS)   │  │
│  │       Web)          │        │   Deployed on Vercel            │  │
│  └────────┬────────────┘        └───────────────┬────────────────┘  │
└───────────┼───────────────────────────────────────┼──────────────────┘
            │  HTTPS REST API calls (JWT Auth)       │
┌───────────┼───────────────────────────────────────┼──────────────────┐
│                        SERVER TIER                                   │
│           ▼                                       ▼                  │
│  ┌─────────────────────────────────────────────────────────────────┐ │
│  │             FastAPI Backend (Python 3.11)                        │ │
│  │  ┌─────────────┐ ┌───────────┐ ┌───────────┐ ┌──────────────┐  │ │
│  │  │  Auth/JWT   │ │ Diagnosis │ │ Community │ │  Agronomy    │  │ │
│  │  │  Routes     │ │  Routes   │ │  Forum    │ │  Intelligence│  │ │
│  │  └─────────────┘ └───────────┘ └───────────┘ └──────────────┘  │ │
│  │  ┌─────────────┐ ┌───────────┐ ┌───────────┐ ┌──────────────┐  │ │
│  │  │  ML Service │ │  DSS      │ │  Market   │ │ Encyclopedia │  │ │
│  │  │  (TFLite/   │ │  Service  │ │  (Redis+  │ │  (Redis      │  │ │
│  │  │   Keras)    │ │  (CSV)    │ │  Agmarknet│ │   cached)    │  │ │
│  │  └─────────────┘ └───────────┘ └───────────┘ └──────────────┘  │ │
│  └─────────────────────────────────────────────────────────────────┘ │
│           │                                   │                      │
│  ┌────────▼────────┐                ┌─────────▼──────────┐          │
│  │  Redis Cache    │                │  Cloudinary CDN     │          │
│  │  (6 endpoints)  │                │  (Image Storage)    │          │
│  └─────────────────┘                └────────────────────┘          │
└──────────────────────────────────────────────────────────────────────┘
            │
┌───────────┼──────────────────────────────────────────────────────────┐
│                        DATA TIER                                     │
│           ▼                                                          │
│  ┌──────────────────────────────┐                                    │
│  │  PostgreSQL 15 Database      │                                    │
│  │  (Users, Diagnoses, Forum,   │                                    │
│  │   Questions, Market Prices,  │                                    │
│  │   Encyclopedia, System Logs) │                                    │
│  └──────────────────────────────┘                                    │
└──────────────────────────────────────────────────────────────────────┘
```

#### Tech Stack Summary

| Layer | Technology | Why |
|-------|-----------|-----|
| Mobile Frontend | Flutter + Dart + Riverpod | Cross-platform (Android/iOS/Web) from one codebase |
| Admin Dashboard | Next.js + TypeScript + Tailwind CSS | Fast SSR, type-safe, easy admin UIs |
| Backend API | FastAPI (Python) | Async, fast, auto Swagger docs, great ML integration |
| Database | PostgreSQL 15 | Relational, ACID-compliant, handles complex queries |
| Cache | Redis 7 | Sub-millisecond read cache for high-traffic endpoints |
| ML Framework | TensorFlow / Keras + TFLite | Industry standard, strong transfer learning support |
| Image Storage | Cloudinary (prod) / Local (dev) | CDN delivery, automatic image optimization |
| Market Data | Agmarknet API (data.gov.in) | Official Government of India commodity price data |
| Auth | JWT + RBAC | Stateless, secure, role-based (Farmer / Expert / Admin) |
| Deployment | Render + Vercel + Firebase Hosting | Fully managed, CI/CD on every `main` push |
| Containerization | Docker + Docker Compose | Reproducible dev and production environments |

---

### ❓ What happens when a farmer uploads an image?

This is the **complete diagnosis pipeline** — step by step:

```
Farmer opens Flutter app
        │
        ▼
1. CAMERA / GALLERY
   Farmer takes a photo of the diseased leaf or plant
        │
        ▼
2. HTTP POST /diagnosis/predict
   Image is uploaded as multipart/form-data to the FastAPI backend
   Optional: crop_type, GPS coordinates (latitude, longitude)
        │
        ▼
3. STORAGE SERVICE
   ├─ If Cloudinary is configured → upload to Cloudinary CDN
   └─ If local dev → save to backend/uploads/images/
        │
        ▼
4. ML SERVICE (ml_service.py)
   ├─ Load image from path or URL
   ├─ Resize to 224x224 pixels
   ├─ Apply ResNet50 preprocessing (RGB→BGR, subtract ImageNet means)
   ├─ Add batch dimension: shape (1, 224, 224, 3)
   ├─ Run inference through TFLite interpreter / Keras model
   ├─ Get output probabilities for all 86 classes
   ├─ Pick top-1 label → disease name + confidence score
   └─ Top-3 predictions returned as "additional_predictions"
        │
        ▼
5. SEVERITY CALCULATION
   ├─ If "healthy" → severity = "mild", severity_score = 0.0
   └─ If diseased → severity_score = clamp(confidence - 0.2, 0.3, 0.9)
                    severity = "mild" / "moderate" / "severe"
        │
        ▼
6. VALIDATION (agronomy rules)
   ├─ If confidence < 0.5 → add warning "manual verification recommended"
   └─ If healthy + non-zero severity → add warning
        │
        ▼
7. TREATMENT SERVICE (treatment_service.py)
   ├─ Look up knowledge base (treatment_kb.json)
   ├─ Return chemical options, organic options, prevention tips
   └─ Add safety warnings for severe cases
        │
        ▼
8. DATABASE STORAGE (PostgreSQL)
   ├─ Creates Diagnosis record: disease, severity, confidence, image_path
   ├─ Stores GPS coordinates for outbreak map
   └─ Returns diagnosis_id
        │
        ▼
9. DSS SERVICE (dss_service.py) — called separately by Flutter
   ├─ Parse disease label (e.g. "tomato_early_blight" → crop=tomato, disease=early_blight)
   ├─ Compute risk score from weather + farmer inputs
   └─ Return: risk_level, season, treatment_options, irrigation_advice
        │
        ▼
10. RESPONSE TO FLUTTER APP
    {
      "disease": "Tomato Early Blight",
      "confidence": 0.923,
      "severity": "moderate",
      "treatment_steps": [...],
      "chemical_options": [...],
      "organic_options": [...],
      "dss_advisory": {...},
      "additional_predictions": [...]
    }
        │
        ▼
11. FLUTTER SHOWS RESULTS
    Beautiful UI with disease name, confidence bar, severity badge,
    treatment cards, DSS risk gauge, and option to "Ask an Expert"
```

---

### ❓ Why did you choose this technology stack?

| Technology | Reason |
|-----------|--------|
| **Flutter** | Single codebase for Android, iOS, and Web. Dart is fast and compiled. Riverpod gives clean state management. |
| **FastAPI** | Python-native async framework with automatic OpenAPI docs. Best choice when your backend needs to run ML code (TensorFlow) inline. |
| **PostgreSQL** | The most powerful open-source relational DB. Handles complex joins for forum, questions, diagnosis history. Supports JSON fields for advisory data. |
| **Redis** | Our benchmark showed **1.6× to 5.7× speedup** on high-traffic endpoints like Encyclopedia and Admin Dashboard. |
| **TensorFlow/Keras** | Industry standard for deep learning. Excellent transfer learning support (ResNet50). Great TFLite converter for lightweight deployment. |
| **Cloudinary** | Automatic image CDN delivery, resizing, and optimization. Free tier sufficient for development. |
| **Docker** | Ensures the same environment on developer laptops and production servers. One `docker-compose up` starts everything. |

---

## 3. Machine Learning & Model Details

### ❓ Which ML algorithm/model did you use?

We used **Transfer Learning with ResNet50** (Residual Network with 50 layers) as the backbone.

**Architecture:**
```
Input Image (224×224×3 RGB)
        │
        ▼
ResNet50 Backbone (pre-trained on ImageNet, weights frozen initially)
  ├─ 48 Convolutional layers
  ├─ 1 MaxPooling layer
  ├─ 1 Fully Connected layer
  └─ Skip/Residual connections (prevent vanishing gradient)
        │
        ▼
Global Average Pooling
        │
        ▼
Dense Layer (1024 neurons, ReLU activation)
        │
        ▼
Dropout Layer (0.5) — prevents overfitting
        │
        ▼
Dense Output Layer (86 neurons, Softmax activation)
        │
        ▼
Probability distribution over 86 disease classes
```

**Model files:**
- `Disease_Classification_v1.keras` — Simple custom CNN (v1, lower accuracy, ~2.9 MB)
- `Disease_Classification_v2.keras` — ResNet50 transfer learning (v2, high accuracy, ~322 MB)
- `Disease_Classification_v2_compressed.tflite` — Quantized TFLite version (~46 MB, for server deployment)

---

### ❓ Why did you choose ResNet50 / that model?

We chose **ResNet50 with Transfer Learning** for these reasons:

1. **Residual Connections (Skip Connections):** ResNet solved the vanishing gradient problem that plagued deep neural networks. The skip connections let gradients flow directly through layers, allowing training of very deep networks (50+ layers).

2. **ImageNet Pre-training:** ResNet50 is already trained on 1.2 million images across 1000 categories. It has learned to recognize edges, textures, shapes, and color patterns — features that are **directly useful for detecting leaf diseases**.

3. **Transfer Learning advantage:** Instead of training from scratch (which requires millions of images and weeks of GPU time), we fine-tune only the top layers. This means we need **far less training data** and get **much higher accuracy** on our agricultural dataset.

4. **Size vs Accuracy trade-off:** ResNet50 hits ~76% top-1 accuracy on ImageNet with only ~98MB of weights — a good balance. Larger models (ResNet152, EfficientNetB7) would be overkill for our use case and slow to serve.

5. **Community support:** Extensive documentation, Keras built-in support, and well-understood behavior make it easy to work with.

---

### ❓ What dataset did you use?

Our model is trained on a **composite agricultural disease dataset** covering:

- **PlantVillage Dataset** (open-source) — standardized leaf images on controlled backgrounds
- **Custom images** collected from internet sources for Indian crops (sugarcane, groundnut, lemon, pumpkin, guava, etc.) not covered in PlantVillage
- **Augmented images** generated from the above using data augmentation

**Dataset statistics:**
- **19 crop categories** (Apple, Bean, Bell Pepper, Cherry, Corn, Cotton, Cucumber, Grape, Groundnut, Guava, Lemon, Peach, Potato, Pumpkin, Rice, Strawberry, Sugarcane, Tomato, Wheat)
- **86 output classes** — mix of healthy and diseased labels
- **~50,000+ images** across all classes (original + augmented)
- Image format: RGB JPG/PNG images, resized to **224×224 pixels** for training

---

### ❓ How did you preprocess the images?

Preprocessing is critical for accuracy. Here's our exact pipeline (from `ml_service.py`):

**Step 1 — Load image:**
```python
img = Image.open(image_path).convert("RGB")
```
Convert to RGB ensures consistent 3-channel images regardless of source format (PNG with alpha, grayscale, etc.)

**Step 2 — Resize:**
```python
img = img.resize((224, 224))
```
Resize to exactly **224×224** pixels — the input size ResNet50 expects.

**Step 3 — Convert to NumPy array:**
```python
img_array = np.array(img, dtype=np.float32)  # Shape: (224, 224, 3)
```

**Step 4 — Apply ResNet50 preprocessing** (for v2 model):
```python
img_array = img_array[..., ::-1]   # Convert RGB → BGR (OpenCV convention)
img_array[..., 0] -= 103.939       # Subtract ImageNet mean for B channel
img_array[..., 1] -= 116.779       # Subtract ImageNet mean for G channel
img_array[..., 2] -= 123.68        # Subtract ImageNet mean for R channel
```
This is the **exact same preprocessing used during training** (`tf.keras.applications.resnet50.preprocess_input`). Not applying this correctly would cause massive accuracy degradation.

**Step 5 — Add batch dimension:**
```python
img_array = np.expand_dims(img_array, axis=0)  # Shape: (1, 224, 224, 3)
```
Models expect a batch dimension even when predicting a single image.

---

### ❓ What is image classification?

**Image classification** is the task of assigning a label (class) to an entire image from a fixed set of categories.

```
Input: An image of a tomato leaf
Output: "Tomato Late Blight" (with 92.3% confidence)
```

In our project:
- **Input:** A 224×224×3 RGB image (224 height × 224 width × 3 color channels)
- **Process:** The CNN extracts hierarchical features — edges → shapes → textures → patterns → semantic features
- **Output:** A probability score for each of the 86 disease classes (values sum to 1.0 due to Softmax)
- **Decision:** The class with the **highest probability** is selected as the prediction

Unlike **object detection** (which also localizes the disease in the image) or **image segmentation** (which masks exact pixels), classification just answers: *"What is this image of?"*

---

### ❓ What are the input and output of your model?

**Input:**
- Shape: `(1, 224, 224, 3)` — batch of 1 image, 224×224 pixels, 3 channels (B, G, R after preprocessing)
- Data type: `float32`
- Value range: Approximately `-128 to +150` (after mean subtraction, not normalized to [0,1])

**Output:**
- Shape: `(1, 86)` — probability score for each of 86 classes
- Data type: `float32`
- Each value is in `[0, 1]` (Softmax output) and all 86 values sum to `1.0`
- Example output: `[0.001, 0.003, 0.923, 0.002, ...]` where index 2 has highest probability

**Post-processing:**
```python
top_indices = np.argsort(preds)[::-1][:3]   # Top-3 predictions
primary_idx = top_indices[0]                  # Best prediction
disease_id = labels[primary_idx]              # e.g. "tomato_early_blight"
confidence = float(preds[primary_idx])        # e.g. 0.923
```

---

### ❓ How many classes/diseases can it identify?

The model can identify **86 distinct classes** across 19 crop types:

| Category | Count | Examples |
|----------|-------|---------|
| Healthy plants | 19 | `healthy_tomato`, `healthy_wheat`, `healthy_rice` |
| Fungal diseases | 28 | `tomato_early_blight`, `wheat_brown_rust`, `potato_late_blight` |
| Bacterial diseases | 12 | `tomato_bacterial_spot`, `lemon_bacterial_blight` |
| Viral diseases | 7 | `tomato_yellow_leaf_curl_virus`, `sugarcane_mosaic` |
| Pest/insect damage | 10 | `cotton_aphids`, `wheat_aphid`, `guava_fruit_fly` |
| Other (nutrition, mildew, etc.) | 10 | `groundnut_nutrition_deficiency`, `cherry_powdery_mildew` |

**Total: 86 classes** (see `ml_models/labels.txt` for the full list)

---

### ❓ What is accuracy, precision, recall, and F1-score?

These are the four fundamental metrics for evaluating a classification model:

#### Accuracy
> *Out of all predictions, how many did we get right?*

```
Accuracy = (True Positives + True Negatives) / Total Predictions
```
Example: If the model correctly classifies 920 out of 1000 images → **Accuracy = 92%**

**Limitation:** Accuracy is misleading when classes are imbalanced. If 90% of images are healthy, a model that always predicts "healthy" gets 90% accuracy but is useless.

#### Precision
> *Of all the times I predicted "Tomato Blight", how many were actually Tomato Blight?*

```
Precision = True Positives / (True Positives + False Positives)
```
High precision → **fewer false alarms** (you don't want to incorrectly alarm farmers about diseases they don't have)

#### Recall (Sensitivity)
> *Of all actual cases of "Tomato Blight", how many did I correctly catch?*

```
Recall = True Positives / (True Positives + False Negatives)
```
High recall → **fewer missed diseases** (missing a disease is dangerous — it will spread and devastate the crop)

#### F1-Score
> *The harmonic mean of Precision and Recall — the balanced metric*

```
F1-Score = 2 × (Precision × Recall) / (Precision + Recall)
```
Use F1-Score when both false positives and false negatives are costly. In agriculture, we want **high recall** (catch all diseases) without sacrificing too much precision (don't cry wolf too often).

---

### ❓ What is overfitting?

**Overfitting** occurs when a model learns the training data **too well** — it memorizes specific examples rather than learning generalizable patterns.

**Symptoms:**
- Very high accuracy on training data (e.g., 99%)
- Much lower accuracy on validation/test data (e.g., 65%)
- Model fails on real-world images it has never seen

**Analogy:** A student who memorizes every practice question but fails the actual exam because they can't think beyond memorized answers.

**Causes in our context:**
- Too few training images per class
- Too many training epochs
- Model too complex for the dataset size

---

### ❓ How did you prevent overfitting?

We used multiple complementary strategies:

| Strategy | How it helps |
|----------|-------------|
| **Transfer Learning** | Pre-trained weights from ImageNet reduce the chance of overfitting to a small dataset |
| **Dropout (rate=0.5)** | Randomly disables 50% of neurons during each training step, forcing the network to learn redundant representations |
| **Data Augmentation** | Creates artificial variation in training images (see below) |
| **Early Stopping** | Monitor validation loss; stop training when it stops improving |
| **L2 Regularization** | Adds penalty for large weights, keeps the model simple |
| **Train/Val/Test Split** | Held-out test set measures true generalization performance |

---

### ❓ What is data augmentation?

**Data augmentation** is the technique of artificially creating new training examples from existing images by applying random transformations.

For our disease classification model, we applied:

```python
# Applied during training — NOT during inference
Random Horizontal Flip   → mirrors the image left-right
Random Vertical Flip     → mirrors the image top-bottom
Random Rotation (±30°)   → rotates the image slightly
Random Zoom (±20%)       → crops/zooms in
Random Brightness        → changes light intensity
Random Contrast          → changes contrast
Random Shear             → slight geometric distortion
Color Jitter             → adjusts hue/saturation
```

**Why this works:** A leaf with early blight looks the same whether photographed from the left or right, in bright or dim sunlight. Augmentation teaches the model to be **invariant** to these irrelevant transformations while staying sensitive to the actual disease patterns.

**Result:** Effectively multiplies dataset size by 5-10× without collecting new images.

---

### ❓ What is train/validation/test split?

We divide our dataset into three parts:

```
Full Dataset (100%)
        │
        ├── Training Set (70%) ──────── Used to train model weights
        │                                Model SEES and LEARNS from this
        │
        ├── Validation Set (15%) ──────  Used during training to tune
        │                                hyperparameters and detect overfitting
        │                                Model does NOT train on this
        │
        └── Test Set (15%) ────────────  Final evaluation ONLY
                                         Used ONCE after all training is done
                                         Model has NEVER seen these images
```

**Why three separate sets?**
- If you tune hyperparameters on the test set, you've leaked information — the model is indirectly "trained" on test data
- The test set must remain **completely untouched** until final evaluation to give an honest performance estimate

---

### ❓ Why did you use Keras/TensorFlow?

| Reason | Detail |
|--------|--------|
| **Python-native** | Our entire backend is Python (FastAPI). Keeping ML in Python avoids language boundary overhead |
| **Transfer learning support** | `tf.keras.applications.ResNet50` gives pre-trained ImageNet weights in 3 lines of code |
| **Production-ready** | TFLite converter, model serving, quantization — all built-in |
| **Mixed precision** | Supports float16 training for faster GPU training |
| **Community** | Largest ML community, best documentation, most StackOverflow answers |
| **TFLite integration** | The same framework that trains the model can export it to TFLite for lightweight server deployment |

---

### ❓ Why did you convert the model to TFLite?

`.keras` vs `.tflite` comparison:

| Feature | `.keras` Model | `.tflite` Model |
|---------|---------------|-----------------|
| Size | ~322 MB (v2) | ~46 MB compressed |
| Loading time | ~10 seconds | ~2 seconds |
| Dependencies | Full TensorFlow | TFLite runtime only |
| Inference speed | Baseline | 1.5–3× faster |
| Deployment | Large servers only | Any device (phone, Raspberry Pi, server) |
| Quantization | No | Yes (INT8, reduces size further) |
| Use case | Training & dev | Production serving |

**We converted to TFLite because:**
1. Our server on Render (free tier) has limited RAM — the full Keras model may crash it
2. TFLite is **3× faster at inference** due to optimized kernel implementations
3. Quantization (DEFAULT optimization) reduces model size with minimal accuracy loss
4. Allows future deployment directly on the **farmer's phone** (on-device inference) without internet

From `ml_models/convert_model.py`:
```python
converter = tf.lite.TFLiteConverter.from_keras_model(model)
converter.optimizations = [tf.lite.Optimize.DEFAULT]  # Applies quantization
tflite_model = converter.convert()
```

---

### ❓ What is the difference between `.keras` and `.tflite`?

| Aspect | `.keras` | `.tflite` |
|--------|---------|----------|
| **Format** | HDF5/SavedModel (Keras native) | FlatBuffer binary format |
| **Ops support** | All TensorFlow ops | Subset of TF ops (TFLite builtins) |
| **Weights precision** | float32 | float32 or INT8 (quantized) |
| **Execution engine** | TensorFlow runtime | TFLite interpreter (lightweight) |
| **Platform** | Server/GPU | Server, mobile, edge, microcontrollers |
| **Trainable** | Yes (can continue training) | No (inference only) |
| **File size (our model)** | 322 MB | 46 MB (compressed) / 23 MB (noflex) |

The **noflex** variant removes TensorFlow Flex ops (which require the full TF runtime) and uses only native TFLite built-in ops — making it deployable on Render's free tier.

---

### ❓ What happens if the uploaded image is poor quality?

Our system handles poor-quality images through multiple layers:

1. **File validation at upload:** Only JPEG, PNG, WebP images accepted (checked by MIME type). Maximum file size: 10 MB.

2. **PIL robust loading:** `Image.open().convert("RGB")` handles corrupted metadata, EXIF rotation, unusual formats.

3. **Forced resize:** Any resolution image (even blurry or tiny) is resized to 224×224. However, blurry or low-res images will produce lower confidence scores.

4. **Confidence threshold check** (in `ml_service.py`):
   ```python
   if prediction.confidence < 0.5:
       return False, "Low confidence prediction - manual verification recommended"
   ```
   The Flutter app shows this warning prominently to the farmer.

5. **Top-3 predictions returned:** Even if the top prediction is uncertain, alternative predictions are shown so the farmer can cross-reference.

6. **Ask an Expert fallback:** If confidence is low, the farmer is prompted to post the question to a verified agricultural expert.

---

### ❓ How do you handle incorrect predictions?

| Mechanism | Description |
|-----------|-------------|
| **Confidence display** | The app always shows the confidence % so the farmer knows how certain the model is |
| **Top-3 alternatives** | The next 2 most likely diseases are also shown |
| **Diagnosis rating** | Farmers can rate the AI prediction (thumbs up/down) — this feedback is stored |
| **Ask an Expert** | After any diagnosis, farmer can forward the image to a verified expert |
| **Agronomy validation** | The agronomy service cross-checks the prediction against environmental rules (temperature, humidity, season) and adjusts confidence |
| **DSS fallback** | If disease label not found in DSS CSV tables, it falls back to generic fungal treatment recommendations |

---

### ❓ How do you calculate confidence?

**Confidence** in our system is the **Softmax probability** of the top predicted class:

```python
# After running the model (preds is the output array of 86 values)
top_indices = np.argsort(preds)[::-1][:3]    # Sort descending
primary_idx = top_indices[0]                   # Highest index
confidence = float(preds[primary_idx])         # e.g. 0.923 = 92.3%
```

**Softmax formula:**
```
confidence[i] = e^(logit[i]) / sum(e^(logit[j]))   for all 86 classes
```

This means confidence values **automatically sum to 1.0** across all 86 classes. A confidence of 0.923 means the model assigns 92.3% probability to this class and the remaining 7.7% is distributed among the other 85 classes.

**Severity score** is derived from confidence:
```python
severity_score = clamp(confidence - 0.2, min=0.3, max=0.9)
# severity = "mild"     if score < 0.3
# severity = "moderate" if 0.3 <= score < 0.6
# severity = "severe"   if score >= 0.6
```

---

## 4. Chatbot & Agronomy Intelligence

### ❓ How does your chatbot work?

AgriMitra's "chatbot" is actually a **multi-layer intelligent advisory system**, not a simple conversational chatbot. It has two components:

**Layer 1 — DSS (Decision Support System):** Rule-based advisory engine that generates structured treatment recommendations based on the disease label detected by the ML model.

**Layer 2 — Expert Q&A System:** Farmers can ask free-text questions to verified agricultural experts who respond through the app.

The system also has an **Agronomy Intelligence layer** (`/agronomy` endpoints) that validates diagnoses against environmental rules stored in the database.

---

### ❓ Is it rule-based or an LLM?

It is **primarily rule-based** (not an LLM):

| Component | Type | Description |
|-----------|------|-------------|
| DSS Engine | Rule-based (CSV tables) | Lookup-based advisory using crop × disease × weather rules |
| Agronomy Validator | Rule-based (DB rules) | Validates diagnosis against temperature/humidity/season rules |
| Expert Q&A | Human-in-the-loop | Real agricultural experts answer farmer questions |
| Treatment KB | JSON knowledge base | Static lookup of chemical/organic treatments |

**Why not an LLM?**
- LLMs can **hallucinate** — in agriculture, a wrong chemical recommendation could destroy a farmer's entire crop
- LLMs require expensive API calls (OpenAI, Gemini) — not affordable at scale for rural farmers
- Rule-based systems are **deterministic, auditable, and explainable**
- Farmers need **precise dosages and product names** — not conversational flair

---

### ❓ What happens when a user asks a question?

```
Farmer types a question: "My tomato leaves have yellow spots, what should I do?"
        │
        ▼
1. Flutter app posts to: POST /questions/
   { "title": "Yellow spots on tomato", "content": "...", "category": "disease" }
        │
        ▼
2. FastAPI saves question to PostgreSQL
   Status: "OPEN" (waiting for expert)
        │
        ▼
3. Expert Dashboard (Next.js) shows new question
   Expert sees: title, content, attached image, category
        │
        ▼
4. Expert types and submits answer
   POST /questions/{id}/answers
        │
        ▼
5. Farmer gets notification — can see answer in "My Questions"
        │
        ▼
6. Farmer can rate the answer (quality feedback stored in DB)
```

---

### ❓ How does it understand the user's question?

The Expert Q&A system uses **keyword categorization and human expertise**, not NLP:

- Questions are tagged with **categories**: disease, pest, fertilizer, weather, market, general
- Experts **filter questions by category** in their dashboard
- The agronomy routes use **simple string matching** to look up diseases by name:
  ```python
  DiseaseInfo.name.ilike(f"%{disease_id.replace('_', ' ')}%")
  ```

The **DSS system** understands the disease context not from text but from the **ML model's structured output** (a disease label like `"tomato_early_blight"`), which it parses:
```python
# "tomato_early_blight" → crop="tomato", disease="early_blight"
crop_name, disease_name = DSSService.parse_label(disease_label)
```

---

### ❓ Where does the chatbot get its answers from?

**DSS Advisory answers come from:**
1. `dss_data/crop_table.csv` — 19 crops with crop IDs
2. `dss_data/disease_table.csv` — 60+ diseases mapped to disease types (Fungal, Bacterial, Viral)
3. `dss_data/advisory_table.csv` — treatment recommendations per disease type:
   - Chemical name and dosage
   - Organic alternative and dosage
   - Irrigation advice
   - Crop rotation advice
   - Humidity threshold, temperature range, season multiplier

**Treatment knowledge base answers come from:**
- `ml_models/treatment_kb.json` — detailed treatments for tomato, potato, rice diseases

**Expert answers come from:**
- Verified agricultural experts registered in the system (approved by admin)

---

### ❓ How do you prevent hallucinations?

Since our system is **NOT an LLM**, hallucinations in the traditional sense don't apply. But we prevent incorrect information through:

| Mechanism | How it prevents errors |
|-----------|----------------------|
| **CSV/JSON lookup tables** | Treatments come from verified agricultural data, not generated text |
| **Strict label matching** | DSS only returns results for known crop-disease pairs; falls back to "consult an expert" |
| **Confidence thresholding** | Predictions below 50% confidence trigger a manual verification warning |
| **Expert verification layer** | If ML is uncertain, real humans (verified agricultural experts) answer |
| **Admin-controlled rules** | Agronomy rules, treatment constraints are only editable by admins — not auto-generated |
| **Fallback messaging** | Unknown diseases get: "Showing general fungal treatment — consult an expert for precise advice" |

---

### ❓ How do you handle questions outside agriculture?

**DSS Layer:** The DSS only accepts disease labels from our ML model's `labels.txt` (86 known classes). Any label not matching the 19 known crops is handled by a generic fallback:
```python
# If disease not found in CSV tables
return self._generic_diseased_response(crop_name, weather, farmer_answers)
# → Returns: "Could not precisely match disease. Showing general fungal recommendations."
```

**Expert Q&A:** Questions can have any category. Experts exercise professional judgment and can mark a question as outside their expertise. The admin can also moderate inappropriate posts.

**Agronomy Validator:** Returns "Disease not found in database, skipping validation" for unknown diseases — it never fabricates a validation result.

---

### ❓ How is the chatbot different from your ML disease model?

| Aspect | ML Disease Model | DSS / Advisory System |
|--------|-----------------|----------------------|
| **Input** | Raw image (pixels) | Disease label (text string) |
| **Technology** | Deep Learning (ResNet50 / CNN) | Rule-based lookup (CSV tables) |
| **Output** | Disease classification + confidence | Risk score + treatment plan |
| **Nature** | Statistical pattern matching | Deterministic rule evaluation |
| **Uncertainty** | Expresses confidence % | Binary match/no-match |
| **Can it be wrong?** | Yes — probabilistic | Only if rules/data are wrong |
| **Updates needed for new disease** | Retrain entire model | Add row to CSV |

They work **together in a pipeline:**
```
Image → [ML Model] → Disease Label → [DSS Engine] → Treatment Advisory
```

---

### ❓ What is NLP?

**Natural Language Processing (NLP)** is a branch of AI that deals with the interaction between computers and human language. It enables machines to read, understand, and generate text.

Examples of NLP tasks:
- **Sentiment Analysis:** "This product is amazing!" → Positive
- **Named Entity Recognition:** "Plant potatoes in Punjab" → [Location: Punjab], [Crop: potatoes]
- **Text Classification:** Categorize farmer questions into disease/pest/fertilizer/market
- **Machine Translation:** Translate English advice to Hindi/Marathi
- **Question Answering:** Extract answers from a knowledge base given a question

**In AgriMitra:** We use basic string matching (not full NLP models) for disease label parsing and question categorization. A future enhancement could add an NLP-powered chatbot that understands questions in Hindi or other regional languages.

---

### ❓ What is an LLM?

A **Large Language Model (LLM)** is a type of deep learning model trained on massive amounts of text data (books, websites, code) to understand and generate human language.

**Examples:** GPT-4 (OpenAI), Gemini (Google), Claude (Anthropic), LLaMA (Meta)

**How they work:**
- Transformer architecture with billions of parameters
- Trained on hundreds of GB of text using self-supervised learning (predict next token)
- Can answer questions, write code, summarize, translate, reason

**Why we didn't use an LLM for AgriMitra:**
- **Cost:** GPT-4 API calls cost money per query — not scalable for millions of poor farmers
- **Hallucination risk:** LLMs can confidently give wrong pesticide dosages
- **Latency:** API round-trips add 2-5 seconds of delay
- **Offline use:** Farmers in remote areas may have intermittent connectivity — our rule-based system works offline
- **Privacy:** Sending farm data to third-party APIs raises data sovereignty concerns

A rule-based DSS is **more appropriate and safer** for critical agricultural advice.

---

### ❓ What is prompt engineering?

**Prompt engineering** is the practice of crafting precise, structured input text (prompts) to guide an LLM to produce the desired output.

Example — Bad prompt:
```
"Tell me about tomato diseases"
```

Example — Good prompt (engineered):
```
"You are an agricultural expert specializing in Indian farming.
A farmer has uploaded an image showing: tomato leaf with dark concentric rings.
Season: Kharif. Location: Maharashtra. Humidity: 78%. Temperature: 28°C.
Based ONLY on verified agricultural knowledge, list:
1. Most likely disease (one answer only)
2. Recommended chemical treatment with dosage
3. Organic alternative
4. Prevention measures
Do NOT suggest consulting a doctor. Do NOT invent product names."
```

Prompt engineering controls:
- **Persona** (who the model is)
- **Context** (what information it has)
- **Constraints** (what NOT to say)
- **Output format** (structured list, JSON, etc.)

**In AgriMitra:** If we were to add an LLM chatbot, prompt engineering would be critical to prevent hallucinations, force structured outputs, and restrict the model to agricultural topics only.

---

### ❓ Did you use an API or train your own chatbot?

We **trained our own disease classification model** (no external AI API for diagnosis):
- Used TensorFlow/Keras locally on GPU
- Used Transfer Learning from ImageNet-pretrained ResNet50
- Trained on our agricultural dataset
- Converted to TFLite for efficient deployment

For the **advisory/chatbot layer** — we built our own rule-based DSS:
- No external API calls
- CSV-based lookup tables
- Deterministic, explainable outputs
- Zero per-query cost

The **Expert Q&A** system uses our own FastAPI backend with PostgreSQL — no external AI.

**External APIs used (non-AI):**
- **Cloudinary** — image storage and CDN
- **Agmarknet** (data.gov.in) — government market price data
- **OpenStreetMap** — disease outbreak map tiles

---

### ❓ How do you maintain conversation context?

AgriMitra's interaction model is **session-based, not conversational** — each diagnosis is a complete, self-contained interaction:

**For diagnosis context:**
- Each diagnosis is stored in the **Diagnosis table** in PostgreSQL with a unique `id`
- The farmer's diagnosis history is paginated and retrievable
- DSS advisory is stored in the `dss_advisory` JSONB column of the diagnosis record

**For Expert Q&A context:**
- Questions and all their answers are stored together in the database
- Experts can see the original question + all previous answers before replying
- Status transitions: `OPEN → ANSWERED → CLOSED`

**For future conversational AI:**
- Context would be maintained by passing the conversation history as part of each LLM prompt
- The `diagnosis_id` could be used to link follow-up questions to original diagnoses

```python
# Example context passing (future enhancement)
messages = [
    {"role": "system", "content": "You are an agronomy expert..."},
    {"role": "user", "content": "My tomato has spots"},
    {"role": "assistant", "content": "This looks like Early Blight..."},
    {"role": "user", "content": "What chemical should I use?"}  # maintains context
]
```

---

## 5. Final Speech

---

> ### 🎤 Project Viva Closing Speech
>
> *"Good [morning/afternoon], respected panel.*
>
> *Our project, AgriMitra, was built with a single purpose in mind — to put the power of artificial intelligence in the hands of a farmer who may never have seen a laboratory or met an agronomist.*
>
> *India loses billions of rupees every year to crop diseases that, if caught early, could be treated with a simple spray costing a few hundred rupees. The gap is not in resources — it's in information reaching the right person at the right time.*
>
> *AgriMitra bridges that gap. A farmer takes a photo of a sick leaf on their smartphone. Within seconds, our ResNet50-based deep learning model — trained on 86 classes of crop diseases across 19 crop types — identifies the disease, reports the confidence level, and assesses the severity. The Decision Support System then looks up the season, the weather, the irrigation pattern, and computes a risk score. It tells the farmer: here is your chemical treatment, here is your organic alternative, here is the exact dosage — all in one screen.*
>
> *If the AI is uncertain, the farmer can take a photo and send it directly to a verified agricultural expert registered on the platform. No middleman. No waiting days for an appointment.*
>
> *On the technology side, we built this system using FastAPI for an async Python backend, Flutter for a single cross-platform mobile app that runs on Android, iOS, and the web, PostgreSQL for a robust relational database, Redis for high-speed caching, and Docker for containerized deployment. The ML model was converted from Keras to TFLite format to reduce its size from 322 MB to 46 MB while maintaining accuracy — making it deployable on constrained cloud servers and future on-device inference.*
>
> *We deliberately chose a rule-based DSS over an LLM chatbot — not because we lacked the knowledge to implement one — but because in agriculture, a wrong pesticide recommendation is not a minor inconvenience. It can destroy an entire season's income. Deterministic, auditable, expert-verified rules are safer and more accountable than a statistical language model.*
>
> *The system is fully deployed in production: the backend on Render, the admin dashboard on Vercel, and the Flutter web app on Firebase Hosting — all with CI/CD pipelines that deploy automatically on every code push.*
>
> *We are proud of what we have built — not just as an engineering achievement, but as a tool that has genuine potential to improve the livelihood of millions of Indian farmers. That is the real measure of good technology.*
>
> *Thank you."*

---

## Quick Reference Card

| Topic | Key Answer |
|-------|-----------|
| Project name | AgriMitra — AI Crop Disease Diagnosis System |
| Problem solved | Fast, affordable disease diagnosis for farmers in rural India |
| ML model | ResNet50 (Transfer Learning) — TensorFlow/Keras |
| Classes | 86 (19 crops, 60+ diseases/conditions) |
| Input to model | 224×224×3 float32 image (ResNet50 preprocessed) |
| Output of model | Probability vector of shape (1, 86), Softmax |
| Dataset | PlantVillage + custom Indian crop images (~50,000+ images) |
| Preprocessing | Resize → RGB→BGR → subtract ImageNet channel means |
| Overfitting prevention | Transfer learning, Dropout 0.5, Data augmentation, Early stopping |
| Chatbot type | Rule-based DSS (NOT LLM) |
| Backend | FastAPI (Python) + PostgreSQL + Redis |
| Mobile app | Flutter (Dart) + Riverpod |
| Admin dashboard | Next.js + TypeScript + Tailwind CSS |
| Deployment | Render (backend), Vercel (admin), Firebase (Flutter web) |
| Why not LLM | Hallucination risk, cost, offline requirement, determinism needed |
| Confidence | Softmax probability of top predicted class |
| Model file size | 322 MB (Keras) → 46 MB (TFLite compressed) → 23 MB (noflex) |
| Total tests | 59 backend (Pytest) + 54 Flutter + Admin (Vitest) |

---

*Document generated from live codebase analysis of AgriMitra. Key source files: `backend/app/services/ml_service.py`, `backend/app/services/dss_service.py`, `backend/app/routes/farmer.py`, `ml_models/labels.txt`, `ml_models/convert_model.py`.*
