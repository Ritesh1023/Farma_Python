# Feature Flow Diagrams

## 1. Language Toggle Flow

```
┌─────────────────────────────────────────┐
│         User on Any Page                │
│                                         │
│  [EN] [मर]  ← Language Toggle Buttons   │
└─────────────────────────────────────────┘
                    │
        ┌───────────┴───────────┐
        │                       │
        ▼                       ▼
   Click [EN]              Click [मर]
        │                       │
        ▼                       ▼
  Set lang='en'           Set lang='mr'
  in session              in session
        │                       │
        └───────────┬───────────┘
                    │
                    ▼
         Page Reloads with
         Selected Language
```

---

## 2. Product Purchase Flow (NEW)

### Old Flow (Gmail):
```
Products Page → Click "Buy Now" → Opens Gmail → Manual Email
```

### New Flow:
```
┌──────────────────┐
│  Products Page   │
│  /agroproducts   │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Click Product    │
│ "View Details"   │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Product Detail   │
│ /product/{id}    │
│                  │
│ - Full Info      │
│ - Price          │
│ - Farmer Details │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Click "Buy Now"  │
└────────┬─────────┘
         │
         ▼
    Is Logged In?
         │
    ┌────┴────┐
    │         │
   No        Yes
    │         │
    ▼         ▼
 Login    Purchase Form
  Page    /purchase/{id}
    │         │
    └────┬────┘
         │
         ▼
┌──────────────────┐
│  Purchase Form   │
│                  │
│ - Buyer Name     │
│ - Email          │
│ - Phone          │
│ - Address        │
│ - Quantity       │
│ - Total Price    │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Submit Purchase  │
│                  │
│ Saved to DB      │
│ Status: Pending  │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Success Page     │
│ /purchase_success│
│                  │
│ - Order Details  │
│ - Confirmation   │
└──────────────────┘
```

---

## 3. Admin Panel Flow

```
┌──────────────────┐
│   User Login     │
└────────┬─────────┘
         │
         ▼
   Is Admin User?
   (is_admin=TRUE)
         │
    ┌────┴────┐
    │         │
   No        Yes
    │         │
    ▼         ▼
 Regular   "Admin Panel"
  User     Link Visible
           in Navigation
                │
                ▼
        ┌───────────────┐
        │ Admin Panel   │
        │   /admin      │
        └───────┬───────┘
                │
    ┌───────────┼───────────┬───────────┐
    │           │           │           │
    ▼           ▼           ▼           ▼
┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐
│Dashboard│ │Farmers │ │Products│ │Purchase│
│         │ │        │ │        │ │        │
│Stats &  │ │Add     │ │View    │ │Approve │
│Recent   │ │Edit    │ │Delete  │ │Reject  │
│Purchases│ │Delete  │ │        │ │        │
└────────┘ └────────┘ └────────┘ └────────┘
                │
                ▼
         ┌────────────┐
         │  Reports   │
         │            │
         │ - Sales    │
         │ - Farming  │
         │   Types    │
         └────────────┘
```

---

## 4. Purchase Management Flow (Admin)

```
┌──────────────────────┐
│   Buyer Submits      │
│   Purchase Request   │
│   Status: Pending    │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Saved to Database   │
│  purchase table      │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Admin Views in      │
│  Purchases Page      │
│  /admin/purchases    │
└──────────┬───────────┘
           │
    ┌──────┴──────┐
    │             │
    ▼             ▼
┌────────┐   ┌────────┐
│Approve │   │Reject  │
│   ✓    │   │   ✗    │
└───┬────┘   └───┬────┘
    │            │
    ▼            ▼
Status:      Status:
Approved     Rejected
    │            │
    └──────┬─────┘
           │
           ▼
┌──────────────────────┐
│  Buyer Can See       │
│  Updated Status      │
│  (Future Feature)    │
└──────────────────────┘
```

---

## 5. Complete User Journey

### Regular User Journey:
```
1. Visit Website
   ↓
2. Browse Products (No login needed)
   ↓
3. View Product Details
   ↓
4. Click "Buy Now"
   ↓
5. Login/Signup (if not logged in)
   ↓
6. Fill Purchase Form
   ↓
7. Submit Purchase
   ↓
8. See Confirmation
   ↓
9. Wait for Admin Approval
```

### Farmer Journey:
```
1. Login
   ↓
2. Add Product
   ↓
3. Product Listed
   ↓
4. Buyers See Product
   ↓
5. Receive Purchase Requests
   ↓
6. Admin Approves
   ↓
7. Contact Buyer
```

### Admin Journey:
```
1. Login as Admin
   ↓
2. Access Admin Panel
   ↓
3. View Dashboard Stats
   ↓
4. Check New Purchases
   ↓
5. Review Purchase Details
   ↓
6. Approve/Reject
   ↓
7. View Reports
   ↓
8. Manage Farmers/Products
```

---

## 6. Database Relationships

```
┌─────────────┐
│    User     │
│             │
│ - id        │
│ - username  │
│ - email     │
│ - password  │
│ - is_admin  │◄────┐
└─────────────┘     │
                    │ Created By
                    │
┌─────────────┐     │
│  Register   │     │
│  (Farmers)  │     │
│             │     │
│ - rid       │     │
│ - farmername│     │
│ - adharnumber│    │
│ - age       │     │
│ - gender    │     │
│ - phone     │     │
│ - address   │     │
│ - farming   │     │
└─────────────┘     │
                    │
┌─────────────┐     │
│Addagroproducts    │
│             │     │
│ - pid       │     │
│ - productname│    │
│ - productdesc│    │
│ - price     │     │
│ - username  │─────┘
│ - email     │
└──────┬──────┘
       │
       │ Referenced In
       │
       ▼
┌─────────────┐
│  Purchase   │ ◄── NEW TABLE
│             │
│ - purchase_id│
│ - product_id│
│ - product_name│
│ - buyer_name│
│ - buyer_email│
│ - buyer_phone│
│ - buyer_address│
│ - quantity  │
│ - total_price│
│ - seller_email│
│ - status    │
│ - purchase_date│
└─────────────┘
```

---

## 7. Language Translation Flow

```
┌──────────────────┐
│  User Action     │
│  (Any Page)      │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  Template Loads  │
│                  │
│  lang = session  │
│  .get('language')│
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  get_text()      │
│  Function Called │
│                  │
│  get_text('home',│
│           lang)  │
└────────┬─────────┘
         │
    ┌────┴────┐
    │         │
  lang='en' lang='mr'
    │         │
    ▼         ▼
  'Home'   'मुख्यपृष्ठ'
    │         │
    └────┬────┘
         │
         ▼
┌──────────────────┐
│  Display Text    │
│  in Selected     │
│  Language        │
└──────────────────┘
```

---

## 8. Admin Access Control

```
┌──────────────────┐
│  User Attempts   │
│  to Access       │
│  /admin/*        │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  @login_required │
│  Decorator       │
└────────┬─────────┘
         │
    Is Logged In?
         │
    ┌────┴────┐
    │         │
   No        Yes
    │         │
    ▼         ▼
 Redirect  Continue
 to Login     │
              ▼
      ┌──────────────┐
      │@admin_required│
      │  Decorator    │
      └───────┬───────┘
              │
         Is Admin?
         (is_admin=TRUE)
              │
         ┌────┴────┐
         │         │
        No        Yes
         │         │
         ▼         ▼
    Show Error  Allow
    Message     Access
         │         │
         ▼         ▼
    Redirect   Show Admin
    to Home      Page
```

---

## Summary of Changes

### ✅ What Changed:
1. **Language System**: Added bilingual support
2. **Purchase Flow**: Replaced Gmail with proper form
3. **Admin Panel**: Complete management system
4. **UI/UX**: Modern card design and effects
5. **Database**: New purchase table and admin flag

### ✅ What Stayed Same:
1. User authentication system
2. Farmer registration
3. Product listing by farmers
4. Basic navigation structure
5. Database connection method

---

**All flows are now complete and integrated!** 🎉
