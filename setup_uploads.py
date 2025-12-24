"""
Script to create upload folders for the Farm Management System
Run this once to set up the necessary directories
"""
import os

# Create upload folder
upload_folder = 'static/uploads/products'
os.makedirs(upload_folder, exist_ok=True)

print(f"✓ Created upload folder: {upload_folder}")
print("✓ Setup complete!")
print("\nYou can now upload product images through the 'Add Product' form.")
