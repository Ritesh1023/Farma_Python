# Admin Panel User Guide

## Accessing the Admin Panel

1. Login with an admin account (user with `is_admin = TRUE`)
2. Click on "Admin Panel" in the navigation bar
3. You'll be redirected to the admin dashboard

## Admin Dashboard

The dashboard provides an overview of:
- **Total Farmers**: Number of registered farmers
- **Total Products**: Number of products listed
- **Total Purchases**: Number of purchase requests
- **Total Users**: Number of registered users
- **Recent Purchases**: Last 5 purchase requests

## Managing Farmers

**Path**: Admin Panel → Farmers

### View All Farmers
- See complete list of registered farmers
- View details: Name, Aadhar, Age, Gender, Phone, Address, Farming Type

### Add New Farmer
1. Click "Add New Farmer" button
2. Fill in the farmer registration form
3. Submit to add the farmer

### Edit Farmer Details
1. Click the edit (pencil) icon next to a farmer
2. Update the required information
3. Save changes

### Delete Farmer
1. Click the delete (trash) icon next to a farmer
2. Confirm deletion
3. Farmer record will be removed

## Managing Products

**Path**: Admin Panel → Products

### View All Products
- See all products listed by farmers
- View: Product name, description, price, farmer details

### Add New Product
1. Click "Add New Product" button
2. Fill in product details (name, description, price)
3. Submit to add the product

### View Product Details
- Click the eye icon to view full product details

### Delete Product
1. Click the delete (trash) icon
2. Confirm deletion
3. Product will be removed from the system

## Managing Purchases

**Path**: Admin Panel → Purchases

### View All Purchase Requests
- See all purchase requests from buyers
- View: Product, buyer details, quantity, total price, status

### Purchase Status Types
- **Pending**: New purchase request (yellow badge)
- **Approved**: Purchase approved by admin (green badge)
- **Rejected**: Purchase rejected by admin (red badge)

### Approve Purchase
1. Find the purchase request
2. Click the green checkmark icon
3. Status changes to "Approved"

### Reject Purchase
1. Find the purchase request
2. Click the red X icon
3. Status changes to "Rejected"

## Viewing Reports

**Path**: Admin Panel → Reports

### Sales Report by Product
- Shows each product's performance
- Displays: Product name, quantity sold, total revenue
- Helps identify best-selling products

### Farming Type Distribution
- Shows distribution of farmers by farming type
- Displays: Farming type, number of farmers
- Helps understand farming patterns

## Language Support

The admin panel supports both English and Marathi:
- Click "EN" for English interface
- Click "मर" for Marathi interface
- Language preference applies to all admin pages

## Tips for Admins

1. **Regular Monitoring**: Check the dashboard daily for new purchases
2. **Quick Response**: Approve/reject purchases promptly
3. **Data Quality**: Verify farmer and product information regularly
4. **Reports**: Review reports weekly to track business performance
5. **User Management**: Keep farmer records up-to-date

## Common Tasks

### Task: Process New Purchase Request
1. Go to Admin Panel → Purchases
2. Find the pending purchase
3. Review buyer and product details
4. Click approve (✓) or reject (✗)
5. Buyer will see updated status

### Task: Add New Product for a Farmer
1. Go to Admin Panel → Products
2. Click "Add New Product"
3. Enter farmer's details (username, email)
4. Fill in product information
5. Submit

### Task: Generate Monthly Report
1. Go to Admin Panel → Reports
2. View sales report for product performance
3. Check farming distribution
4. Take screenshots or export data for records

### Task: Update Farmer Information
1. Go to Admin Panel → Farmers
2. Find the farmer to update
3. Click edit icon
4. Update information
5. Save changes

## Security Best Practices

1. **Logout**: Always logout when done
2. **Password**: Use strong admin password
3. **Access**: Don't share admin credentials
4. **Verification**: Verify buyer details before approving purchases
5. **Backup**: Regularly backup the database

## Troubleshooting

### Can't see Admin Panel option?
- Ensure your user has `is_admin = TRUE` in database
- Logout and login again

### Purchase status not updating?
- Check database connection
- Ensure you have admin privileges

### Reports showing zero data?
- Ensure there are purchases in the system
- Check if products are linked correctly

## Support

For technical issues or questions:
1. Check the SETUP_INSTRUCTIONS.md file
2. Review the main.py code comments
3. Contact system administrator

---

**Remember**: As an admin, you have full control over the system. Use your privileges responsibly!
