# Testing Checklist

Use this checklist to verify all new features are working correctly.

## ✅ Setup Verification

- [ ] Database updated with `database_updates.sql`
- [ ] `purchase` table exists in database
- [ ] `user` table has `is_admin` column
- [ ] Admin user created (using `create_admin.py` or SQL)
- [ ] Application starts without errors (`python main.py`)

## ✅ Language Toggle

- [ ] EN button visible in navigation
- [ ] मर button visible in navigation
- [ ] Clicking EN shows English text
- [ ] Clicking मर shows Marathi text
- [ ] Language persists across page navigation
- [ ] All pages support language toggle

## ✅ Product Viewing (Public)

- [ ] Can access `/agroproducts` without login
- [ ] Products display in card format
- [ ] Cards have hover effect (lift animation)
- [ ] "View Details" button visible
- [ ] "Buy Now" button visible
- [ ] Product cards show: name, price, description, farmer info

## ✅ Product Details Page

- [ ] Clicking "View Details" opens product detail page
- [ ] Product information displayed correctly
- [ ] Price shown prominently
- [ ] Farmer details visible
- [ ] "Buy Now" button works
- [ ] "Back" button returns to products list

## ✅ Purchase Flow (Requires Login)

- [ ] Clicking "Buy Now" redirects to login if not logged in
- [ ] After login, redirects to purchase page
- [ ] Purchase form displays correctly
- [ ] Product info shown at top of form
- [ ] All fields present: name, email, phone, address, quantity
- [ ] Quantity field defaults to 1
- [ ] Total price calculates automatically when quantity changes
- [ ] Form validation works (required fields)
- [ ] Submit button works
- [ ] Redirects to success page after submission

## ✅ Purchase Success Page

- [ ] Shows success message with checkmark icon
- [ ] Displays purchase details (product, quantity, price)
- [ ] Shows buyer information
- [ ] Status shows as "Pending"
- [ ] "Continue Shopping" button works

## ✅ Admin Panel Access

- [ ] "Admin Panel" link visible only for admin users
- [ ] Non-admin users cannot access `/admin` routes
- [ ] Admin users can access all admin pages
- [ ] Sidebar navigation visible on all admin pages

## ✅ Admin Dashboard

- [ ] Statistics cards display correct numbers
- [ ] Total Farmers count is accurate
- [ ] Total Products count is accurate
- [ ] Total Purchases count is accurate
- [ ] Total Users count is accurate
- [ ] Recent purchases table shows last 5 purchases
- [ ] All navigation links work

## ✅ Admin - Farmers Management

- [ ] All farmers listed in table
- [ ] "Add New Farmer" button redirects to farmer form
- [ ] Edit button opens edit page
- [ ] Delete button removes farmer (with confirmation)
- [ ] All farmer details visible in table

## ✅ Admin - Products Management

- [ ] All products listed in table
- [ ] "Add New Product" button redirects to product form
- [ ] View button opens product detail page
- [ ] Delete button removes product (with confirmation)
- [ ] Product descriptions truncated if too long

## ✅ Admin - Purchases Management

- [ ] All purchases listed in table
- [ ] Purchase details visible (buyer info, product, quantity, price)
- [ ] Status badges show correct colors:
  - [ ] Pending = Yellow
  - [ ] Approved = Green
  - [ ] Rejected = Red
- [ ] Approve button (✓) changes status to Approved
- [ ] Reject button (✗) changes status to Rejected
- [ ] Date formatted correctly

## ✅ Admin - Reports

- [ ] Sales Report table displays
- [ ] Shows product name, quantity sold, revenue
- [ ] Farming Distribution table displays
- [ ] Shows farming type and farmer count
- [ ] Data is accurate

## ✅ UI/UX Testing

- [ ] All pages responsive on mobile
- [ ] Navigation bar works on all pages
- [ ] Flash messages display correctly
- [ ] Buttons have proper styling
- [ ] Cards have shadow effects
- [ ] Hover effects work smoothly
- [ ] Icons display correctly (Font Awesome)
- [ ] Colors are consistent across pages

## ✅ Security Testing

- [ ] Cannot access admin pages without admin privileges
- [ ] Cannot purchase without login
- [ ] Logout works correctly
- [ ] Session management works
- [ ] Password hashing works (check database)

## ✅ Database Testing

- [ ] Purchases saved to database correctly
- [ ] All purchase fields populated
- [ ] Status updates persist in database
- [ ] Foreign key relationships work
- [ ] No SQL errors in console

## ✅ Error Handling

- [ ] Invalid product ID shows error message
- [ ] Invalid purchase ID shows error message
- [ ] Missing form fields show validation errors
- [ ] Database errors handled gracefully
- [ ] 404 pages handled (if implemented)

## 🐛 Common Issues to Check

### Issue: Admin Panel not showing
**Check**: 
- [ ] User has `is_admin = TRUE` in database
- [ ] Logged in with correct user
- [ ] Cleared browser cache

### Issue: Language not changing
**Check**:
- [ ] Cookies enabled in browser
- [ ] Session working correctly
- [ ] No JavaScript errors in console

### Issue: Purchase not saving
**Check**:
- [ ] `purchase` table exists
- [ ] All required fields filled
- [ ] Database connection working
- [ ] No errors in Flask console

### Issue: Products not displaying
**Check**:
- [ ] Products exist in database
- [ ] Query returning results
- [ ] Template rendering correctly

## 📝 Test Data Suggestions

### Create Test Farmer:
- Name: Test Farmer
- Aadhar: 123456789012
- Age: 35
- Gender: Male
- Phone: 9876543210
- Address: Test Village
- Farming: Organic Farming

### Create Test Product:
- Product Name: Organic Tomatoes
- Description: Fresh organic tomatoes from local farm
- Price: 50
- Farmer: Test Farmer
- Email: farmer@test.com

### Create Test Purchase:
- Buyer Name: Test Buyer
- Email: buyer@test.com
- Phone: 9876543210
- Address: Test City
- Quantity: 5

## ✅ Final Verification

- [ ] All features working as expected
- [ ] No console errors
- [ ] No database errors
- [ ] UI looks professional
- [ ] Language toggle works everywhere
- [ ] Admin panel fully functional
- [ ] Purchase flow complete
- [ ] Ready for production (after security review)

---

**Testing Complete!** 🎉

If all items are checked, your Farm Management System is ready to use!
