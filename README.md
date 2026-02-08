# 🍷 Wine Quality Prediction – MLOps Pipeline

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![MLflow](https://img.shields.io/badge/MLflow-Tracking-orange.svg)](https://mlflow.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Web%20Framework-green.svg)](https://fastapi.tiangolo.com/)


An end-to-end MLOps-based Machine Learning project for predicting wine quality using Python, MLflow, and a web interface. This project demonstrates a **production-grade ML pipeline** with experiment tracking, automated training, and real-time prediction capabilities.

---

## 🎯 Project Overview

This project implements a complete machine learning workflow for wine quality prediction, showcasing industry best practices in:
- **Modular pipeline architecture**
- **Experiment tracking and versioning**
- **Config-driven development**
- **Web-based model training and inference**

### 📊 Business Problem
Predict wine quality ratings (0-10 scale) based on physicochemical properties to help winemakers optimize production processes and quality control.

### 🎯 Solution
An automated ML pipeline that:
- Processes wine chemical composition data
- Trains regression models to predict quality scores
- Tracks experiments for reproducibility
- Provides a web interface for predictions

---

## 🔁 ML Pipeline Stages

The project follows a **modular, config-driven pipeline** with 5 distinct stages:

```mermaid
graph LR
    A[Data Ingestion] --> B[Data Validation]
    B --> C[Data Transformation]
    C --> D[Model Training]
    D --> E[Model Evaluation]
    E --> F[MLflow Tracking]
```

| Stage | Description | Output |
|-------|-------------|--------|
| **1. Data Ingestion** | Load raw wine quality dataset | Raw CSV files |
| **2. Data Validation** | Schema checks, missing value detection | Validation report |
| **3. Data Transformation** | Feature engineering, scaling, encoding | Processed features |
| **4. Model Training** | Train ML model (Random Forest/XGBoost) | Trained model artifact |
| **5. Model Evaluation** | Calculate metrics (RMSE, R², MAE) | Performance metrics |

---

## 🧩 Workflow Architecture

The project follows an **industry-standard development workflow**:

```
1. Update config.yaml       → Define paths, parameters
2. Update params.yaml        → Set model hyperparameters
3. Update schema.yaml        → Define data schema
4. Update Entity             → Define data classes
5. Update Configuration      → Implement config manager
6. Update Components         → Build pipeline components
7. Update Pipeline           → Orchestrate stages
8. Update main.py            → Execute pipeline
```

This config-driven approach ensures:
- ✅ Easy experimentation with different parameters
- ✅ Clear separation of concerns
- ✅ Reproducible results
- ✅ Version control of configurations

---

## 🛠️ Tech Stack

### Core Technologies
| Category | Tools |
|----------|-------|
| **Language** | Python 3.8+ |
| **ML Framework** | Scikit-learn, XGBoost |
| **Experiment Tracking** | MLflow, DagsHub |
| **Web Framework** | FastAPI / Flask |
| **Data Processing** | Pandas, NumPy |
| **Configuration** | YAML, Pydantic |
| **Visualization** | Matplotlib, Seaborn |

### Key Libraries
```bash
# ML & Data
scikit-learn>=1.0.0
xgboost>=1.5.0
pandas>=1.3.0
numpy>=1.21.0

# MLOps
mlflow>=2.0.0
dagshub>=0.2.0

# Web
fastapi>=0.95.0
uvicorn>=0.20.0

# Utils
pyyaml>=6.0
python-box>=6.0.0
```

---

## 📂 Project Structure

```
wine-quality-mlops/
│
├── app.py                          # Web application entry point
├── main.py                         # ML pipeline execution script
├── requirements.txt                # Python dependencies
├── setup.py                        # Package installation script
│
├── config/
│   ├── config.yaml                 # Paths and general configuration
│   ├── params.yaml                 # Model hyperparameters
│   └── schema.yaml                 # Data schema definitions
│
├── src/
│   ├── mlProject/
│   │   ├── __init__.py
│   │   ├── components/             # Pipeline components
│   │   │   ├── data_ingestion.py
│   │   │   ├── data_validation.py
│   │   │   ├── data_transformation.py
│   │   │   ├── model_trainer.py
│   │   │   └── model_evaluation.py
│   │   ├── pipeline/               # Pipeline orchestration
│   │   │   ├── stage_01_data_ingestion.py
│   │   │   ├── stage_02_data_validation.py
│   │   │   ├── stage_03_data_transformation.py
│   │   │   ├── stage_04_model_trainer.py
│   │   │   └── stage_05_model_evaluation.py
│   │   ├── config/                 # Configuration management
│   │   │   └── configuration.py
│   │   ├── entity/                 # Data classes
│   │   │   └── config_entity.py
│   │   ├── constants/              # Constants
│   │   │   └── __init__.py
│   │   └── utils/                  # Utility functions
│   │       └── common.py
│
├── templates/                      # Web UI templates
│   ├── index.html                  # Home page (prediction)
│   └── train.html                  # Training page
│
├── artifacts/                      # Generated artifacts
│   ├── data_ingestion/
│   ├── data_validation/
│   ├── data_transformation/
│   └── model_trainer/
│
├── mlruns/                         # MLflow experiments
│   └── 0/
│       └── [experiment_runs]/
│
├── logs/                           # Application logs
│   └── running_logs.log
│
└── research/                       # Jupyter notebooks
    └── trials.ipynb
```

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- Git
- Virtual environment tool (venv/conda)

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/isthatyous/Wine-Quality-Prediction.git

```

### 2️⃣ Create Virtual Environment

**Using conda:**
```bash
conda create -p venv python==3.12
conda info -e
conda activate folder_path     # 
```



### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```


---

## ▶️ Usage

### 🌐 Option 1: Run Web Application

Start the web server:

```bash
python app.py
```

**Access the application:**
```
http://localhost:8000
```

**Features:**
- 🏠 **Home Page**: Enter wine features and get quality predictions
- 🏋️ **Training Page**: Trigger model training via UI
- 📊 **Live Logs**: Real-time training progress streaming

---

### 🎯 Option 2: Run Pipeline Directly

Execute the complete ML pipeline:

```bash
python main.py
```

**Pipeline execution logs:**
```
>>> Starting Stage: Data Ingestion
>>> Data Ingestion completed successfully!
>>> Starting Stage: Data Validation
>>> Data Validation completed successfully!
>>> Starting Stage: Data Transformation
>>> Data Transformation completed successfully!
>>> Starting Stage: Model Training
>>> Model Training completed successfully!
>>> Starting Stage: Model Evaluation
>>> Model Evaluation completed successfully!
```

---

## 🏋️ Training the Model

### Via Web Interface:

1. Navigate to `http://localhost:8000/train`
2. Click **"Start Training"** button
3. Monitor real-time logs in the browser
4. Training artifacts saved to `artifacts/` directory

### Training Process:

```
Phase 1: Data Ingestion
  ├── Download dataset
  ├── Extract files
  └── Save to artifacts/data_ingestion/

Phase 2: Data Validation
  ├── Check schema compliance
  ├── Validate data types
  ├── Check for missing values
  └── Generate validation_status.txt

Phase 3: Data Transformation
  ├── Handle missing values
  ├── Feature engineering
  ├── Train-test split
  └── Save processed data

Phase 4: Model Training
  ├── Load hyperparameters
  ├── Train model
  ├── Save model artifact
  └── Log to MLflow

Phase 5: Model Evaluation
  ├── Load test data
  ├── Generate predictions
  ├── Calculate metrics (RMSE, MAE, R²)
  └── Log metrics to MLflow
```

---

## 📊 Experiment Tracking with MLflow

### Start MLflow UI:

```bash
mlflow ui
```

**Access MLflow Dashboard:**
```
https://dagshub.com/shivamsingh22188/Wine-Quality-Prediction.mlflow/#/experiments/1/runs/1addb24caa3141cdb85dd5be02cbc704
```

### What You Can Track:

| Component | Description |
|-----------|-------------|
| **Experiments** | Different training runs and configurations |
| **Parameters** | Hyperparameters (n_estimators, max_depth, etc.) |
| **Metrics** | RMSE, R², MAE, Accuracy |
| **Artifacts** | Trained models, plots, feature importance |
| **Tags** | Custom metadata for organization |


## 📌 Future Improvements

### Short-term Enhancements:
- [ ] Add more ML algorithms (Gradient Boosting, Neural Networks)
- [ ] Implement hyperparameter tuning (GridSearch/Optuna)
- [ ] Add data drift detection
- [ ] Create comprehensive unit tests
- [ ] Add API documentation (Swagger/OpenAPI)

### Long-term Roadmap:
- [ ] **CI/CD Pipeline** - GitHub Actions for automated testing and deployment
- [ ] **Cloud Deployment** - AWS SageMaker / GCP AI Platform / Azure ML
- [ ] **Model Registry** - Centralized model versioning and management
- [ ] **A/B Testing** - Compare model performance in production
- [ ] **Monitoring Dashboard** - Real-time model performance tracking
- [ ] **Feature Store** - Centralized feature management
- [ ] **Multi-model Serving** - Deploy multiple models simultaneously
- [ ] **Auto-retraining** - Scheduled model retraining pipeline

---


## 👤 Author

**Shivam Kumar**  
Data Analyst | MLOps Engineer | GenAI Developer

- 📧 Email: shivamsingh22188@gmail.com
- 💼 LinkedIn: [linkedin.com/in/shivam](https://www.linkedin.com/in/shivam-kumar-0aa988274/?skipRedirect=true)
- 🌐 Portfolio: [swe.shivamcodes.me](https://devops-portfo-git-main-isthatyous-projects.vercel.app/)
- 💻 GitHub: [@isthatyou-github](https://github.com/isthatyous)

---

## 🙏 Acknowledgments

- Dataset: [UCI Wine Quality Dataset](https://archive.ics.uci.edu/ml/datasets/wine+quality)
- MLflow: [MLflow Documentation](https://mlflow.org/docs/latest/index.html)
- Scikit-learn: [Scikit-learn Documentation](https://scikit-learn.org/)

---

## 📞 Support

If you found this project helpful, please give it a ⭐️!

For questions or issues, please [open an issue](https://github.com/yourusername/wine-quality-mlops/issues).

---

<div align="center">

**Made with ❤️ by Shivam Kumar**

</div>