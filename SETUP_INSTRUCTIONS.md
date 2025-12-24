# Farm Management System - Setup Instructions

## New Features Added

### 1. **Language Toggle (English/Marathi)**
   - Click on "EN" or "मर" buttons in the navigation bar to switch languages
   - Language preference is saved in session

### 2. **Admin Panel**
   - Complete admin dashboard with statistics
   - Manage farmers, products, and purchases
   - View sales reports and farming distribution
   - Approve/reject purchase requests

### 3. **Product Purchase System**
   - Replaced Gmail redirect with proper purchase page
   - Buyers can fill in their details and submit purchase requests
   - Purchase confirmation page with order details
   - Admin can track and manage all purchases

### 4. **Improved UI**
   - Modern card-based product display
   - Hover effects on product cards
   - Better navigation and layout
   - Responsive design

## Installation Steps

### 1. Update Database

Run the SQL commands in `database_updates.sql` to add new tables and columns:

```bash
mysql -u root -p farmers < database_updates.sql
```

Or manually execute the SQL commands in your MySQL client.

### 2. Create Admin User

After updating the database, you need to set at least one user as admin:

**Option A: Update existing user**
```sql
UPDATE `user` SET `is_admin` = TRUE WHERE `email` = 'your-email@example.com';
```

**Option B: Create new admin user**
1. Sign up through the application
2. Then run the SQL command above with your email

### 3. Install Dependencies (if not already installed)

```bash
pip install flask flask-sqlalchemy flask-login pymysql werkzeug
```

### 4. Run the Application

```bash
python main.py
```

The application will run on `http://localhost:5000`

## Usage Guide

### For Regular Users:
1. **Browse Products**: Visit `/agroproducts` to see all available products
2. **View Product Details**: Click "View Details" on any product
3. **Purchase Product**: Click "Buy Now" and fill in your details
4. **Track Purchase**: After purchase, you'll see a confirmation page

### For Admin Users:
1. **Access Admin Panel**: Click "Admin Panel" in navigation (only visible to admins)
2. **Dashboard**: View statistics and recent purchases
3. **Manage Farmers**: Add, edit, or delete farmer records
4. **Manage Products**: View all products and delete if needed
5. **Manage Purchases**: Approve or reject purchase requests
6. **View Reports**: See sales reports and farming distribution

### Language Toggle:
- Click "EN" for English
- Click "मर" for Marathi
- Language changes apply to all pages

## File Structure

```
├── main.py                          # Main Flask application
├── translations.py                  # Language translations
├── database_updates.sql             # Database migration script
├── templates/
│   ├── base.html                   # Updated base template with language toggle
│   ├── agroproducts.html           # Updated products listing
│   ├── product_detail.html         # New: Product detail page
│   ├── purchase.html               # New: Purchase form page
│   ├── purchase_success.html       # New: Purchase confirmation page
│   └── admin/
│       ├── dashboard.html          # New: Admin dashboard
│       ├── farmers.html            # New: Farmer management
│       ├── products.html           # New: Product management
│       ├── purchases.html          # New: Purchase management
│       └── reports.html            # New: Reports page
└── static/                         # CSS, JS, and assets
```

## Database Schema Updates

### New Table: `purchase`
- Stores all purchase requests
- Tracks buyer information
- Manages purchase status (Pending/Approved/Rejected)

### Updated Table: `user`
- Added `is_admin` column to identify admin users

## Troubleshooting

### Issue: Admin Panel not showing
**Solution**: Make sure your user has `is_admin = TRUE` in the database

### Issue: Language not changing
**Solution**: Clear browser cookies and try again

### Issue: Purchase not working
**Solution**: Ensure the `purchase` table is created in the database

### Issue: Database connection error
**Solution**: Check your MySQL credentials in `main.py`

## Security Notes

1. Change the `app.secret_key` in `main.py` to a secure random string
2. Use environment variables for database credentials in production
3. Enable HTTPS in production
4. Implement proper input validation and sanitization

## Future Enhancements

- Add product images
- Implement payment gateway
- Email notifications for purchases
- SMS notifications
- Product categories and filters
- User reviews and ratings
- Inventory management
- Export reports to PDF/Excel

## Support

For issues or questions, please check the code comments or create an issue in the repository.
