import kagglehub

# Download latest version
path = kagglehub.dataset_download("azmeenasiraj/cat-faces-data-set")

print("Path to dataset files:", path)