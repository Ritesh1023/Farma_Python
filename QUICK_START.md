# 🚀 Quick Start Guide

Get your enhanced Farm Management System running in 5 minutes!

## Step 1: Update Database (2 minutes)

Open your MySQL client and run:

```bash
mysql -u root -p farmers < database_updates.sql
```

Or copy-paste these SQL commands:

```sql
-- Add admin column
ALTER TABLE `user` ADD COLUMN `is_admin` BOOLEAN DEFAULT FALSE AFTER `password`;

-- Create purchase table
CREATE TABLE IF NOT EXISTS `purchase` (
  `purchase_id` int(11) NOT NULL AUTO_INCREMENT,
  `product_id` int(11) NOT NULL,
  `product_name` varchar(100) NOT NULL,
  `buyer_name` varchar(50) NOT NULL,
  `buyer_email` varchar(50) NOT NULL,
  `buyer_phone` varchar(50) NOT NULL,
  `buyer_address` varchar(200) NOT NULL,
  `quantity` int(11) NOT NULL,
  `total_price` int(11) NOT NULL,
  `seller_email` varchar(50) NOT NULL,
  `status` varchar(50) DEFAULT 'Pending',
  `purchase_date` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`purchase_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

## Step 2: Create Admin User (1 minute)

Run the admin creation script:

```bash
python create_admin.py
```

Follow the prompts:
- Enter username: `admin`
- Enter email: `admin@farm.com`
- Enter password: `admin123` (change this!)

**OR** manually update an existing user:

```sql
UPDATE `user` SET `is_admin` = TRUE WHERE `email` = 'your-email@example.com';
```

## Step 3: Start Application (30 seconds)

```bash
python main.py
```

You should see:
```
* Running on http://127.0.0.1:5000
* Debug mode: on
```

## Step 4: Test Features (1 minute)

### Test Language Toggle:
1. Open `http://localhost:5000`
2. Click **EN** and **मर** buttons in navigation
3. Watch text change languages ✅

### Test Product Purchase:
1. Go to "Agro Products"
2. Click "View Details" on any product
3. Click "Buy Now"
4. Fill the form and submit
5. See confirmation page ✅

### Test Admin Panel:
1. Login with admin credentials
2. Click "Admin Panel" in navigation
3. Explore Dashboard, Farmers, Products, Purchases, Reports ✅

## Step 5: Add Test Data (Optional)

### Add a Farming Type:
1. Login
2. Go to "Add Farming"
3. Add: "Organic Farming"

### Add a Test Farmer:
1. Go to "Farmer Register"
2. Fill in details:
   - Name: Test Farmer
   - Aadhar: 123456789012
   - Age: 35
   - Gender: Male
   - Phone: 9876543210
   - Address: Test Village
   - Farming: Organic Farming

### Add a Test Product:
1. Go to "Agro Products"
2. Click "Add Product" (if logged in)
3. Fill in:
   - Product Name: Organic Tomatoes
   - Description: Fresh organic tomatoes
   - Price: 50

### Make a Test Purchase:
1. Go to "Agro Products"
2. Click "Buy Now" on the product
3. Fill buyer details
4. Submit

### Approve Purchase (Admin):
1. Go to Admin Panel → Purchases
2. Click green checkmark (✓) to approve

## 🎉 You're Done!

Your Farm Management System now has:
- ✅ Language toggle (English/Marathi)
- ✅ Complete purchase system
- ✅ Admin panel with full management
- ✅ Modern UI with hover effects
- ✅ Reports and analytics

## 📚 Next Steps

- Read **ADMIN_GUIDE.md** for admin features
- Check **TESTING_CHECKLIST.md** to verify everything
- Review **FEATURE_FLOW.md** to understand the flows
- See **CHANGES_SUMMARY.md** for all changes

## 🐛 Troubleshooting

### "Admin Panel not showing"
```sql
-- Check if user is admin
SELECT * FROM user WHERE email = 'your-email@example.com';
-- If is_admin is 0, update it:
UPDATE user SET is_admin = 1 WHERE email = 'your-email@example.com';
```

### "Purchase table doesn't exist"
```bash
# Run database updates again
mysql -u root -p farmers < database_updates.sql
```

### "Language not changing"
- Clear browser cookies
- Try in incognito/private mode
- Check if session is working

### "Can't login"
- Check database connection in main.py
- Verify user exists in database
- Check password is hashed correctly

## 📞 Need Help?

Check these files:
1. **SETUP_INSTRUCTIONS.md** - Detailed setup
2. **ADMIN_GUIDE.md** - Admin manual
3. **TESTING_CHECKLIST.md** - Testing guide
4. **CHANGES_SUMMARY.md** - What changed

## 🔐 Security Reminder

Before going to production:
1. Change `app.secret_key` in main.py
2. Use strong admin password
3. Enable HTTPS
4. Use environment variables for DB credentials
5. Add input validation
6. Implement rate limiting

---

**Happy Farming! 🌾**
