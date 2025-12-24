# 📸 Product Image Upload Feature

## ✨ New Feature Added!

You can now upload images for your products! Images will be displayed on the products page and product detail page.

---

## 🚀 Setup Instructions

### Step 1: Create Upload Folder

Run the setup script:
```bash
python setup_uploads.py
```

This creates the `static/uploads/products` folder where images will be stored.

### Step 2: Update Database

Add the image column to your database:

```bash
mysql -u root -p farmers < add_image_column.sql
```

Or run this SQL command manually:
```sql
ALTER TABLE `addagroproducts` ADD COLUMN `image` VARCHAR(200) DEFAULT 'default.jpg' AFTER `price`;
```

---

## 📝 How to Use

### Adding a Product with Image:

1. **Login** to your account
2. Go to **"Add Product"** page
3. Fill in product details:
   - Product Name
   - Description
   - Price
4. **Upload Image**:
   - Click on the upload area
   - Select an image file (JPG, PNG, GIF, WEBP)
   - Preview will show before uploading
5. Click **"Add Product"**

### Supported Image Formats:
- ✅ JPG/JPEG
- ✅ PNG
- ✅ GIF
- ✅ WEBP

### Image Requirements:
- **Max Size**: 16MB
- **Recommended**: 800x800 pixels or larger
- **Aspect Ratio**: Square images work best

---

## 🎨 Where Images Appear

### 1. Products Page (`/agroproducts`)
- Image displayed at top of each product card
- Price badge overlaid on image
- Hover effects on cards

### 2. Product Detail Page (`/product/{id}`)
- Large image on left side
- Price badge on top-right
- Full product details on right

### 3. Default Behavior
- If no image uploaded: Shows green gradient with leaf icon
- Looks professional even without images

---

## 🔧 Technical Details

### File Storage:
- **Location**: `static/uploads/products/`
- **Naming**: `YYYYMMDD_HHMMSS_originalname.ext`
- **Example**: `20250101_143022_tomatoes.jpg`

### Database:
- **Column**: `image` (VARCHAR 200)
- **Default**: `'default.jpg'`
- **Stores**: Filename only (not full path)

### Security:
- File extension validation
- Secure filename generation
- Max file size limit (16MB)
- Only image files allowed

---

## 🐛 Troubleshooting

### "Upload folder not found"
```bash
python setup_uploads.py
```

### "Column 'image' doesn't exist"
```bash
mysql -u root -p farmers < add_image_column.sql
```

### "Image not displaying"
- Check file was uploaded to `static/uploads/products/`
- Verify filename in database matches actual file
- Check file permissions

### "File too large"
- Max size is 16MB
- Compress image before uploading
- Use online tools like TinyPNG

---

## 📊 Features

✅ **Image Upload**: Drag & drop or click to upload
✅ **Preview**: See image before submitting
✅ **Validation**: Only image files accepted
✅ **Responsive**: Images scale on all devices
✅ **Fallback**: Default icon if no image
✅ **Secure**: Filename sanitization
✅ **Unique Names**: Timestamp prevents conflicts

---

## 🎯 Best Practices

1. **Use High-Quality Images**
   - Clear, well-lit photos
   - Show product clearly
   - Avoid blurry images

2. **Optimize Before Upload**
   - Compress large images
   - Recommended: 800x800 to 1200x1200 pixels
   - Keep file size under 2MB for faster loading

3. **Consistent Style**
   - Use similar backgrounds
   - Same lighting conditions
   - Professional appearance

4. **Product Focus**
   - Product should be main subject
   - Minimal distractions
   - Clear view of item

---

## 🔄 Updating Existing Products

To add images to existing products:

1. Go to **Farmer Details** page
2. Click **Edit** on a product
3. Upload new image
4. Save changes

(Note: Edit functionality needs to be updated to support images)

---

## 📈 Future Enhancements

Possible improvements:
- Multiple images per product
- Image cropping tool
- Automatic thumbnail generation
- Image gallery view
- Zoom on hover
- Watermark support

---

## ✅ Summary

Product image upload is now fully functional! Users can:
- Upload images when adding products
- See images on products page
- View large images on detail page
- System handles missing images gracefully

**Enjoy the new feature! 🎉**
