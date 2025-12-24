from flask import Flask,render_template,request,session,redirect,url_for,flash,jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash,check_password_hash
from flask_login import login_user,logout_user,login_manager,LoginManager
from flask_login import login_required,current_user
from datetime import datetime
from functools import wraps
from translations import get_text
from werkzeug.utils import secure_filename
import os


# MY db connection
local_server= True
app = Flask(__name__)
app.secret_key='12345'

# Configure upload folder
UPLOAD_FOLDER = 'static/uploads/products'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Make get_text available in all templates
@app.context_processor
def inject_translations():
    lang = session.get('language', 'en')
    return dict(get_text=get_text, lang=lang)


# this is for getting unique user access
login_manager=LoginManager(app)
login_manager.login_view='login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Admin required decorator
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash("Access denied. Admin privileges required.","danger")
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

# app.config['SQLALCHEMY_DATABASE_URL']='mysql://username:password@localhost/databas_table_name'
app.config['SQLALCHEMY_DATABASE_URI']='mysql+pymysql://root:@localhost/farmers'

db=SQLAlchemy(app)

# here we will create db models that is tables
class Test(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100))

class Farming(db.Model):
    fid=db.Column(db.Integer,primary_key=True)
    farmingtype=db.Column(db.String(100))


class Addagroproducts(db.Model):
    username=db.Column(db.String(50))
    email=db.Column(db.String(50))
    pid=db.Column(db.Integer,primary_key=True)
    productname=db.Column(db.String(100))
    productdesc=db.Column(db.String(300))
    price=db.Column(db.Integer)
    image=db.Column(db.String(200),default='default.jpg')



class Trig(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    fid=db.Column(db.String(100))
    action=db.Column(db.String(100))
    timestamp=db.Column(db.String(100))


class User(UserMixin,db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(50))
    email=db.Column(db.String(50),unique=True)
    password=db.Column(db.String(1000))
    is_admin=db.Column(db.Boolean,default=False)

class Register(db.Model):
    rid=db.Column(db.Integer,primary_key=True)
    farmername=db.Column(db.String(50))
    adharnumber=db.Column(db.String(50))
    age=db.Column(db.Integer)
    gender=db.Column(db.String(50))
    phonenumber=db.Column(db.String(50))
    address=db.Column(db.String(50))
    farming=db.Column(db.String(50))

class Purchase(db.Model):
    purchase_id=db.Column(db.Integer,primary_key=True)
    product_id=db.Column(db.Integer)
    product_name=db.Column(db.String(100))
    buyer_name=db.Column(db.String(50))
    buyer_email=db.Column(db.String(50))
    buyer_phone=db.Column(db.String(50))
    buyer_address=db.Column(db.String(200))
    quantity=db.Column(db.Integer)
    total_price=db.Column(db.Integer)
    seller_email=db.Column(db.String(50))
    status=db.Column(db.String(50),default='Pending')
    purchase_date=db.Column(db.DateTime,default=datetime.utcnow)

    

@app.route('/')
def index(): 
    return render_template('index.html')

@app.route('/set_language/<lang>')
def set_language(lang):
    session['language'] = lang
    return redirect(request.referrer or url_for('index'))

@app.route('/farmerdetails')
@login_required
def farmerdetails():
    # query=db.engine.execute(f"SELECT * FROM `register`") 
    query=Register.query.all()
    return render_template('farmerdetails.html',query=query)

@app.route('/agroproducts')
def agroproducts():
    # query=db.engine.execute(f"SELECT * FROM `addagroproducts`") 
    query=Addagroproducts.query.all()
    lang = session.get('language', 'en')
    return render_template('agroproducts.html',query=query,lang=lang)

@app.route('/product/<int:pid>')
def product_detail(pid):
    product=Addagroproducts.query.filter_by(pid=pid).first()
    if not product:
        flash("Product not found","danger")
        return redirect('/agroproducts')
    lang = session.get('language', 'en')
    return render_template('product_detail.html',product=product,lang=lang)

@app.route('/purchase/<int:pid>',methods=['POST','GET'])
def purchase_product(pid):
    product=Addagroproducts.query.filter_by(pid=pid).first()
    if not product:
        flash("Product not found","danger")
        return redirect('/agroproducts')
    
    if request.method=="POST":
        buyer_name=request.form.get('buyer_name')
        buyer_email=request.form.get('buyer_email')
        buyer_phone=request.form.get('buyer_phone')
        buyer_address=request.form.get('buyer_address')
        quantity=int(request.form.get('quantity'))
        total_price=product.price * quantity
        
        purchase=Purchase(
            product_id=product.pid,
            product_name=product.productname,
            buyer_name=buyer_name,
            buyer_email=buyer_email,
            buyer_phone=buyer_phone,
            buyer_address=buyer_address,
            quantity=quantity,
            total_price=total_price,
            seller_email=product.email
        )
        db.session.add(purchase)
        db.session.commit()
        flash("Purchase request submitted successfully!","success")
        return redirect('/purchase_success/'+str(purchase.purchase_id))
    
    lang = session.get('language', 'en')
    return render_template('purchase.html',product=product,lang=lang)

@app.route('/purchase_success/<int:purchase_id>')
def purchase_success(purchase_id):
    purchase=Purchase.query.filter_by(purchase_id=purchase_id).first()
    lang = session.get('language', 'en')
    return render_template('purchase_success.html',purchase=purchase,lang=lang)

@app.route('/addagroproduct',methods=['POST','GET'])
@login_required
def addagroproduct():
    if request.method=="POST":
        username=request.form.get('username')
        email=request.form.get('email')
        productname=request.form.get('productname')
        productdesc=request.form.get('productdesc')
        price=request.form.get('price')
        
        # Handle image upload
        image_filename = 'default.jpg'
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename != '' and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                # Create unique filename
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                image_filename = f"{timestamp}_{filename}"
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], image_filename))
        
        products=Addagroproducts(username=username,email=email,productname=productname,productdesc=productdesc,price=price,image=image_filename)
        db.session.add(products)
        db.session.commit()
        flash("Product Added Successfully!","success")
        return redirect('/agroproducts')
   
    lang = session.get('language', 'en')
    return render_template('addagroproducts.html',lang=lang)

@app.route('/triggers')
@login_required
def triggers():
    # query=db.engine.execute(f"SELECT * FROM `trig`") 
    query=Trig.query.all()
    return render_template('triggers.html',query=query)

@app.route('/addfarming',methods=['POST','GET'])
@login_required
def addfarming():
    if request.method=="POST":
        farmingtype=request.form.get('farming')
        query=Farming.query.filter_by(farmingtype=farmingtype).first()
        if query:
            flash("Farming Type Already Exist","warning")
            return redirect('/addfarming')
        dep=Farming(farmingtype=farmingtype)
        db.session.add(dep)
        db.session.commit()
        flash("Farming Addes","success")
    return render_template('farming.html')




@app.route("/delete/<string:rid>",methods=['POST','GET'])
@login_required
def delete(rid):
    # db.engine.execute(f"DELETE FROM `register` WHERE `register`.`rid`={rid}")
    post=Register.query.filter_by(rid=rid).first()
    db.session.delete(post)
    db.session.commit()
    flash("Slot Deleted Successful","warning")
    return redirect('/farmerdetails')


@app.route("/edit/<string:rid>",methods=['POST','GET'])
@login_required
def edit(rid):
    # farming=db.engine.execute("SELECT * FROM `farming`") 
    if request.method=="POST":
        farmername=request.form.get('farmername')
        adharnumber=request.form.get('adharnumber')
        age=request.form.get('age')
        gender=request.form.get('gender')
        phonenumber=request.form.get('phonenumber')
        address=request.form.get('address')
        farmingtype=request.form.get('farmingtype')     
        # query=db.engine.execute(f"UPDATE `register` SET `farmername`='{farmername}',`adharnumber`='{adharnumber}',`age`='{age}',`gender`='{gender}',`phonenumber`='{phonenumber}',`address`='{address}',`farming`='{farmingtype}'")
        post=Register.query.filter_by(rid=rid).first()
        print(post.farmername)
        post.farmername=farmername
        post.adharnumber=adharnumber
        post.age=age
        post.gender=gender
        post.phonenumber=phonenumber
        post.address=address
        post.farming=farmingtype
        db.session.commit()
        flash("Slot is Updates","success")
        return redirect('/farmerdetails')
    posts=Register.query.filter_by(rid=rid).first()
    farming=Farming.query.all()
    return render_template('edit.html',posts=posts,farming=farming)


@app.route('/signup',methods=['POST','GET'])
def signup():
    if request.method == "POST":
        username=request.form.get('username')
        email=request.form.get('email')
        password=request.form.get('password')
        print(username,email,password)
        user=User.query.filter_by(email=email).first()
        if user:
            flash("Email Already Exist","warning")
            return render_template('/signup.html')
        encpassword=generate_password_hash(password)

        newuser=User(username=username,email=email,password=encpassword)
        db.session.add(newuser)
        db.session.commit()
        flash("Signup Success Please Login","success")
        return render_template('login.html')

          

    return render_template('signup.html')

@app.route('/login',methods=['POST','GET'])
def login():
    if request.method == "POST":
        email=request.form.get('email')
        password=request.form.get('password')
        user=User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password,password):
            login_user(user)
            flash("Login Success","primary")
            return redirect(url_for('index'))
        else:
            flash("invalid credentials","warning")
            return render_template('login.html')    

    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash("Logout SuccessFul","warning")
    return redirect(url_for('login'))



@app.route('/register',methods=['POST','GET'])
@login_required
def register():
    farming=Farming.query.all()
    if request.method=="POST":
        farmername=request.form.get('farmername')
        adharnumber=request.form.get('adharnumber')
        age=request.form.get('age')
        gender=request.form.get('gender')
        phonenumber=request.form.get('phonenumber')
        address=request.form.get('address')
        farmingtype=request.form.get('farmingtype')     
        query=Register(farmername=farmername,adharnumber=adharnumber,age=age,gender=gender,phonenumber=phonenumber,address=address,farming=farmingtype)
        db.session.add(query)
        db.session.commit()
        # query=db.engine.execute(f"INSERT INTO `register` (`farmername`,`adharnumber`,`age`,`gender`,`phonenumber`,`address`,`farming`) VALUES ('{farmername}','{adharnumber}','{age}','{gender}','{phonenumber}','{address}','{farmingtype}')")
        # flash("Your Record Has Been Saved","success")
        return redirect('/farmerdetails')
    return render_template('farmer.html',farming=farming)

@app.route('/test')
def test():
    try:
        Test.query.all()
        return 'My database is Connected'
    except:
        return 'My db is not Connected'

# Admin Panel Routes
@app.route('/admin')
@login_required
@admin_required
def admin_dashboard():
    total_farmers=Register.query.count()
    total_products=Addagroproducts.query.count()
    total_purchases=Purchase.query.count()
    total_users=User.query.count()
    recent_purchases=Purchase.query.order_by(Purchase.purchase_date.desc()).limit(5).all()
    lang = session.get('language', 'en')
    return render_template('admin/dashboard.html',
                         total_farmers=total_farmers,
                         total_products=total_products,
                         total_purchases=total_purchases,
                         total_users=total_users,
                         recent_purchases=recent_purchases,
                         lang=lang)

@app.route('/admin/farmers')
@login_required
@admin_required
def admin_farmers():
    farmers=Register.query.all()
    lang = session.get('language', 'en')
    return render_template('admin/farmers.html',farmers=farmers,lang=lang)

@app.route('/admin/products')
@login_required
@admin_required
def admin_products():
    products=Addagroproducts.query.all()
    lang = session.get('language', 'en')
    return render_template('admin/products.html',products=products,lang=lang)

@app.route('/admin/purchases')
@login_required
@admin_required
def admin_purchases():
    purchases=Purchase.query.order_by(Purchase.purchase_date.desc()).all()
    lang = session.get('language', 'en')
    return render_template('admin/purchases.html',purchases=purchases,lang=lang)

@app.route('/admin/reports')
@login_required
@admin_required
def admin_reports():
    # Sales by product
    products=Addagroproducts.query.all()
    product_sales=[]
    for product in products:
        sales=Purchase.query.filter_by(product_id=product.pid).all()
        total_quantity=sum([s.quantity for s in sales])
        total_revenue=sum([s.total_price for s in sales])
        product_sales.append({
            'product_name':product.productname,
            'total_quantity':total_quantity,
            'total_revenue':total_revenue
        })
    
    # Farming type distribution
    farming_types=Farming.query.all()
    farming_distribution=[]
    for ft in farming_types:
        count=Register.query.filter_by(farming=ft.farmingtype).count()
        farming_distribution.append({
            'farming_type':ft.farmingtype,
            'count':count
        })
    
    lang = session.get('language', 'en')
    return render_template('admin/reports.html',
                         product_sales=product_sales,
                         farming_distribution=farming_distribution,
                         lang=lang)

@app.route('/admin/delete_product/<int:pid>')
@login_required
@admin_required
def admin_delete_product(pid):
    product=Addagroproducts.query.filter_by(pid=pid).first()
    db.session.delete(product)
    db.session.commit()
    flash("Product deleted successfully","success")
    return redirect('/admin/products')

@app.route('/admin/update_purchase_status/<int:purchase_id>/<status>')
@login_required
@admin_required
def update_purchase_status(purchase_id,status):
    purchase=Purchase.query.filter_by(purchase_id=purchase_id).first()
    purchase.status=status
    db.session.commit()
    flash("Purchase status updated","success")
    return redirect('/admin/purchases')


app.run(debug=True)    
