<!-- # PCA

<img width="1703" height="896" alt="image" src="https://github.com/user-attachments/assets/a588b066-340b-45aa-b45b-a97711e58c2b" /> -->


## PCA – Principal Component Analysis Predictor

This project implements Principal Component Analysis (PCA) for dimensionality reduction and visualizes patterns in the data using a Flask-based web interface. It enables users to input feature data and predict cluster or class labels after dimensionality reduction.

---

## What is PCA?

Principal Component Analysis (PCA) is an unsupervised machine learning technique for reducing the dimensionality of a dataset while preserving as much variance as possible. It transforms original features into new principal components, making data easier to visualize and interpret.

---
## Use Case
This application uses PCA to reduce complex datasets to 2 or 3 dimensions and visualizes:

- Data clusters

- Variance explained

- Feature impact on principal components

In this app, PCA is used to:

- Reduce dimensionality

- Cluster or classify based on transformed components


##  Project Structure
```
PCA/
├── app.py              # Flask application
├── train_model.py      # PCA training and transformation
├── model.pkl           # Saved PCA model
├── data.csv            # Dataset for training
│
├── templates/
│   └── index.html      # Web UI
└── README.md           # Project documentation


```
---

##  Setup Instructions

1. **Clone the repository**

```
git clone https://github.com/Digvijay4252/PCA.git
cd PCA

```
Install dependencies
```
pip install -r requirements.txt
```
Run the application
```
python app.py
```
Open in browser

Visit: http://localhost:10000

---
## Screenshots
<img width="1703" height="896" alt="image" src="https://github.com/user-attachments/assets/a588b066-340b-45aa-b45b-a97711e58c2b" />

---
## Future Improvements
Interactive PCA visualizations with Plotly or Seaborn

Automatic variance threshold configuration

Integration with clustering models (e.g., K-Means after PCA)

Upload CSV and apply PCA directly

