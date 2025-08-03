import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import joblib

# Load dataset
data = pd.read_csv("pca_sample_data.csv")

# Drop identifier column
X = data.drop(columns=["CustomerID"])

# Standardize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Apply PCA (2 components for visualization)
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# Save PCA-transformed data
pca_df = pd.DataFrame(X_pca, columns=['PC1', 'PC2'])
pca_df['CustomerID'] = data['CustomerID']
pca_df.to_csv('pca_transformed.csv', index=False)

# Save models
joblib.dump(scaler, 'scaler.pkl')
joblib.dump(pca, 'pca.pkl')

print("PCA transformation completed and saved as pca_transformed.csv.")
